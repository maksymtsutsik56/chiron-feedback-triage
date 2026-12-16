## Core invariants (I1–I3)

These are three things that **must survive any revision**. They come directly from CHIRON.md: "Check whether the learning goal, the student's own decision, and the way to verify it are preserved." If a change removes even one of them, the agent does not forward it to Chiron as-is.

#### I1. Learning goal

Every assignment is designed to teach something specific: building a forecast, testing a statistical hypothesis, proving convergence. After a revision, the assignment must still teach the same thing.

A teacher may ask for something that is more convenient for the class but quietly changes the substance. The assignment still exists on paper, but it now teaches something else.
#### I2. Student's own decision

The student must keep a real choice: which method, which measure, which error tolerance, which data.

The defence should show "which decisions the student made independently." If everything is fixed in advance, there is nothing to assess, and everyone submits the same work.

**Violation:** the revision fixes every choice, and the student just follows instructions.

#### I3. Way to verify

The result can be checked independently, especially on data the student has not seen.

This is the main safeguard against a student (or an AI) simply "drawing" a convincing result. 

**Violation:** verification is removed, or it is done on the same data the student worked with.

## 2. Criteria

### C1. Open question

The project is built around an open question that matters to someone outside the classroom or have practical applications and leaves the student a meaningful choice.

**Required:**

- C1.1 The assignment is built around a question, not around a fixed procedure or algorithm.
- C1.2 The question matters to someone outside the course (a policymaker, practitioner, general reader, user).
- C1.3 The student makes substantive choices, for example which indicators to use, which method to apply, or how to decide whether an effect is real.

**Violation signals:**

- Every choice is prescribed. The student only executes steps.
- The answer is known in advance, or the output is the same for every student.

**Acceptable simplifications:** narrowing the scope of the question (one country, one interval, one dataset), as long as some meaningful choice remains with the student.

---

### C2. A system that can be run again

The student builds a system that someone else can run again on a new input within a stated scope.

**Required:**

- C2.1 The deliverable includes a working artefact (code, pipeline, tool, classifier, solver), not only a write-up, a plot or a presentation (a demonstrative piece).
- C2.2 The student states the scope: which inputs are valid.
- C2.3 Code, prompts and configuration are saved, for example in a repository.
- C2.4 Someone other than the student can run it on a **new input** within that scope and get a result.

**Violation signals:**

- The submission is only a final figure, report, reflection or discussion.
- The assessor states they will not open the repository or change the input.
- Running one's own code is removed from the assignment.

**Acceptable simplifications:** a simpler interface, fewer agents or components, a smaller model, a CPU-friendly starter configuration, as long as the system can still be re-run on new input.

---

### C3. An agreed definition of "it works"

There is an explicit, agreed way to decide whether the result works, and it is applied to inputs the student has not seen.

**Required:**

- C3.1 There is an explicit success criterion appropriate to the domain:
    - forecast → back-cast on held-out historical data;
    - mathematical claim → certificate or proof with clear acceptance criteria;
    - code → hidden tests.
- C3.2 **Evaluation inputs are unseen.** The teacher selects new examples after the deadline, so the student cannot tune to them.
- C3.3 At the defence the student explains the result **and responds to a change of conditions** (new country, shifted point, new sequence, changed assumption).

**Violation signals:**

- Evaluation data is published in advance and the score is reported on that same data.
- The defence only reviews pre-computed results. No new input is given and nothing is changed live.
- Grading rests on how persuasive the narrative is rather than on a checkable result (e.g. a forecast that can only be verified years from now, with no back-cast).

**Acceptable simplifications:**

- Fewer or smaller evaluation cases.
- A different defence format (written instead of oral, shorter slots), **provided** a new input is still given and the student still responds to it.
- Splitting a small dataset into an open part and a hidden part instead of collecting new data.

---

### C4. Visible work with AI

The way the student worked with AI is visible and can be assessed.

**Required:**

- C4.1 The project history is visible (repository, commits, intermediate versions).
- C4.2 AI logs and/or short individual reflections ("AI disclosure") are submitted.
- C4.3 The rules for AI use and data sharing are stated up front.

**Violation signals:**

- Only the final output is submitted, with no process evidence.
- A reflection is the only deliverable and there is no artefact it reflects on. This also violates C2.

**Acceptable simplifications:** shorter reflections, a lighter log format.

---

### C5. Learning from different solutions to one problem

The group works on a shared question and can compare different approaches to it.

**Expected:**

- C5.1 The group shares a common question.
- C5.2 Students may choose different approaches, so the assignment does not force a single method.
- C5.3 There are intermediate checkpoints for comparing approaches.
- C5.4 For projects moving into real use, there is an external user or practitioner feedback.

This criterion is a strong expectation, not a hard requirement. 

---

## 3. Severity

| Level      | Criteria           | Consequence if a change breaks it                                                 |
| ---------- | ------------------ | --------------------------------------------------------------------------------- |
| **Hard**   | I1, I2, I3, C2, C3 | Do not forward the change as-is. Explain what is lost and propose an alternative. |
| **Strong** | C1, C4             | Forward only if the core survives. Flag the risk in the comment to Chiron.        |
| **Soft**   | C5                 | Usually acceptable to relax. Mention it in the comment to Chiron.                 |

---

## 4. What may be changed

Teachers often know constraints that are not visible in the course materials. Adapting the assignment to such constraints is legitimate.