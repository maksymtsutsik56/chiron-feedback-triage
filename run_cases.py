#!/usr/bin/env python3
"""Run Chiron feedback cases through the Claude API."""
from __future__ import annotations

import argparse, hashlib, json, os, re, sys, time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

try:
    import anthropic
except ModuleNotFoundError:
    sys.exit("The 'anthropic' package is not installed for this Python.\n"
             "Run with the project venv:  .venv\\Scripts\\python.exe run_cases.py ...\n"
             "or install it here:          py -m pip install anthropic")

# System prompt = these files, in this order.
PROMPT_FILES = ["prompt/main_prompt.md", "prompt/chiron_criterions.md"]
# Who receives the message for each decision (from prompt/main_prompt.md).
RECIPIENT_FOR = {"revise": "chiron", "reject_change": "teacher", "clarify": "teacher", "explain": "teacher",
                 "other": "teacher", "approved": "none", "teacher_declined": "none"}
# Models that support server-side refusal fallbacks (Haiku doesn't).
FALLBACK_MODELS = {"claude-fable-5-2", "claude-fable-5-1", "claude-opus-5-5", "claude-opus-5", "claude-sonnet-5-5"}

ROOT = Path(__file__).resolve().parent

def load_env(path: Path = ROOT / ".env") -> None:
    if not path.exists(): return
    for raw in path.read_text(encoding="utf-8").splitlines():
        raw = raw.strip()
        if not raw or raw.startswith("#") or "=" not in raw: continue
        k, v = raw.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))

def env_float(k, default): return float(os.getenv(k, default))
def env_int(k, default): return int(os.getenv(k, default))

def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))

def norm(text: str) -> str:
    """For quote matching: same quotes/apostrophes and whitespace."""
    for a, b in (("\u2018", "'"), ("\u2019", "'"), ("\u02bc", "'"), ("\u201c", '"'), ("\u201d", '"'), ("\u00ab", '"'), ("\u00bb", '"')):
        text = text.replace(a, b)
    return re.sub(r"\s+", " ", text).strip()

def validate(result: Any, case_id: str, feedback: str, schema: dict) -> list[str]:
    errors = []
    if not isinstance(result, dict): return ["response is not an object"]
    errors += schema_errors(result, schema, "response")
    if errors: return errors
    if result["id"] != case_id: errors.append(f"id must be {case_id!r}")
    parts = [("response", result)] + [(f"secondary[{i}]", x) for i, x in enumerate(result["secondary"] or [])]
    for where, part in parts:
        want = RECIPIENT_FOR[part["decision"]]
        if part["recipient"] != want: errors.append(f"{where}: recipient for {part['decision']} must be {want!r}, got {part['recipient']!r}")
        if not part["message"].strip(): errors.append(f"{where}: message is empty")
    if result["keep_for_later"] and result["decision"] != "teacher_declined": errors.append("keep_for_later can be true only with teacher_declined")
    fb = norm(feedback)
    for i, q in enumerate(result["evidence"]["teacher_quotes"]):
        if norm(q) not in fb: errors.append(f"evidence.teacher_quotes[{i}] is not an exact quote from the feedback: {q[:80]!r}")
    if not result["rationale"].strip(): errors.append("rationale is empty")
    return errors

def schema_errors(value: Any, schema: dict, path: str) -> list[str]:
    errors = []
    types = schema.get("type"); types = types if isinstance(types, list) else [types]
    checks = {"object": lambda v: isinstance(v, dict), "array": lambda v: isinstance(v, list), "string": lambda v: isinstance(v, str),
              "boolean": lambda v: isinstance(v, bool), "null": lambda v: v is None, None: lambda v: True}
    matched = next((t for t in types if checks.get(t, lambda v: True)(value)), "no match")
    if matched == "no match": return [f"{path} must be {' or '.join(types)}"]
    typ = matched
    if typ == "object":
        errors += [f"{path}.{key} is required" for key in schema.get("required", []) if key not in value]
        allowed = set(schema.get("properties", {}))
        errors += [f"{path}.{key} is not allowed" for key in value if key not in allowed and schema.get("additionalProperties") is False]
        for key, subschema in schema.get("properties", {}).items():
            if key in value: errors += schema_errors(value[key], subschema, f"{path}.{key}")
    elif typ == "array":
        for i, item in enumerate(value): errors += schema_errors(item, schema.get("items", {}), f"{path}[{i}]")
    if "enum" in schema and value not in schema["enum"]: errors.append(f"{path} has invalid value")
    return errors

