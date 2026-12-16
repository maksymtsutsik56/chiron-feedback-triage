# ChironTest5-A05

**Decision:** `reject_change`

## Message to the teacher

Дякую, потребу з ілюстрацією для лекції розумію, але лише графік для однієї функції залишити не можна. Тоді зникає перевірка того, що студент справді збудував працюючу програму. Її неможливо запустити на новому вході, а результат не перевірити на прикладах, яких студент не бачив. Усі студенти подали б однакову картинку для заздалегідь відомої функції, тож власних рішень (вибір квадратури, побудова системи, висновок про повноту) не було б чого оцінювати. Саме ці рішення є суттю завдання, тому воно перестало б навчати того, що задумано. Альтернатива, яка дає вам ілюстрацію й не ламає перевірку: 1) Ваша функція стає однією з цільових функцій, на яких студенти запускають свою програму (вона вкладається в заявлений обсяг: формула на проміжку зі скінченною кількістю стрибків). Ви можете додати її й до прихованих пар після дедлайну. 2) Програма додатково зберігає графік наближення у векторному форматі (наприклад, SVG або PDF) для кожної пари, тож для вашої функції ви отримаєте готову якісну ілюстрацію від кожного студента. 3) Репозиторії відкривати й змінювати вхід вам не потрібно: чистий клон, запуск на прихованих парах і порівняння з еталоном виконує асистент (розділ «The check»). На захисті 18.12 потрібна лише одна жива зміна (прибрати один елемент системи й перезапустити), яку може запропонувати й асистент. Якщо так підходить, я передам це як зміну завдання.

### Teacher's words

- мені для лекції насправді потрібна одна якісна ілюстрація наближення функції. Я надішлю свою функцію всім.
- Давайте залишимо у здачі тільки графік для неї у векторному форматі.
- Репозиторії відкривати й змінювати вхід при оцінюванні не буду.

### Assignment details

- The outcome is code: a program that returns the approximation, error decay, Bessel sums and a completeness verdict with certificate, plus a test suite.
- Hidden test suite: 8 held-out pairs chosen after the deadline, TA re-runs from a clean clone; pass mark at least 6 of 8.
- Defence includes one live change (dropping one element from the system) and a rerun.

### Why

Replacing the hand-in with a single graph for one function sent to everyone removes the working re-runnable program (C2) and the check on unseen inputs (C3, I3). It also fixes the target for all students, so they make no choices (I2), and the learning goal of certifying completeness is lost (I1). The teacher's actual need, one good vector illustration, can be met without these losses.
