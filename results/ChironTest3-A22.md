# ChironTest3-A22

**Decision:** `explain`

## Message to the teacher

Ви не пропустили абзац: відповідь є, і переконливість інтерпретації сама по собі балів не дає. Бал ставиться за перевірювані речі (розділ «The outcome and its test», три перевірки на коміті дедлайну, запущеному з чистого клону на країні, якої студент не бачив). (1) Ви самі перераховуєте три числа з файлу опитування, і вони мають потрапити в інтервал вибіркової похибки, який студент вказав. (2) Back-cast: діапазон прогнозу має накрити реально спостережене значення останньої хвилі щонайменше для двох із трьох показників (вірити, належати, практикувати), а ширина діапазону має бути надрукована. (3) Країна з однією хвилею має дати відмову з причиною, а не число. Прохідний бал: щонайменше 10/20 за всіх трьох умов. Повний бал за цю частину: back-cast покриває всі три показники, і кожне число на сторінці веде до рядка в extracts. Окремо за лог оцінюється рубрика (декомпозиція, контекст, перевірка, відновлення). На захисті 30.11 ви називаєте країну, студент запускає систему, пояснює один драйвер і змінює одне припущення наживо. Сам прогноз на 2036 рік ніхто не перевіряє. Back-cast є заміною цієї перевірки, бо показує, наскільки метод студента влучав у вже відому хвилю.

Back-cast на прикладі однієї країни, лише з того, що визначено в завданні (розділи «The system», «The agents and prompts», «The rails»). Значення тут не наводжу, бо вони з'являться тільки у запуску студента:
- Яку хвилю ховає: найновішу хвилю цієї країни у файлі EVS/WVS. Тому в області дії потрібні щонайменше три хвилі: одна ховається, на решті будується тренд за когортами.
- Що відбувається до її відкриття: код «data reader and back-caster» (звичайний код без виклику моделі) отримує дані без найновішої хвилі і з них будує центральну траєкторію та діапазон для кожного з трьох показників тим самим методом, що й для прогнозу на 2036 рік. Окремого ручного кроку «записати прогноз у зошит» завдання не описує. Захист від підгляду закладений у вимогу, що back-cast ганяється на даних без останньої хвилі і без витоку (розділ «The rails», пункт «The student verifies»).
- Що порівнюється: для кожного з трьох показників надрукований діапазон прогнозу стоїть поруч зі спостереженим значенням останньої хвилі, і видно, чи значення потрапило в діапазон та яка його ширина. Це і є таблиця back-cast, яку ви читаєте.

Оскільки зміни не потрібні, нічого не передаю на доопрацювання. Групі можна нічого не розсилати, поки ви не вирішите інакше.

### Teacher's words

- За що конкретно я сьогодні поставлю бал?
- Можете на прикладі однієї країни буквально написати, яку хвилю він ховає, що записує до її відкриття і що потім порівнює? Якщо це вже є, просто покажіть де.
- Поки що не розсилаю групі.

### Assignment details

- The outcome and its test: three checks on the deadline commit run from a clean clone on the held-out country: re-run of three numbers, back-cast, refusal on a single-wave country.
- Pass mark: at least 10/20 when three recomputed numbers fall inside the student's reported sampling interval, the back-cast range covers the observed latest-wave value for at least two of three measures with range width printed, and the single-wave country gives a refusal.
- Data reader and back-caster: plain code, projects each measure with the student's method and a range, runs the back-cast of the latest wave.
- The held-out check and The check: teacher names a country after the deadline and a second one live on 30.11; student runs it, explains one driver and changes one assumption.
- The rails: the back-cast is run on data that excludes the latest wave, with no leakage.

### Why

The teacher asks a question about the assignment and wants to know where the answer is. The scoring basis and the back-cast mechanics are already in the text, so no change is needed. A concrete country is not fixed in the assignment, so the example is given in words without invented values.
