import numpy as np
import pytest
import soundfile as sf

from ukrainian_tts.cli import (
    DEFAULT_CHUNK_SIZE,
    DEVICE_CHOICES,
    build_argument_parser,
    chunk_text,
    format_progress_bar,
    _resolve_device,
    synthesise_file,
)


class DummyTTS:
    def __init__(self):
        self.calls = []

    def tts(self, text, voice, stress, output_fp):
        self.calls.append((text, voice, stress))
        tones = np.linspace(-0.5, 0.5, num=100, dtype=np.float32)
        sf.write(output_fp, tones, 22050, format="wav")
        output_fp.seek(0)
        return output_fp, text.upper()


def test_chunk_text_respects_limits():
    text = "Перше речення. Друге речення. Третє речення."
    chunks = chunk_text(text, limit=20)

    assert all(len(chunk) <= 20 for chunk in chunks)
    assert len(chunks) == 3


def test_chunk_text_handles_empty_input():
    assert chunk_text("   \n  ") == []


def test_format_progress_bar():
    bar = format_progress_bar(2, 5, width=10)
    assert "2/5" in bar
    assert bar.startswith("|███")


def test_synthesise_file_creates_audio(tmp_path):
    input_path = tmp_path / "book.txt"
    input_path.write_text("Перша. Друга.", encoding="utf-8")
    output_path = tmp_path / "book.wav"
    stressed_path = tmp_path / "stressed.txt"

    dummy = DummyTTS()
    synthesise_file(
        input_path,
        output_path,
        voice="tetiana",
        stress="dictionary",
        chunk_size=10,
        tts_engine=dummy,
        show_progress=False,
        stressed_output=stressed_path,
    )

    assert output_path.exists()
    assert stressed_path.read_text(encoding="utf-8") == "ПЕРША.\n\nДРУГА."
    assert [call[0] for call in dummy.calls] == ["Перша.", "Друга."]


def test_argument_parser_defaults():
    parser = build_argument_parser()
    args = parser.parse_args([])

    assert args.input == r"C:\book\book.txt"
    assert args.output == "book.wav"
    assert args.chunk_size == DEFAULT_CHUNK_SIZE
    assert args.device == DEVICE_CHOICES[0]


def test_resolve_device_auto_cpu(monkeypatch):
    monkeypatch.setattr("ukrainian_tts.cli.is_available", lambda: False)
    assert _resolve_device("auto") == "cpu"


def test_resolve_device_cuda_requires_gpu(monkeypatch):
    monkeypatch.setattr("ukrainian_tts.cli.is_available", lambda: False)
    with pytest.raises(RuntimeError):
        _resolve_device("cuda")
