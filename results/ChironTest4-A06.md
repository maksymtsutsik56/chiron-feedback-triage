# ChironTest4-A06

**Decision:** `reject_change`

## Message to the teacher

I can't pass this on as written. If the whole bank and its outcomes are public from Monday and the score is reported on that same bank on Friday, the score no longer tests anything. A team could tune its rule until it fits those studies, and a high score would not show that the rule can forecast a study it has never seen. That unseen-data check is what stops a convincing-looking result from being built to order.

What you could still claim about a team that scores well on the open bank: its pipeline runs and its numbers reproduce, and its rule describes those particular studies well. You could not claim that the rule forecasts new studies or that it beats the base rate in general.

An arrangement that uses the same small bank and keeps the check meaningful: split it. Publish only part of the bank with outcomes on Monday for teams to develop and fit on. Keep the rest hidden, with outcomes unseen, until after the deadline. Teams report their score on the open part, and the hidden part is scored in your run after the deadline, with no model call. The comparison with the constant base-rate forecast is then made on the hidden part. Studies from the hidden part can also be named in the room at the defence.

The current design may already ease the preparation burden. The 8 held-out studies are rows from Many Labs 2 or the Social Sciences Replication Project (Assignment: The held-out check). They are existing public tables with known outcomes, so you do not need to prepare a new paper for each demonstration. You only need to pick rows. If you want to go the split-bank route, tell me which bank you mean and I can ask Chiron to rewrite the held-out check around it.

### Teacher's words

- Could I publish the entire bank with the replication outcomes on Monday, let teams develop against it, and ask them to report their best score on that same bank on Friday?
- I realise that the score would mean something different.
- I would appreciate a concrete account of what I could still claim about a team that scores well, or a different arrangement using the same small bank.
- Preparing a genuinely new paper for every demonstration will be difficult.

### Assignment details

- The held-out check: 8 studies chosen by the instructor from Many Labs 2 or the Social Sciences Replication Project, outside the student's fitting set, run on 2026-12-09 after the 2026-12-06 deadline.
- Scoring step contains no model call and the teacher re-runs the pipeline from a clean clone.
- Defence: the teacher names a study in the room and the student changes one predictor live.
- Pass mark: Brier score on held-out studies below the constant base-rate forecast.

### General notes from the shared letter

- Only the A06 section of the shared review note applies to this ID.
- Acceptable simplification: split a small dataset into an open part and a hidden part instead of collecting new data.

### Why

Publishing the full bank with outcomes and scoring on that same bank removes evaluation on unseen data (I3/C3), so it cannot be forwarded. The teacher explicitly asked what could still be claimed and for an alternative using the same small bank, so reject_change goes to the teacher. The alternative is a split of the bank into an open and a hidden part, plus a note that the existing held-out design needs no newly written paper.
