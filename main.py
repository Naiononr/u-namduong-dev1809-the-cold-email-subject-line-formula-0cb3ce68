#!/usr/bin/env python3
"""
Batch: heartbeat 2026-12-17 07:21 WIB.The Cold-Email Subject Line Formula (make.fun).

Writes ONE text (at most 280 characters, English, no trailing newline)
to /output/entry.txt (or $OUTPUT_DIR/entry.txt, else ./output/entry.txt).
Original candidates are scored on the published judge criteria:
on-subject specificity, the required elements, a concrete detail or
twist, and quotable length. Deterministic: fixed strings and fixed
arithmetic only, no randomness, no network, no clock.
"""
import os

CANDIDATES = ['Formula: [their recent win] + [one specific number] + [small ask]?\nExample: "Your bakery\'s 2,000th loaf + 11% fewer no-shows this month?"', 'Formula: quick question about [their thing]. Example: quick question about your menu.']

MARKERS = ['formula', 'example', '[their', 'win', 'number', 'bakery', '2,000th']
CAP = 280


def score(line):
    low = line.lower()
    s = 0
    if 1 <= len(line) <= CAP and line.strip():
        s += 4
    s += 5 * sum(1 for m in MARKERS if m.lower() in low)
    if CAP > 200:
        s += min(12, len(line) // 55)
    elif 70 <= len(line) <= 170:
        s += 4
    elif len(line) <= CAP:
        s += 2
    if line.endswith((".", "!")):
        s += 1
    if ":" in line or "\n" in line:
        s += 2
    return s


def pick_best():
    return sorted(CANDIDATES, key=lambda c: (-score(c), len(c), c))[0]


def main():
    line = pick_best()
    assert 1 <= len(line) <= CAP, len(line)
    assert line.strip() and not line.endswith("\n")
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else os.path.join(
            os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        assert f.read() == data, "read-back mismatch"
    print(line)
    print(len(line), "chars,", len(line.split()), "words, score", score(line))


if __name__ == "__main__":
    main()
