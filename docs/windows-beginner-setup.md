# Початок роботи на Windows для повного новачка

Цей гайд пояснює, як запустити офлайн-озвучування тексту на Windows, навіть якщо ви вперше працюєте з Python.

## 1. Встановіть Python
1. Відкрийте сайт [https://www.python.org/downloads/windows/](https://www.python.org/downloads/windows/).
2. Завантажте останній **Windows installer (64-bit)** для Python 3.10 або новішого.
3. Запустіть інсталятор і поставте галочку **"Add Python to PATH"**.
4. Натисніть **Install Now** та дочекайтеся завершення встановлення.

> Перевірка: відкрийте меню «Пуск», наберіть *cmd* і запустіть **Командний рядок**. Введіть `python --version`. Якщо зʼявився номер версії (наприклад, `Python 3.11.7`), усе добре.

## 2. Завантажте вихідний код
Є два варіанти:

### A. Через Git (рекомендується)
1. Завантажте Git із [https://git-scm.com/download/win](https://git-scm.com/download/win) та встановіть його з налаштуваннями за замовчуванням.
2. Відкрийте меню «Пуск» → **Terminal** або **PowerShell** (можна через `Win` + `X`).
3. Створіть теку, у якій зберігатимете проєкт:
   ```powershell
   mkdir C:\ukrainian-tts
   cd C:\ukrainian-tts
   ```
4. Клонуйте репозиторій:
   ```powershell
   git clone https://github.com/robinhad/ukrainian-tts.git
   cd ukrainian-tts
   ```

### B. Архів ZIP (якщо Git не встановлювали)
1. Перейдіть на сторінку репозиторію: <https://github.com/robinhad/ukrainian-tts>.
2. Натисніть **Code → Download ZIP**.
3. Розпакуйте архів, наприклад у `C:\ukrainian-tts`.
4. Відкрийте PowerShell і перейдіть у теку з розпакованими файлами:
   ```powershell
   cd C:\ukrainian-tts
   ```

> **Важливо:** усі наступні команди потрібно виконувати всередині теки, де лежить `requirements.txt`.

## 3. (Необовʼязково) створіть віртуальне середовище
Цей крок дозволяє не змішувати пакети з іншими проєктами.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Якщо побачили попередження про політику виконання, дозвольте PowerShell запускати локальні скрипти:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\.venv\Scripts\Activate.ps1
```

Щоб вийти з середовища пізніше, введіть `deactivate`.

## 4. Встановіть залежності та драйвери GPU
Переконайтеся, що ви в теці з файлом `requirements.txt`, і виконайте:
```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```
> Перший запуск може бути довгим: завантажуються моделі (кілька сотень мегабайт) та бібліотеки на кшталт PyTorch.

> **NVIDIA GPU:** для використання відеокарти (наприклад, GTX 1660) переконайтеся, що встановлені останні драйвери NVIDIA та CUDA Runtime. Якщо драйвери відсутні, встановіть їх із [офіційного сайту NVIDIA](https://www.nvidia.com/Download/index.aspx) і перезавантажте ПК.

## 5. Підготуйте текст
1. Створіть теку `C:\book` (можна в «Провіднику» або командою `mkdir C:\book`).
2. Відкрийте «Блокнот» і збережіть файл `C:\book\book.txt` у кодуванні UTF-8 (звичайне збереження в сучасному «Блокноті» вже підходить).
3. Вставте текст, який потрібно озвучити.

## 6. Запустіть озвучування
У тому ж PowerShell введіть:
```powershell
python -m ukrainian_tts.cli -i C:\book\book.txt -o C:\book\book.wav
```

- У консолі буде рухатися прогрес-бар.
- Готове озвучення зʼявиться у файлі `C:\book\book.wav`.

## 7. Додаткові опції (за бажанням)
- `--voice tetiana` – обрати інший голос (`tetiana`, `mykyta`, `lada`, `dmytro`, `oleksa`).
- `--stress model` – використовувати модель для розстановки наголосів.
- `--chunk-size 1200` – змінити розмір текстових блоків, якщо програма видає помилки памʼяті.
- `--stressed-output C:\book\accented.txt` – зберегти текст з позначеними наголосами.
- `--device cpu` – примусово запустити синтез на процесорі, якщо GPU тимчасово недоступний.
- `--no-progress` – вимкнути прогрес-бар.

Дізнатися про всі параметри можна через:
```powershell
python -m ukrainian_tts.cli --help
```

## 8. Типові проблеми та рішення
| Проблема | Як виправити |
| --- | --- |
| `python` не знайдено | Перезавантажте PowerShell після встановлення Python або встановіть Python повторно з галочкою «Add Python to PATH». |
| Помилка про відсутність `requirements.txt` | Перевірте, що ви виконали `cd` у теку з проєктом. |
| Відмова у запуску скрипта `Activate.ps1` | Виконайте `Set-ExecutionPolicy RemoteSigned -Scope CurrentUser` у PowerShell і повторіть активацію середовища. |
| Нестача вільного місця | Переконайтеся, що на диску залишилося кілька гігабайтів – моделі займають багато місця. |

Після першого успішного запуску ви можете повторювати крок 6 для нових текстів.
