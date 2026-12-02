"""Write a deterministic one-line game pitch for make.fun."""

import os


def main():
    text = (
        "Dead Weight: Haul a giant's coffin uphill, tossing keepsakes to lighten it; "
        "everything you throw away returns as a monster chasing you."
    )
    assert 1 <= len(text) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as entry:
        entry.write(text)


if __name__ == "__main__":
    main()
