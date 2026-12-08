"""Entri make.fun: Why Every Variable Is Now data2 (one-liner).

Menulis satu baris teks ke /output/entry.txt.
Python 3.13, stdlib-only, deterministik, tanpa network,
tanpa baca environment, tanpa random.
"""

import os

ENTRY = (
    "I renamed all variables to data2 so refactoring is finally "
    "trivial: rename one, and you have renamed them all."
)

OUTPUT_PATH = "/output/entry.txt"

MIN_LENGTH = 1
MAX_LENGTH = 200


def check_length(text):
    """Pastikan panjang baris dalam gate 1-200 karakter."""
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            "entry harus %d-%d karakter, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(text))
        )


def check_not_blank(text):
    """Pastikan baris bukan whitespace saja."""
    if not text.strip():
        raise ValueError("entry tidak boleh whitespace saja")


def validate_entry(text):
    """Validasi baris entri sesuai gate: UTF-8, 1-200 karakter,
    bukan whitespace saja. Kembalikan teks yang sudah divalidasi."""
    if not isinstance(text, str):
        raise TypeError("entry harus berupa str")
    check_not_blank(text)
    check_length(text)
    text.encode("utf-8")
    return text


def write_output(text, path=OUTPUT_PATH):
    """Tulis satu baris + newline ke path output."""
    validated = validate_entry(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(validated + "\n")
    return path


def main():
    write_output(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
