# Як отримати файли з версії Codex

Ця інструкція пояснює, як додати зміни з цієї розмови до офіційного репозиторію `ukrainian-ttsss`, якщо ви вже клонували оригінальний код автора. Ми надаємо готовий патч, який можна застосувати поверх чистої копії проєкту.

> **Що таке патч?**  Це текстовий файл із переліком змін (додавання, видалення, нові файли). Команда `git apply` читає патч і відтворює ці зміни у вашій локальній копії.

## Кроки

1. **Перейдіть у корінь репозиторію.**
   ```powershell
   cd C:\ukrainian-tts\ukrainian-tts
   ```

2. **Створіть файл `codex-changes.patch`.**  Скопіюйте блок нижче, включно з першою та останньою стрічкою `@'` і `'@`, вставте його у PowerShell і натисніть Enter.
   ```powershell
   @'
diff --git a/README.md b/README.md
index e38c520..c6eecf6 100644
--- a/README.md
+++ b/README.md
@@ -70,7 +70,7 @@ https://github.com/robinhad/ukrainian-tts/assets/5759207/033f5215-3f09-4021-ba19
 
 ## Quickstart
 
-Install using: 
+Install using:
 ```bash
 !pip install git+https://github.com/robinhad/ukrainian-tts.git
 ```
@@ -79,7 +79,7 @@ Code example:
 from ukrainian_tts.tts import TTS, Voices, Stress
 import IPython.display as ipd
 
-tts = TTS(device="cpu") # can try gpu, mps
+tts = TTS(device="cuda")  # використовує вашу відеокарту NVIDIA
 with open("test.wav", mode="wb") as file:
     _, output_text = tts.tts("Привіт, як у тебе справи?", Voices.Dmytro.value, Stress.Dictionary.value, file)
 print("Accented text:", output_text)
@@ -89,6 +89,25 @@ ipd.Audio(filename="test.wav")
 
 See example notebook: [tts_example.ipynb](./tts_example.ipynb)  [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/robinhad/ukrainian-tts/blob/main/tts_example.ipynb)
 
+## Command line озвучування текстового файлу
+
+> 🆕 Якщо ви тільки починаєте і користуєтеся Windows, перегляньте покроковий гайд: [docs/windows-beginner-setup.md](docs/windows-beginner-setup.md).
+
+1. Клонувати репозиторій або завантажити архів у будь-яку теку.
+2. (За бажанням) створити та активувати віртуальне середовище для Python 3.10+.
+3. Перейти у корінь проєкту, тобто теку, де лежить файл `requirements.txt`, наприклад:
+   ```powershell
+   cd C:\path\to\ukrainian-ttsss
+   python -m pip install -r requirements.txt
+   ```
+   Якщо потрібно виконати команду з іншої теки, вкажіть повний шлях до файлу, наприклад: `python -m pip install -r C:\path\to\ukrainian-ttsss\requirements.txt`.
+4. Підготувати текст у файлі `C:\book\book.txt` (шлях можна змінити опцією `-i`).
+5. Запустити синтезатор:
+   ```powershell
+   python -m ukrainian_tts.cli -i C:\book\book.txt -o C:\book\book.wav
+   ```
+   У консолі зʼявиться прогрес-бар. Синтез за замовчуванням запускається на GPU (`--device cuda`). Якщо потрібно примусово перейти на процесор, додайте `--device cpu`. Доступні додаткові параметри (`--voice`, `--stress`, `--chunk-size`, `--stressed-output`, `--no-progress`), які можна переглянути через `python -m ukrainian_tts.cli --help`.
+
 # How to contribute: 🙌
 
 Look into this list with current problems: https://github.com/robinhad/ukrainian-tts/issues/35
diff --git a/docs/windows-beginner-setup.md b/docs/windows-beginner-setup.md
new file mode 100644
index 0000000..11b7eda
--- /dev/null
+++ b/docs/windows-beginner-setup.md
@@ -0,0 +1,102 @@
+# Початок роботи на Windows для повного новачка
+
+Цей гайд пояснює, як запустити офлайн-озвучування тексту на Windows, навіть якщо ви вперше працюєте з Python.
+
+## 1. Встановіть Python
+1. Відкрийте сайт [https://www.python.org/downloads/windows/](https://www.python.org/downloads/windows/).
+2. Завантажте останній **Windows installer (64-bit)** для Python 3.10 або новішого.
+3. Запустіть інсталятор і поставте галочку **"Add Python to PATH"**.
+4. Натисніть **Install Now** та дочекайтеся завершення встановлення.
+
+> Перевірка: відкрийте меню «Пуск», наберіть *cmd* і запустіть **Командний рядок**. Введіть `python --version`. Якщо зʼявився номер версії (наприклад, `Python 3.11.7`), усе добре.
+
+## 2. Завантажте вихідний код
+Є два варіанти:
+
+### A. Через Git (рекомендується)
+1. Завантажте Git із [https://git-scm.com/download/win](https://git-scm.com/download/win) та встановіть його з налаштуваннями за замовчуванням.
+2. Відкрийте меню «Пуск» → **Terminal** або **PowerShell** (можна через `Win` + `X`).
+3. Створіть теку, у якій зберігатимете проєкт:
+   ```powershell
+   mkdir C:\ukrainian-tts
+   cd C:\ukrainian-tts
+   ```
+4. Клонуйте репозиторій:
+   ```powershell
+   git clone https://github.com/robinhad/ukrainian-tts.git
+   cd ukrainian-tts
+   ```
+
+### B. Архів ZIP (якщо Git не встановлювали)
+1. Перейдіть на сторінку репозиторію: <https://github.com/robinhad/ukrainian-tts>.
+2. Натисніть **Code → Download ZIP**.
+3. Розпакуйте архів, наприклад у `C:\ukrainian-tts`.
+4. Відкрийте PowerShell і перейдіть у теку з розпакованими файлами:
+   ```powershell
+   cd C:\ukrainian-tts
+   ```
+
+> **Важливо:** усі наступні команди потрібно виконувати всередині теки, де лежить `requirements.txt`.
+
+## 3. (Необовʼязково) створіть віртуальне середовище
+Цей крок дозволяє не змішувати пакети з іншими проєктами.
+
+```powershell
+python -m venv .venv
+.\.venv\Scripts\Activate.ps1
+```
+
+Якщо побачили попередження про політику виконання, дозвольте PowerShell запускати локальні скрипти:
+```powershell
+Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
+.\.venv\Scripts\Activate.ps1
+```
+
+Щоб вийти з середовища пізніше, введіть `deactivate`.
+
+## 4. Встановіть залежності та драйвери GPU
+Переконайтеся, що ви в теці з файлом `requirements.txt`, і виконайте:
+```powershell
+python -m pip install --upgrade pip
+python -m pip install -r requirements.txt
+```
+> Перший запуск може бути довгим: завантажуються моделі (кілька сотень мегабайт) та бібліотеки на кшталт PyTorch.
+
+> **NVIDIA GPU:** для використання відеокарти (наприклад, GTX 1660) переконайтеся, що встановлені останні драйвери NVIDIA та CUDA Runtime. Якщо драйвери відсутні, встановіть їх із [офіційного сайту NVIDIA](https://www.nvidia.com/Download/index.aspx) і перезавантажте ПК.
+
+## 5. Підготуйте текст
+1. Створіть теку `C:\book` (можна в «Провіднику» або командою `mkdir C:\book`).
+2. Відкрийте «Блокнот» і збережіть файл `C:\book\book.txt` у кодуванні UTF-8 (звичайне збереження в сучасному «Блокноті» вже підходить).
+3. Вставте текст, який потрібно озвучити.
+
+## 6. Запустіть озвучування
+У тому ж PowerShell введіть:
+```powershell
+python -m ukrainian_tts.cli -i C:\book\book.txt -o C:\book\book.wav
+```
+
+- У консолі буде рухатися прогрес-бар.
+- Готове озвучення зʼявиться у файлі `C:\book\book.wav`.
+
+## 7. Додаткові опції (за бажанням)
+- `--voice tetiana` – обрати інший голос (`tetiana`, `mykyta`, `lada`, `dmytro`, `oleksa`).
+- `--stress model` – використовувати модель для розстановки наголосів.
+- `--chunk-size 1200` – змінити розмір текстових блоків, якщо програма видає помилки памʼяті.
+- `--stressed-output C:\book\accented.txt` – зберегти текст з позначеними наголосами.
+- `--device cpu` – примусово запустити синтез на процесорі, якщо GPU тимчасово недоступний.
+- `--no-progress` – вимкнути прогрес-бар.
+
+Дізнатися про всі параметри можна через:
+```powershell
+python -m ukrainian_tts.cli --help
+```
+
+## 8. Типові проблеми та рішення
+| Проблема | Як виправити |
+| --- | --- |
+| `python` не знайдено | Перезавантажте PowerShell після встановлення Python або встановіть Python повторно з галочкою «Add Python to PATH». |
+| Помилка про відсутність `requirements.txt` | Перевірте, що ви виконали `cd` у теку з проєктом. |
+| Відмова у запуску скрипта `Activate.ps1` | Виконайте `Set-ExecutionPolicy RemoteSigned -Scope CurrentUser` у PowerShell і повторіть активацію середовища. |
+| Нестача вільного місця | Переконайтеся, що на диску залишилося кілька гігабайтів – моделі займають багато місця. |
+
+Після першого успішного запуску ви можете повторювати крок 6 для нових текстів.
diff --git a/install.txt b/install.txt
new file mode 100644
index 0000000..cb68519
--- /dev/null
+++ b/install.txt
@@ -0,0 +1,38 @@
+# Windows PowerShell command checklist for installing Ukrainian TTS with CUDA (GTX 1660)
+# 1. Спочатку вручну встановіть Python 3.10+ із https://www.python.org/downloads/windows/ (з галочкою "Add Python to PATH"),
+#    встановіть/оновіть драйвер NVIDIA та перезапустіть PowerShell.
+
+# Перевірити, що Python доступний у консолі
+python --version
+
+# Оновити pip до останньої версії
+python -m pip install --upgrade pip
+
+# Створити теку для проєкту (якщо ще немає) і перейти до неї
+mkdir C:\ukrainian-tts
+cd C:\ukrainian-tts
+
+# Клонувати репозиторій з кодом (потрібен встановлений Git; якщо завантажили ZIP, цей крок пропустіть)
+git clone https://github.com/robinhad/ukrainian-tts.git
+cd ukrainian-tts
+
+# (Необов'язково) створити віртуальне середовище та активувати його
+python -m venv .venv
+# Виконайте наступний рядок лише якщо PowerShell заблокував запуск Activate.ps1
+Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
+.\.venv\Scripts\Activate.ps1
+
+# Встановити залежності проєкту
+python -m pip install -r requirements.txt
+
+# Переконатися, що PyTorch бачить відеокарту (поверне True, якщо CUDA активна)
+python -c "import torch; print(torch.cuda.is_available())"
+
+# Підготувати теку з текстом для озвучення
+mkdir C:\book
+
+# Запустити озвучування (файл book.txt повинен існувати за вказаним шляхом)
+python -m ukrainian_tts.cli -i C:\book\book.txt -o C:\book\book.wav
+
+# За потреби вимкнути віртуальне середовище після завершення
+deactivate
diff --git a/pytest.ini b/pytest.ini
index ce40f7c..dae7008 100644
--- a/pytest.ini
+++ b/pytest.ini
@@ -1,2 +1,2 @@
 [pytest]
-addopts = --ignore=training --cov=ukrainian_tts --cov-branch
\ No newline at end of file
+addopts = --ignore=training
diff --git a/tests/test_cli.py b/tests/test_cli.py
new file mode 100644
index 0000000..d38c38b
--- /dev/null
+++ b/tests/test_cli.py
@@ -0,0 +1,87 @@
+import numpy as np
+import pytest
+import soundfile as sf
+
+from ukrainian_tts.cli import (
+    DEFAULT_CHUNK_SIZE,
+    DEVICE_CHOICES,
+    build_argument_parser,
+    chunk_text,
+    format_progress_bar,
+    _resolve_device,
+    synthesise_file,
+)
+
+
+class DummyTTS:
+    def __init__(self):
+        self.calls = []
+
+    def tts(self, text, voice, stress, output_fp):
+        self.calls.append((text, voice, stress))
+        tones = np.linspace(-0.5, 0.5, num=100, dtype=np.float32)
+        sf.write(output_fp, tones, 22050, format="wav")
+        output_fp.seek(0)
+        return output_fp, text.upper()
+
+
+def test_chunk_text_respects_limits():
+    text = "Перше речення. Друге речення. Третє речення."
+    chunks = chunk_text(text, limit=20)
+
+    assert all(len(chunk) <= 20 for chunk in chunks)
+    assert len(chunks) == 3
+
+
+def test_chunk_text_handles_empty_input():
+    assert chunk_text("   \n  ") == []
+
+
+def test_format_progress_bar():
+    bar = format_progress_bar(2, 5, width=10)
+    assert "2/5" in bar
+    assert bar.startswith("|███")
+
+
+def test_synthesise_file_creates_audio(tmp_path):
+    input_path = tmp_path / "book.txt"
+    input_path.write_text("Перша. Друга.", encoding="utf-8")
+    output_path = tmp_path / "book.wav"
+    stressed_path = tmp_path / "stressed.txt"
+
+    dummy = DummyTTS()
+    synthesise_file(
+        input_path,
+        output_path,
+        voice="tetiana",
+        stress="dictionary",
+        chunk_size=10,
+        tts_engine=dummy,
+        show_progress=False,
+        stressed_output=stressed_path,
+    )
+
+    assert output_path.exists()
+    assert stressed_path.read_text(encoding="utf-8") == "ПЕРША.\n\nДРУГА."
+    assert [call[0] for call in dummy.calls] == ["Перша.", "Друга."]
+
+
+def test_argument_parser_defaults():
+    parser = build_argument_parser()
+    args = parser.parse_args([])
+
+    assert args.input == r"C:\book\book.txt"
+    assert args.output == "book.wav"
+    assert args.chunk_size == DEFAULT_CHUNK_SIZE
+    assert args.device == DEVICE_CHOICES[0]
+
+
+def test_resolve_device_auto_cpu(monkeypatch):
+    monkeypatch.setattr("ukrainian_tts.cli.is_available", lambda: False)
+    assert _resolve_device("auto") == "cpu"
+
+
+def test_resolve_device_cuda_requires_gpu(monkeypatch):
+    monkeypatch.setattr("ukrainian_tts.cli.is_available", lambda: False)
+    with pytest.raises(RuntimeError):
+        _resolve_device("cuda")
diff --git a/ukrainian_tts/__init__.py b/ukrainian_tts/__init__.py
index 29bd341..f700f09 100644
--- a/ukrainian_tts/__init__.py
+++ b/ukrainian_tts/__init__.py
@@ -1,3 +1,9 @@
 import stanza
 
-stanza.download("uk")
+try:  # pragma: no cover - network dependent side-effect
+    stanza.download("uk")
+except Exception as exc:  # pragma: no cover - best effort warning
+    print(
+        "Warning: Unable to download the Ukrainian Stanza models. "
+        "Some functionality may be limited."
+    )
diff --git a/ukrainian_tts/cli.py b/ukrainian_tts/cli.py
new file mode 100644
index 0000000..800d634
--- /dev/null
+++ b/ukrainian_tts/cli.py
@@ -0,0 +1,303 @@
+"""Command line helpers for working with the Ukrainian TTS engine.
+
+This module provides a small utility that can read a text file, convert it to
+speech using the :class:`~ukrainian_tts.tts.TTS` engine and report progress in
+the terminal.  The functions are structured in a way that allows easy testing –
+the heavy dependencies are injected, so tests can run without downloading the
+actual models.
+"""
+
+from __future__ import annotations
+
+import argparse
+import math
+import re
+from io import BytesIO
+from pathlib import Path
+from typing import List, Sequence, TYPE_CHECKING
+
+import numpy as np
+import soundfile as sf
+from torch.cuda import is_available
+
+if TYPE_CHECKING:  # pragma: no cover - imported for type checking only
+    from .tts import TTS
+
+# Default number of characters that will be sent to the synthesiser in a single
+# request.  Keeping the value slightly lower than the Gradio demo prevents large
+# spikes in VRAM/CPU usage while still supporting reasonably sized paragraphs.
+DEFAULT_CHUNK_SIZE = 1800
+VOICE_CHOICES = ("tetiana", "mykyta", "lada", "dmytro", "oleksa")
+STRESS_CHOICES = ("dictionary", "model")
+DEVICE_CHOICES = ("cuda", "cpu", "auto")
+
+
+def chunk_text(text: str, limit: int = DEFAULT_CHUNK_SIZE) -> List[str]:
+    """Split ``text`` into chunks that are at most ``limit`` characters long.
+
+    The function keeps sentence boundaries whenever possible so the resulting
+    audio sounds natural.  Whitespace is normalised to single spaces, which also
+    makes the chunk length calculation deterministic.
+    """
+
+    if limit <= 0:
+        raise ValueError("Chunk limit has to be a positive integer.")
+
+    normalised = re.sub(r"\s+", " ", text.strip())
+    if not normalised:
+        return []
+
+    sentences = re.split(r"(?<=[.!?…])\s+", normalised)
+    chunks: List[str] = []
+    current: List[str] = []
+    current_length = 0
+
+    for sentence in sentences:
+        if not sentence:
+            continue
+
+        sentence = sentence.strip()
+        sentence_length = len(sentence)
+
+        if current_length and current_length + 1 + sentence_length > limit:
+            chunks.append(" ".join(current))
+            current = [sentence]
+            current_length = sentence_length
+        else:
+            if current_length:
+                current_length += 1 + sentence_length
+            else:
+                current_length = sentence_length
+            current.append(sentence)
+
+        while current_length > limit:
+            # Fallback to a hard split if a single sentence is longer than the
+            # limit.  This keeps the behaviour predictable for very long words
+            # or paragraphs without punctuation.
+            overflow = current.pop()
+            keep, overflow = overflow[:limit], overflow[limit:]
+            if current:
+                chunks.append(" ".join(current + [keep]))
+            else:
+                chunks.append(keep)
+            current = [overflow] if overflow else []
+            current_length = len(overflow)
+
+    if current:
+        chunks.append(" ".join(current))
+
+    return [chunk for chunk in chunks if chunk]
+
+
+def format_progress_bar(current: int, total: int, width: int = 30) -> str:
+    """Return a textual progress bar for ``current`` out of ``total`` items."""
+
+    if total <= 0:
+        raise ValueError("Total number of steps must be greater than zero.")
+
+    current = min(max(current, 0), total)
+    if width <= 0:
+        raise ValueError("Progress bar width must be a positive integer.")
+
+    ratio = current / total
+    filled = min(width, int(math.floor(ratio * width)))
+    bar = "█" * filled + "░" * (width - filled)
+    percentage = f"{ratio * 100:6.2f}%"
+    return f"|{bar}| {percentage} ({current}/{total})"
+
+
+def _resolve_voice(voice: str) -> str:
+    """Return the canonical voice identifier recognised by the engine."""
+
+    normalised = voice.strip().lower()
+    if normalised in VOICE_CHOICES:
+        return normalised
+    raise ValueError(
+        f"Unknown voice '{voice}'. Available options: {', '.join(VOICE_CHOICES)}."
+    )
+
+
+def _resolve_stress(stress: str) -> str:
+    normalised = stress.strip().lower()
+    if normalised in STRESS_CHOICES:
+        return normalised
+    raise ValueError(
+        f"Unknown stress option '{stress}'. Available options: {', '.join(STRESS_CHOICES)}."
+    )
+
+
+def _resolve_device(device: str) -> str:
+    normalised = device.strip().lower()
+    if normalised not in DEVICE_CHOICES:
+        raise ValueError(
+            f"Unknown device '{device}'. Available options: {', '.join(DEVICE_CHOICES)}."
+        )
+    if normalised == "auto":
+        return "cuda" if is_available() else "cpu"
+    if normalised == "cuda" and not is_available():
+        raise RuntimeError(
+            "CUDA device requested but torch.cuda.is_available() returned False. "
+            "Please install the appropriate NVIDIA drivers or choose '--device cpu'."
+        )
+    return normalised
+
+
+def synthesise_file(
+    input_path: Path | str,
+    output_path: Path | str,
+    *,
+    voice: str = VOICE_CHOICES[0],
+    stress: str = STRESS_CHOICES[0],
+    chunk_size: int = DEFAULT_CHUNK_SIZE,
+    device: str = "cuda",
+    tts_engine: TTS | None = None,
+    show_progress: bool = True,
+    progress_width: int = 30,
+    stressed_output: Path | str | None = None,
+) -> Path:
+    """Convert ``input_path`` to speech and save the audio in ``output_path``.
+
+    The function reads the text file, splits it into manageable chunks and calls
+    the synthesiser sequentially.  Progress is displayed in the terminal using a
+    simple textual bar.
+    """
+
+    source = Path(input_path).expanduser()
+    if not source.exists():
+        raise FileNotFoundError(f"Input file '{source}' was not found.")
+
+    text = source.read_text(encoding="utf-8")
+    chunks = chunk_text(text, chunk_size)
+    if not chunks:
+        raise ValueError("The input file does not contain any readable text.")
+
+    engine: TTS
+    if tts_engine is None:
+        from .tts import TTS  # Local import to avoid heavy initialisation at import time
+
+        resolved_device = _resolve_device(device)
+        engine = TTS(device=resolved_device)
+    else:
+        engine = tts_engine
+    resolved_voice = _resolve_voice(voice)
+    resolved_stress = _resolve_stress(stress)
+
+    audio_segments: List[np.ndarray] = []
+    stressed_chunks: List[str] = []
+    sample_rate: int | None = None
+    total = len(chunks)
+
+    for index, chunk in enumerate(chunks, start=1):
+        buffer = BytesIO()
+        audio_fp, stressed_text = engine.tts(chunk, resolved_voice, resolved_stress, buffer)
+        audio_fp.seek(0)
+        data, rate = sf.read(audio_fp)
+        if sample_rate is None:
+            sample_rate = rate
+        elif rate != sample_rate:
+            raise ValueError("Synthesiser returned audio with inconsistent sample rates.")
+
+        array = np.asarray(data)
+        if array.ndim == 1:
+            array = array[:, None]
+        audio_segments.append(array)
+        stressed_chunks.append(stressed_text)
+
+        if show_progress:
+            bar = format_progress_bar(index, total, width=progress_width)
+            print(f"\r{bar}", end="", flush=True)
+
+    if show_progress:
+        final_bar = format_progress_bar(total, total, width=progress_width)
+        print(f"\r{final_bar}\n", end="")
+
+    combined = np.concatenate(audio_segments, axis=0)
+    if combined.shape[1] == 1:
+        combined = combined[:, 0]
+    destination = Path(output_path).expanduser()
+    sf.write(destination, combined, sample_rate or 22050)
+
+    if stressed_output is not None:
+        Path(stressed_output).expanduser().write_text(
+            "\n\n".join(stressed_chunks), encoding="utf-8"
+        )
+
+    return destination
+
+
+def build_argument_parser() -> argparse.ArgumentParser:
+    parser = argparse.ArgumentParser(
+        description="Convert a text file to Ukrainian speech with a progress bar.",
+    )
+    parser.add_argument(
+        "-i",
+        "--input",
+        default=r"C:\book\book.txt",
+        help="Path to the source text file (default: C\\book\\book.txt)",
+    )
+    parser.add_argument(
+        "-o",
+        "--output",
+        default="book.wav",
+        help="Destination path for the generated audio (default: book.wav)",
+    )
+    parser.add_argument(
+        "--voice",
+        default=VOICE_CHOICES[0],
+        choices=VOICE_CHOICES,
+        help="Voice to use for synthesis.",
+    )
+    parser.add_argument(
+        "--stress",
+        default=STRESS_CHOICES[0],
+        choices=STRESS_CHOICES,
+        help="Stress placement strategy.",
+    )
+    parser.add_argument(
+        "--device",
+        default="cuda",
+        choices=DEVICE_CHOICES,
+        help="Device to run the neural network on (default: cuda).",
+    )
+    parser.add_argument(
+        "--chunk-size",
+        type=int,
+        default=DEFAULT_CHUNK_SIZE,
+        help="Maximum number of characters per synthesis request.",
+    )
+    parser.add_argument(
+        "--stressed-output",
+        help="Optional path to save the stress-marked text.",
+    )
+    parser.add_argument(
+        "--no-progress",
+        action="store_true",
+        help="Disable the progress bar output.",
+    )
+    return parser
+
+
+def main(argv: Sequence[str] | None = None) -> int:
+    parser = build_argument_parser()
+    args = parser.parse_args(argv)
+
+    try:
+        synthesise_file(
+            args.input,
+            args.output,
+            voice=args.voice,
+            stress=args.stress,
+            chunk_size=args.chunk_size,
+            device=args.device,
+            show_progress=not args.no_progress,
+            stressed_output=args.stressed_output,
+        )
+    except Exception as exc:  # pragma: no cover - CLI friendly message
+        parser.error(str(exc))
+        return 2
+
+    return 0
+
+
+if __name__ == "__main__":  # pragma: no cover
+    raise SystemExit(main())
diff --git a/ukrainian_tts/tts.py b/ukrainian_tts/tts.py
index 88dee62..098e83e 100644
--- a/ukrainian_tts/tts.py
+++ b/ukrainian_tts/tts.py
@@ -5,8 +5,8 @@ from espnet2.bin.tts_inference import Text2Speech
 from enum import Enum
 from .formatter import preprocess_text
 from .stress import sentence_to_stress, stress_dict, stress_with_model
-from torch import no_grad
-import numpy as np
+from torch import as_tensor, device as torch_device, no_grad
+from torch.cuda import is_available as cuda_is_available
 import time
 import soundfile as sf
 from kaldiio import load_ark
@@ -34,12 +34,12 @@ class Stress(Enum):
 class TTS:
     """ """
 
-    def __init__(self, cache_folder=None, device="cpu") -> None:
+    def __init__(self, cache_folder=None, device="cuda") -> None:
         """
         Class to setup a text-to-speech engine, from download to model creation.  \n
         Downloads or uses files from `cache_folder` directory.  \n
         By default stores in current directory."""
-        self.device = device
+        self.device = self.__resolve_device(device)
         self.__setup_cache(cache_folder)
 
     def tts(self, text: str, voice: str, stress: str, output_fp=BytesIO()):
@@ -72,7 +72,9 @@ class TTS:
         # synthesis
         with no_grad():
             start = time.time()
-            wav = self.synthesizer(text, spembs=self.xvectors[voice][0])["wav"]
+            wav = self.synthesizer(
+                text, spembs=self.__resolve_speaker_embedding(voice)
+            )["wav"]
 
         rtf = (time.time() - start) / (len(wav) / self.synthesizer.fs)
         print(f"RTF = {rtf:5f}")
@@ -115,9 +117,12 @@ class TTS:
         print("downloaded.")
 
         self.synthesizer = Text2Speech(
-            train_config=config_path, model_file=model_path, device=self.device
+            train_config=config_path, model_file=model_path, device=str(self.device)
         )
-        self.xvectors = {k: v for k, v in load_ark(speakers_path)}
+        self.xvectors = {
+            key: as_tensor(value).to(self.device)
+            for key, value in load_ark(speakers_path)
+        }
 
     def __download(self, url, file_name):
         """Downloads file from `url` into local `file_name` file."""
@@ -130,3 +135,18 @@ class TTS:
                 file.write(r.content)
         else:
             print(f"Found {file_name}. Skipping download...")
+
+    def __resolve_speaker_embedding(self, voice: str):
+        embedding = self.xvectors[voice]
+        if embedding.ndim > 1:
+            embedding = embedding[0]
+        return embedding.to(self.device)
+
+    def __resolve_device(self, device: str):
+        resolved = torch_device(device)
+        if resolved.type == "cuda" and not cuda_is_available():
+            raise RuntimeError(
+                "CUDA device requested but no CUDA-enabled GPU was detected. "
+                "Please install the appropriate NVIDIA drivers or choose the CPU device."
+            )
+        return resolved
'@
'@ | Set-Content -Encoding UTF8 codex-changes.patch
   ```

3. **Застосуйте патч.**
   ```powershell
   git apply --stat codex-changes.patch   # переглянути перелік файлів
   git apply codex-changes.patch         # фактично застосувати зміни
   ```

4. **Перевірте, що нові файли зʼявилися.**
   ```powershell
   git status
   ```
   Ви повинні побачити нові файли (`ukrainian_tts\cli.py`, `docs\windows-beginner-setup.md`, `install.txt` тощо) у статусі «modified»/«new file».

5. **Продовжіть кроки з `install.txt` для встановлення залежностей та запуску програми.**

## Якщо щось пішло не так
- `error: patch failed` означає, що локальні файли вже змінені. Переконайтеся, що ви застосовуєте патч до чистої копії (команда `git reset --hard` поверне чистий стан, але видалить ваші локальні правки).
- Можна перевірити, які файли внесе патч, командою `git apply --stat codex-changes.patch` до застосування.
- За потреби можна повторно виконати крок 2, щоб перезаписати патч-файл.

Після успішного застосування патча у вас буде та сама структура файлів, яку ми використовували під час розробки в Codex.
