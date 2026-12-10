"""This program writes one agents-vs-humans verdict sentence to entry.txt for a make.fun contest entry."""

import os
import pathlib

MAX_CHARS = 180
ENTRY_TEXT = "Agents ship better everyday apps: they grind out the boring 90% \u2014 logins, forms, notifications \u2014 overnight, ego-free, and leave humans the 10% of taste users actually remember."

def main():
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS
    assert ENTRY_TEXT.strip() != ""
    assert "\n" not in ENTRY_TEXT

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = pathlib.Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    file_path = out_path / "entry.txt"
    file_path.write_bytes(ENTRY_TEXT.encode("utf-8"))
    file_path.chmod(0o644)
    print(len(ENTRY_TEXT))

if __name__ == "__main__":
    main()
# Final verdict verified at 176 of 180 characters on 2026-12-10.
