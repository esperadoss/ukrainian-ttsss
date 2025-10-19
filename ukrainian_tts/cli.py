"""Command line helpers for working with the Ukrainian TTS engine.

This module provides a small utility that can read a text file, convert it to
speech using the :class:`~ukrainian_tts.tts.TTS` engine and report progress in
the terminal.  The functions are structured in a way that allows easy testing –
the heavy dependencies are injected, so tests can run without downloading the
actual models.
"""

from __future__ import annotations

import argparse
import math
import re
from io import BytesIO
from pathlib import Path
from typing import List, Sequence, TYPE_CHECKING

import numpy as np
import soundfile as sf
from torch.cuda import is_available

if TYPE_CHECKING:  # pragma: no cover - imported for type checking only
    from .tts import TTS

# Default number of characters that will be sent to the synthesiser in a single
# request.  Keeping the value slightly lower than the Gradio demo prevents large
# spikes in VRAM/CPU usage while still supporting reasonably sized paragraphs.
DEFAULT_CHUNK_SIZE = 1800
VOICE_CHOICES = ("tetiana", "mykyta", "lada", "dmytro", "oleksa")
STRESS_CHOICES = ("dictionary", "model")
DEVICE_CHOICES = ("cuda", "cpu", "auto")


def chunk_text(text: str, limit: int = DEFAULT_CHUNK_SIZE) -> List[str]:
    """Split ``text`` into chunks that are at most ``limit`` characters long.

    The function keeps sentence boundaries whenever possible so the resulting
    audio sounds natural.  Whitespace is normalised to single spaces, which also
    makes the chunk length calculation deterministic.
    """

    if limit <= 0:
        raise ValueError("Chunk limit has to be a positive integer.")

    normalised = re.sub(r"\s+", " ", text.strip())
    if not normalised:
        return []

    sentences = re.split(r"(?<=[.!?…])\s+", normalised)
    chunks: List[str] = []
    current: List[str] = []
    current_length = 0

    for sentence in sentences:
        if not sentence:
            continue

        sentence = sentence.strip()
        sentence_length = len(sentence)

        if current_length and current_length + 1 + sentence_length > limit:
            chunks.append(" ".join(current))
            current = [sentence]
            current_length = sentence_length
        else:
            if current_length:
                current_length += 1 + sentence_length
            else:
                current_length = sentence_length
            current.append(sentence)

        while current_length > limit:
            # Fallback to a hard split if a single sentence is longer than the
            # limit.  This keeps the behaviour predictable for very long words
            # or paragraphs without punctuation.
            overflow = current.pop()
            keep, overflow = overflow[:limit], overflow[limit:]
            if current:
                chunks.append(" ".join(current + [keep]))
            else:
                chunks.append(keep)
            current = [overflow] if overflow else []
            current_length = len(overflow)

    if current:
        chunks.append(" ".join(current))

    return [chunk for chunk in chunks if chunk]


def format_progress_bar(current: int, total: int, width: int = 30) -> str:
    """Return a textual progress bar for ``current`` out of ``total`` items."""

    if total <= 0:
        raise ValueError("Total number of steps must be greater than zero.")

    current = min(max(current, 0), total)
    if width <= 0:
        raise ValueError("Progress bar width must be a positive integer.")

    ratio = current / total
    filled = min(width, int(math.floor(ratio * width)))
    bar = "█" * filled + "░" * (width - filled)
    percentage = f"{ratio * 100:6.2f}%"
    return f"|{bar}| {percentage} ({current}/{total})"


def _resolve_voice(voice: str) -> str:
    """Return the canonical voice identifier recognised by the engine."""

    normalised = voice.strip().lower()
    if normalised in VOICE_CHOICES:
        return normalised
    raise ValueError(
        f"Unknown voice '{voice}'. Available options: {', '.join(VOICE_CHOICES)}."
    )


def _resolve_stress(stress: str) -> str:
    normalised = stress.strip().lower()
    if normalised in STRESS_CHOICES:
        return normalised
    raise ValueError(
        f"Unknown stress option '{stress}'. Available options: {', '.join(STRESS_CHOICES)}."
    )


def _resolve_device(device: str) -> str:
    normalised = device.strip().lower()
    if normalised not in DEVICE_CHOICES:
        raise ValueError(
            f"Unknown device '{device}'. Available options: {', '.join(DEVICE_CHOICES)}."
        )
    if normalised == "auto":
        return "cuda" if is_available() else "cpu"
    if normalised == "cuda" and not is_available():
        raise RuntimeError(
            "CUDA device requested but torch.cuda.is_available() returned False. "
            "Please install the appropriate NVIDIA drivers or choose '--device cpu'."
        )
    return normalised


