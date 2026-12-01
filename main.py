"""Useless Invention Pitch Tank entry.

Writes one pitch line to the output file the harness expects.
Stdlib only. No network, no secrets.
"""

import os

PITCH = (
    "Investors, meet the SockDryer 3000: it dries your socks by wearing "
    "them itself, then bills you rent for damp socks."
)


def resolve_output_path() -> str:
    """Resolve the output path without ever relying on the cwd."""
    for var in ("ENTRY_OUTPUT", "OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            # OUTPUT_DIR / MAKEFUN_OUTPUT_DIR name a directory.
            if var == "ENTRY_OUTPUT":
                return value
            return os.path.join(value, "entry.txt")
    return "/output/entry.txt"


def main() -> None:
    if not PITCH or not PITCH.strip():
        raise ValueError("pitch text must not be empty")
    if len(PITCH) > 200:
        raise ValueError("pitch text must be at most 200 characters")
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(PITCH)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
