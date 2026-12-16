# ChironTest2-A11

**Decision:** `revise` + `other`

## Message to the teacher

Дякую, місяць і регіон для незалежної перевірки зафіксовано як такі, що надійдуть від вас (регіон — завтра), це не завдання для студентів, а лише інформація. Щодо пропусків: зараз завдання вимагає позначати пропущені та приховані клітинки в панелі й вести таблицю доступності, але у звіті на одну сторінку цього розрізнення немає. Тому я передаю в Chiron прохання додати до звіту окреме позначення місяців: де значення справді опубліковане (включно з нулем), а де даних не опубліковано, та як студент поводився з такими місяцями. Так вам не доведеться читати код кожного студента.

## Message to Chiron

Teacher request: the teacher, who will read the reports for the held-out check, wants to tell from the report alone whether a month with no sales figure is a reported zero or a month for which nothing was published (suppressed or missing). The teacher does not want to open each student's code for this, and asks to add it to the report. Context from the teacher: the region they will draw may have a gap in sales from April to July.
What to change: the one-page report in 'The system' outputs, and the matching report requirement in the hand-in and the held-out check. For each region and fuel pair, the report must show which months in the range used are real reported values (including a reported zero), and which are not published or suppressed, so the two cases are visibly distinct. It should also say how the months without data were treated in the fit and in the back-cast (for example excluded or otherwise handled, as the student chose). The result must be readable by the teacher without running or reading code.
Conditions to respect: this is about reading the report; the teacher did not ask for any other change. The month and region for the held-out run are not fixed yet and are not part of this request.
What to keep: the student's own choice of how to handle gaps, as with the other choices in the fitter and panel_builder; the held-out check where the teacher draws pairs and the cut-off month after the deadline; the reproduction, KKT certificate and back-cast checks in 'The outcome and its test'; the existing panel_builder flagging of suppressed cells and the week-10 availability table.

### Teacher's words

- А я у звіті зможу відрізнити, де справді продали нуль, а де за цей місяць нічого не опублікували?
- якщо мені для цього треба буде лізти в код кожного, то давайте одразу додамо це у звіт
- Місяць підберу. З регіоном зачекайте до завтра, там у мене з квітня до липня дірка в продажах.

### Assignment details

- The data table says students 'document missing or suppressed cells (several regions since 2022)'.
- panel_builder 'flags suppressed cells'.
- Week 10 checkpoint requires 'the availability table'.
- The one-page report lists sign and size of response, binding constraints, back-cast table with baselines and KKT certificate, with no mention of data gaps or zero versus unpublished.

### Why

The teacher asks conditionally: if telling a real zero from an unpublished month needs digging into each student's code, it should go into the report. The assignment flags suppressed cells in the panel and the availability table, but the one-page report does not carry this, so the request is genuinely missing (R1 checked). It is a local edit to the report that touches no hard criterion. The month and region are information to be supplied later, not a change.
