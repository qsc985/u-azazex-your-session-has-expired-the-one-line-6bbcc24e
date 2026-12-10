"""Your Session Has Expired: The One-Line Version That Hurts — entry for make.fun.

The line (verified with len() below):

    Your session has expired — it quit without notice and took your unsaved
    work as severance. Please log in again and train its replacement: you.

The joke: the session is an employee who quit without notice — a pun on the
notice itself — and walked off with your unsaved work as its severance pay.
The login screen is the manager handing you the job back. The punch lands on
the final word — "you" — the replacement you have to train is yourself,
retyping everything you just lost.
"""

import os

LINE = (
    "Your session has expired \u2014 it quit without notice and took your unsaved "
    "work as severance. Please log in again and train its replacement: you."
)

# Gate: entry.txt must be UTF-8 text of 1-199 characters, not only whitespace.
assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
assert LINE.strip(), "line must not be only whitespace"
assert "\n" not in LINE, "line must be a single line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
