"""One Line, 2027: The Bold Bitcoin and AI Call — make.fun entry.

Writes entry.txt (UTF-8) to MAKEFUN_OUTPUT_DIR (default /output).
Never reads /input. Deterministic: same bytes on every run.

Grounding (6 Dec 2026 ~01:55 WIB, CoinGecko): BTC $43,355, 24h range
$41,034-$49,594, 24h -12.5%, 7d -25.4%; ATH $126,080, 65% below.
"""

# Measured from entry.txt: 160 chars, 163 bytes incl. trailing newline,
# 28 words, 1 line, 1 sentence. Gate 1-180 chars; target band 140-175 B.

import os

ENTRY = "In 2027 Bitcoin reclaims $100,000 and AI agents clear 40% of on-chain volume; the headline will read 'software bought the dip' — and it will not ask permission."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