class StopError(Exception):
    """The response is unusable (refusal, truncated output)."""

def api_call(client, config, system, user, schema):
    params = dict(
        model=config["model"],
        max_tokens=config["max_tokens"],
        # Same system prompt for every case: cache it so repeat cases pay ~10% for it.
        system=[{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": user}],
        output_config={"effort": config["effort"], "format": {"type": "json_schema", "schema": schema}},
    )
    if config["model"] in FALLBACK_MODELS:
        # If a safety classifier declines, the API re-runs the request on a fallback model.
        response = client.beta.messages.create(betas=["server-side-fallback-2026-07-01"], fallbacks="default", **params)
    else:
        response = client.messages.create(**params)
    usage = response.usage.to_dict()
    if response.stop_reason == "refusal":
        raise StopError(f"model refused (category={getattr(response.stop_details, 'category', None)})")
    if response.stop_reason == "max_tokens":
        raise StopError("output cut off at max_tokens (raise CLAUDE_MAX_TOKENS)")
    texts = [b.text for b in response.content if b.type == "text"]
    if not texts: raise StopError("response has no text block")
    return json.loads(texts[-1]), usage, response.model

def call_with_retries(client, config, system, user, schema, case_id, feedback):
    """Retries only for validation failures and transient errors; the SDK already retries 429/5xx itself."""
    last, errors, usage, served_by, attempts = None, [], {}, config["model"], 0
    for attempt in range(1, config["max_attempts"] + 1):
        attempts = attempt
        if attempt > 1: time.sleep(config["retry_delay"] * (2 ** (attempt - 2)))
        try:
            result, usage, served_by = api_call(client, config, system, user, schema)
            errors = validate(result, case_id, feedback, schema)
            last = result
            if not errors: return last, attempts, errors, usage, served_by
            if attempt <= config["validation_retries"]:
                user += "\n\nThe previous response failed validation with these exact errors. Correct them in your next JSON response:\n- " + "\n- ".join(errors)
            else: break
        except (anthropic.AuthenticationError, anthropic.PermissionDeniedError, anthropic.NotFoundError, anthropic.BadRequestError) as exc:
            # Bad key, unknown model, no credits, malformed request: retrying won't help.
            errors = [f"API error {exc.status_code}: {exc.message}"]
            print(f"  attempt {attempt}: {errors[0]}")
            raise SystemExit(f"Stopping: {errors[0]}")
        except anthropic.APIStatusError as exc:  # 429 / 5xx still failing after the SDK's own retries
            errors = [f"API error {exc.status_code}: {exc.message}"]
            print(f"  attempt {attempt}: {errors[0]}")
        except anthropic.APIConnectionError as exc:
            errors = [f"connection error: {exc}"]
            print(f"  attempt {attempt}: {errors[0]}")
        except (StopError, json.JSONDecodeError) as exc:
            errors = [f"response error: {exc}"]
            print(f"  attempt {attempt}: {errors[0]}")
    return last, attempts, errors, usage, served_by

def messages_by_recipient(r: dict) -> dict:
    """Main message and secondary messages, grouped by who receives them (from the decision)."""
    out = {"teacher": [], "chiron": [], "none": []}
    for part in [r] + list(r.get("secondary") or []):
        if isinstance(part, dict) and part.get("message"):
            out[part.get("recipient") if part.get("recipient") in out else RECIPIENT_FOR.get(part.get("decision"), "teacher")].append(part["message"])
    return out

def write_report(r: dict, meta: dict, path: Path) -> None:
    """Readable version of one result: the messages as the recipients would read them, then the evidence."""
    decisions = [r.get("decision", "-")] + [sec.get("decision") for sec in r.get("secondary") or [] if isinstance(sec, dict)]
    msgs = messages_by_recipient(r)
    md = [f"# {r.get('id', '?')}", "", f"**Decision:** {' + '.join(f'`{d}`' for d in decisions)}"]
    if r.get("keep_for_later"): md += ["", "**Keep for later:** yes"]
    if meta.get("valid") is False: md += ["", "**INVALID:** " + "; ".join(meta.get("validation_errors") or [])]
    for key, title in (("teacher", "Message to the teacher"), ("chiron", "Message to Chiron"), ("none", "Case closed")):
        if msgs[key]: md += ["", f"## {title}", "", "\n\n".join(msgs[key])]
    ev = r.get("evidence") or {}
    for key, title in (("teacher_quotes", "Teacher's words"), ("assignment_details", "Assignment details"), ("general_notes_used", "General notes from the shared letter")):
        if ev.get(key): md += ["", f"### {title}", ""] + [f"- {x}" for x in ev[key]]
    if r.get("rationale"): md += ["", "### Why", "", r["rationale"]]
    path.write_text("\n".join(md) + "\n", encoding="utf-8")

def read_meta(outdir: Path, case_id: str) -> dict:
    try: return read_json(outdir / "meta" / f"{case_id}.json")
    except (OSError, json.JSONDecodeError): return {}

def write_summary(outdir: Path) -> None:
    """Rebuild summary.md and every <ID>.md from all saved results, not just this run's."""
    lines = ["# Summary", "", "| ID | Decision | To teacher | To Chiron | Status | Model |", "|---|---|---|---|---|---|"]
    for f in sorted(outdir.glob("*.json")):
        try: r = read_json(f)
        except (OSError, json.JSONDecodeError): continue
        meta = read_meta(outdir, f.stem)
        write_report(r, meta, f.with_suffix(".md"))
        m = messages_by_recipient(r)
        decisions = " + ".join([str(r.get("decision", "-"))] + [str(x.get("decision")) for x in r.get("secondary") or [] if isinstance(x, dict)])
        status = "invalid" if meta.get("valid") is False else "ok"
        lines.append(f"| [{f.stem}]({f.stem}.md) | {decisions} | {'yes' if m['teacher'] else '-'} | {'yes' if m['chiron'] else '-'} | {status} | {meta.get('model', '-')} |")
    (outdir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

def choose_cases(args, index):
    if args.assignment or args.feedback:
        if not (args.assignment and args.feedback and args.case_id): raise SystemExit("Direct mode requires --case-id, --assignment and --feedback")
        return [{"id": args.case_id, "assignment": args.assignment, "feedback": args.feedback}]
    selected = index
    if args.id: selected = [x for x in selected if x["id"] == args.id]
    if args.course: selected = [x for x in selected if x["id"].startswith(args.course + "-")]
    if not selected: raise SystemExit("No matching cases")
    return selected

def main():
    # Windows consoles default to a legacy code page and garble Ukrainian text; print UTF-8 instead.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"): stream.reconfigure(encoding="utf-8", errors="replace")
    load_env()
    p = argparse.ArgumentParser(description="Process Chiron feedback cases with Claude")
    p.add_argument("--id"); p.add_argument("--course"); p.add_argument("--case-id"); p.add_argument("--assignment"); p.add_argument("--feedback")
    p.add_argument("--force", action="store_true"); p.add_argument("--index", default="cases/index.json"); p.add_argument("--results", default="results")
    p.add_argument("--report-only", action="store_true", help="only rebuild the readable .md files and summary.md from saved results; no API calls")
    args = p.parse_args()
    if args.report_only:
        write_summary(ROOT / args.results); print(f"Reports written to {ROOT / args.results}"); return
    if not os.getenv("ANTHROPIC_API_KEY"): raise SystemExit("ANTHROPIC_API_KEY is missing; put it in .env")
    schema = read_json(ROOT / "output_schema.json")
    missing = [x for x in PROMPT_FILES if not (ROOT / x).exists()]
    if missing: raise SystemExit(f"Prompt file(s) missing: {', '.join(missing)}")
    system = "\n\n---\n\n".join((ROOT / x).read_text(encoding="utf-8").strip() for x in PROMPT_FILES)
    prompt_hash = hashlib.sha256(system.encode("utf-8")).hexdigest()[:12]
    config = {"model": os.getenv("CLAUDE_MODEL", "claude-opus-5-5"), "effort": os.getenv("CLAUDE_EFFORT", "medium"), "max_tokens": env_int("CLAUDE_MAX_TOKENS", 16000), "max_attempts": env_int("MAX_ATTEMPTS", 3), "validation_retries": env_int("VALIDATION_RETRIES", 2), "retry_delay": env_float("RETRY_DELAY_SECONDS", 2), "rate_delay": env_float("RATE_LIMIT_DELAY_SECONDS", 1), "timeout": env_int("REQUEST_TIMEOUT_SECONDS", 300)}
    # Reads ANTHROPIC_API_KEY from the environment (load_env put .env there). The SDK retries 429/5xx with backoff.
    client = anthropic.Anthropic(timeout=config["timeout"], max_retries=env_int("SDK_MAX_RETRIES", 4))
    index = read_json(ROOT / args.index); cases = choose_cases(args, index); outdir = ROOT / args.results; outdir.mkdir(parents=True, exist_ok=True)
    counts, total_tokens = {"processed": 0, "skipped": 0, "invalid": 0}, 0
    for case in cases:
        out = outdir / f"{case['id']}.json"
        if out.exists() and not args.force:
            try:
                cached_record = read_meta(outdir, case["id"])
                if cached_record.get("valid") is False:
                    print(f"RETRY {case['id']} (previous result was invalid)")
                elif cached_record.get("model") != config["model"]:
                    print(f"RERUN {case['id']} (previous result came from {cached_record.get('model')})")
                elif cached_record.get("prompt_version") != prompt_hash:
                    print(f"RERUN {case['id']} (prompt changed since last run)")
                else:
                    counts["skipped"] += 1
                    print(f"SKIP {case['id']} (valid result exists)")
                    continue
            except (OSError, json.JSONDecodeError):
                counts["skipped"] += 1
                print(f"SKIP {case['id']} (result exists)")
                continue
        try:
            assignment = (ROOT / case["assignment"]).read_text(encoding="utf-8")
            feedback = (ROOT / case["feedback"]).read_text(encoding="utf-8")
        except FileNotFoundError as exc:
            print(f"ERROR {case['id']}: missing file {exc.filename}"); counts["invalid"] += 1; continue
        user = f"<case_id>{case['id']}</case_id>\n<assignment>\n{assignment}\n</assignment>\n<teacher_feedback>\n{feedback}\n</teacher_feedback>"
        result, attempts, errors, usage, served_by = call_with_retries(client, config, system, user, schema, case["id"], feedback)
        if result is None or not isinstance(result, dict): result = {"id": case["id"], "raw_response": result}
        total_tokens += sum(usage.get(k) or 0 for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens"))
        meta = {"case": case, "model": config["model"], "served_by": served_by, "effort": config["effort"], "prompt_version": prompt_hash, "attempts": attempts, "valid": not errors, "validation_errors": errors, "usage": usage, "processed_at": datetime.now(timezone.utc).isoformat()}
        out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (outdir / "meta").mkdir(exist_ok=True)
        (outdir / "meta" / f"{case['id']}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        if errors: counts["invalid"] += 1
        else: counts["processed"] += 1
        m = messages_by_recipient(result)
        print(f"\n===== {case['id']}" + (" (INVALID: " + "; ".join(errors) + ")" if errors else ""))
        for key, title in (("teacher", "To the teacher"), ("chiron", "To Chiron"), ("none", "Case closed")):
            for text in m[key]: print(f"\n--- {title}:\n{text}")
        time.sleep(config["rate_delay"])
    write_summary(outdir)
    print(f"Done: processed={counts['processed']} skipped={counts['skipped']} invalid={counts['invalid']} tokens={total_tokens}")

if __name__ == "__main__": main()
