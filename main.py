"""Deterministic make.fun entry: writes one fixed line to /output/entry.txt.

No dependencies, network, randomness, or secrets. For local testing only,
falls back to ./output/entry.txt beside this file when /output is absent.
"""

from pathlib import Path

TEXT = 'Family update: fourth time at 2 AM staring into my glow at the cheesecake — at this point, just marry it or bring a fork.'


def main() -> None:
    output_dir = Path("/output")
    if not output_dir.is_dir():
        output_dir = Path(__file__).resolve().parent / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