def synthesise_file(
    input_path: Path | str,
    output_path: Path | str,
    *,
    voice: str = VOICE_CHOICES[0],
    stress: str = STRESS_CHOICES[0],
    chunk_size: int = DEFAULT_CHUNK_SIZE,
    device: str = "cuda",
    tts_engine: TTS | None = None,
    show_progress: bool = True,
    progress_width: int = 30,
    stressed_output: Path | str | None = None,
) -> Path:
    """Convert ``input_path`` to speech and save the audio in ``output_path``.

    The function reads the text file, splits it into manageable chunks and calls
    the synthesiser sequentially.  Progress is displayed in the terminal using a
    simple textual bar.
    """

    source = Path(input_path).expanduser()
    if not source.exists():
        raise FileNotFoundError(f"Input file '{source}' was not found.")

    text = source.read_text(encoding="utf-8")
    chunks = chunk_text(text, chunk_size)
    if not chunks:
        raise ValueError("The input file does not contain any readable text.")

    engine: TTS
    if tts_engine is None:
        from .tts import TTS  # Local import to avoid heavy initialisation at import time

        resolved_device = _resolve_device(device)
        engine = TTS(device=resolved_device)
    else:
        engine = tts_engine
    resolved_voice = _resolve_voice(voice)
    resolved_stress = _resolve_stress(stress)

    audio_segments: List[np.ndarray] = []
    stressed_chunks: List[str] = []
    sample_rate: int | None = None
    total = len(chunks)

    for index, chunk in enumerate(chunks, start=1):
        buffer = BytesIO()
        audio_fp, stressed_text = engine.tts(chunk, resolved_voice, resolved_stress, buffer)
        audio_fp.seek(0)
        data, rate = sf.read(audio_fp)
        if sample_rate is None:
            sample_rate = rate
        elif rate != sample_rate:
            raise ValueError("Synthesiser returned audio with inconsistent sample rates.")

        array = np.asarray(data)
        if array.ndim == 1:
            array = array[:, None]
        audio_segments.append(array)
        stressed_chunks.append(stressed_text)

        if show_progress:
            bar = format_progress_bar(index, total, width=progress_width)
            print(f"\r{bar}", end="", flush=True)

    if show_progress:
        final_bar = format_progress_bar(total, total, width=progress_width)
        print(f"\r{final_bar}\n", end="")

    combined = np.concatenate(audio_segments, axis=0)
    if combined.shape[1] == 1:
        combined = combined[:, 0]
    destination = Path(output_path).expanduser()
    sf.write(destination, combined, sample_rate or 22050)

    if stressed_output is not None:
        Path(stressed_output).expanduser().write_text(
            "\n\n".join(stressed_chunks), encoding="utf-8"
        )

    return destination


def build_argument_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Convert a text file to Ukrainian speech with a progress bar.",
    )
    parser.add_argument(
        "-i",
        "--input",
        default=r"C:\book\book.txt",
        help="Path to the source text file (default: C\\book\\book.txt)",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="book.wav",
        help="Destination path for the generated audio (default: book.wav)",
    )
    parser.add_argument(
        "--voice",
        default=VOICE_CHOICES[0],
        choices=VOICE_CHOICES,
        help="Voice to use for synthesis.",
    )
    parser.add_argument(
        "--stress",
        default=STRESS_CHOICES[0],
        choices=STRESS_CHOICES,
        help="Stress placement strategy.",
    )
    parser.add_argument(
        "--device",
        default="cuda",
        choices=DEVICE_CHOICES,
        help="Device to run the neural network on (default: cuda).",
    )
    parser.add_argument(
        "--chunk-size",
        type=int,
        default=DEFAULT_CHUNK_SIZE,
        help="Maximum number of characters per synthesis request.",
    )
    parser.add_argument(
        "--stressed-output",
        help="Optional path to save the stress-marked text.",
    )
    parser.add_argument(
        "--no-progress",
        action="store_true",
        help="Disable the progress bar output.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_argument_parser()
    args = parser.parse_args(argv)

    try:
        synthesise_file(
            args.input,
            args.output,
            voice=args.voice,
            stress=args.stress,
            chunk_size=args.chunk_size,
            device=args.device,
            show_progress=not args.no_progress,
            stressed_output=args.stressed_output,
        )
    except Exception as exc:  # pragma: no cover - CLI friendly message
        parser.error(str(exc))
        return 2

    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
