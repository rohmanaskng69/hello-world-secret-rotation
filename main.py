"""Hello World, treated as a rotating secret.

Entry for the make.fun bounty "Funniest One-Line Excuse: A 400-Line Config
File to Print Hello World". The excuse: the greeting lives in the secrets
vault, a 400-line config rotates it every 90 days, and by March the world
gets greeted by whatever the rotation produced.

Writes the single line to entry.txt in the grader output directory
(MAKEFUN_OUTPUT_DIR, falling back to OUTPUT_DIR, then /output), mode 0644
so the grader can read it as another user.
"""

import os

LINE = (
    'I put "Hello World" in the secrets vault and wrote a 400-line config '
    'to rotate it every 90 days, so by March it greets you as "Xk9!q".'
)


def main() -> None:
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, LINE.encode("utf-8"))
    finally:
        os.close(fd)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
