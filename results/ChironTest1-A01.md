# ChironTest1-A01

**Decision:** `revise`

## Message to Chiron

What the teacher asks for: she will give A01 if students can get at least one honest result for a person the model has not seen during the first class session. She asks for a small starting configuration that runs on CPU. She can run it once herself before class. A run of about 20 minutes would be good, after which students expand it. Her trial walk-through as a student lost about forty minutes before any EEG work, on what to download, what is already in the package, and what 'a new person' means.

What to change: add a small starter configuration to the build / first-session part of the assignment. It must reach one honest cross-subject result on free Colab CPU, for a subject whose trials were never used in training. It must be something the teacher can run once before the session. Make it clear in the text what is downloaded, what the package already provides, and what 'new person' means in this setup. The starter is only an on-ramp to the first checkpoint, so state that it is a starting point students extend or replace with their own protocol.

Conditions to respect: the 20-minute run time is the teacher's target, so treat it as a target. She explicitly does not want this starter configuration handed to everyone as the single variant used for the defence.

What to keep: each student's own pre-registered framing, measures, grid and success criteria in protocol.md and config/protocol.yaml. Also the leakage guard and the shuffled-label control, the held-out pairs and grid value released at the deadline with the teacher's clean-Colab re-run, and the live defence on a held-out pair. Do not change the rest of the assignment.

### Teacher's words

- Я готова дати цей проєкт, якщо на першій парі ми встигнемо отримати хоча б один чесний результат для людини, якої модель не бачила.
- Напишіть, будь ласка, з якої маленької конфігурації стартувати на CPU. Можу сама один раз прогнати її перед заняттям. Якщо вкладаємось у 20 хвилин — супер, далі нехай розширюють.
- Не хотілося б, щоб цю стартову конфігурацію потім видали всім як єдиний варіант для захисту.
- До самої роботи з ЕЕГ дісталися хвилин через сорок: з’ясовували, що качати, що вже є у пакеті і що означає «нова людина».

### Assignment details

- The build section asks for protocol.md, eval pairs, leakage guard, one measure within and across subjects with the control, all in the first checkpoint; there is no small ready starter configuration.
- Student's own framing, measures, grid and success criteria are written in config/protocol.yaml and protocol.md (student's choice, defended live).
- Held-out check and defence use the student's own frozen system; the 'Likely thrown away' list already warns against a first framing too large for the hour.

### General notes from the shared letter

- Only the A01 part of the shared letter is used. A02, A03 and the two other proposals mentioned for the chat are not decided here (R4).

### Why

The teacher conditionally accepts the project and asks for one concrete addition: a small CPU starter configuration that gives an honest result for an unseen subject in about 20 minutes. This is an actionable request that does not break any hard criterion, provided the starter stays an optional on-ramp. The student's own framing, measures and grid, the held-out check and the live defence must stay as they are, so I forward it as a revision and state those limits explicitly.
