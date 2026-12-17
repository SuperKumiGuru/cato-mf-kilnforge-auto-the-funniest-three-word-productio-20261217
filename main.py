#!/usr/bin/env python3
# Outputs: Cache Evicted Prod (everything now cold) — a three-word cache-eviction outage alert with a punchline.
"""The Funniest Three-Word Production Outage Alert."""

import os


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Exactly three words, then parenthetical reason <= 140 total chars
    alert = "Cache Evicted Prod (everything now cold)"
    assert len(alert.encode("utf-8")) >= 1, "Too short"
    assert len(alert.encode("utf-8")) <= 140, f"Too long: {len(alert)}"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(alert)


if __name__ == "__main__":
    main()
