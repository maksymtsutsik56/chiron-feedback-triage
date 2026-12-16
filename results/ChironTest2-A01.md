# ChironTest2-A01

**Decision:** `revise`

## Message to Chiron

Teacher request: before the student runs AMPL, the teacher wants to see which Derzhstat region was linked to which node of the instance, and what was left without a match. The trigger was a name mismatch seen in class: the Derzhstat row 'Вінницька область' versus 'Вінниця' in the coordinates file gave zero rows after the first merge. The teacher notes that a silently lost region would still give a solvable model and a passing certificate, and she would not notice it at the defence. She asked whether this can be added to the input data example.

What to change: the data-preparation part of the assignment (the instance/input example, the table_builder output, and the checkpoint where instance files are first built from Derzhstat). The student must produce a region-to-node mapping view for the supply side, visible before the first solve. It must list every Derzhstat region with the node it was linked to, and every region or node with no counterpart on either side. Show this in the input data example so the teacher can see the expected form.

Conditions from the teacher: it must be visible before AMPL is run. She asked for visibility only. Do not turn it into a new grading component or a larger task than she described.

What to keep: the student's own choices (resilience measure, model form, back-cast target); sourcing every number with URL and date in the file header; the hand-solved 3 by 3 instance; the certificate checker; the three held-out scenarios built from raw tables; the live defence change; the 9-hour budget and the 12-point weight.

### Teacher's words

- Хочу перед запуском AMPL бачити, яку область до якого вузла прив’язали і що залишилось без пари. Можна це додати в приклад вхідних даних?
- Після першого злиття таблиць маємо нуль рядків
- якби в нас загубилась одна область, я б цього на захисті взагалі не помітила
- Повертаю на доопрацювання.

### Assignment details

- table_builder turns the Derzhstat harvest table into the scenario file and records 'source, date and every cleaning step', but nothing requires a visible region-to-node mapping or a list of unmatched rows.
- The customs office-to-port/crossing mapping is recorded, but the oblast-to-node mapping for the supply vector is not mentioned.
- Instance files carry the source URL and date in the header; coordinates of oblast centres are shipped in the instance format.
- The weekly checkpoint at launch + 6 days covers instance files built from Derzhstat with sources and the hand-solved 3 by 3 instance.

### Why

The teacher returns the assignment for changes with one concrete request: a visible mapping of each Derzhstat region to a node, plus the leftover unmatched rows, shown before AMPL runs. The assignment does not contain this (the table_builder only logs cleaning steps), so it is a genuine gap. The change only adds a data-transparency step. Student choices, the certificate checker, held-out scenarios and the back-cast are untouched, so no hard criterion is broken. The request is forwarded as a revise.
