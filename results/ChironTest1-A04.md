# ChironTest1-A04

**Decision:** `reject_change`

## Message to the teacher

Дякую, зрозуміла ідею. У такій редакції (одна стаття, жодних власних запусків і здачі коду чи результату) завдання передати Chiron не можна. Причина: тоді студент нічого не будує і не перевіряє. Немає власної системи, яку хтось інший міг би запустити на новому вході. Немає перевірки на даних, яких студент не бачив, тому неможливо відрізнити розуміння від переказу статті. Завдання перестає вчити тому, заради чого створене: самостійно перетворити твердження «ШІ мислить як ми» на чесний тест із базовою лінією та контролем. Лишається лише оцінка чужого аргументу. Пропоную полегшену версію, яка зберігає те, що ви хочете, і знімає більшість навантаження. 1) Стаття авторів стає твердженням, яке перевіряють, і обговорення на парі лишається. 2) Код зі статті можна читати й брати за основу, студент лише зазначає це в журналі. 3) Одна модель замість трьох розмірів і один набір даних. Студент запускає її на одному-двох випробуваних і здає короткий репозиторій із README, який відтворюється з нуля. 4) Після дедлайну ви даєте одну-дві нові пари (інший випробуваний або модель за назвою), яких студент не бачив. Система повертає результат, а ви перезапускаєте її за потреби. 5) На захисті в тій самій розмові про переконливість аргументу авторів студент пояснює свій результат і реагує на одну зміну умов наживо. Якщо такий формат підходить, скажіть, і я передам його Chiron. Можна також уточнити, скільки випробуваних і нових пар для вас прийнятно за навантаженням.

### Teacher's words

- Я б дала їм одну модель і одну статтю про подібність мовних та мозкових представлень. На парі обговоримо, чи переконує аргумент авторів.
- Власні запуски я би зняла взагалі
- читати код зі статті можна. Здавати свій код або якийсь результат на іншій моделі я не планувала.

### Assignment details

- The system: student builds a system that runs for any (language model, subject) pair in scope
- The held-out check: teacher releases four pairs the student never ran, re-runs from a clean Colab
- The gap: student turns a claim into a fair test with a control, in a shared metric
- Defence: teacher names a held-out pair, student runs it live and switches model size

### General notes from the shared letter

- I1 learning goal
- I3 way to verify on unseen data
- C2 system that can be run again
- C3 unseen evaluation inputs and live change of conditions

### Why

The request removes the student's own code and any result on a new model or new input. That breaks C2 (no re-runnable artefact), C3/I3 (no unseen check) and I1 (the goal shifts from building a fair test to discussing a paper's argument). A lighter alternative that keeps the paper and code reading is possible.
