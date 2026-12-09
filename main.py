"""ETH Tomorrow: Sharpest Price Call Wins.

A tiny deterministic program that writes a single sharpest call on ETH
for the next trading day (10 Dec 2026) to <MAKEFUN_OUTPUT_DIR>/entry.txt.

The call is a fixed constant, anchored on the live ETH price checked on
9 Dec 2026 (~$1,433, down ~14% over the previous 7 days after bouncing
~15% off the weekend low near $1,247). It commits to one direction
(up), names one catalyst (the Federal Reserve's dovish rate decision,
announced 9 Dec 2026), and gives one exact invalidation level
(a close below $1,407, the day's low).

Standard library only. No network access. Deterministic output.
"""

import os

# The sharpest call: one direction, one catalyst, one exact invalidation.
CALL = (
    "ETH breaks above $1,500 tomorrow as the Fed's dovish rate cut "
    "triggers a risk-on rotation into crypto. "
    "The call is wrong if ETH closes below $1,407."
)

MAX_CHARS = 240


def validate(call: str) -> None:
    """Check the call meets the competition's concreteness rules."""
    if not call:
        raise ValueError("call is empty")
    if len(call) > MAX_CHARS:
        raise ValueError(
            f"call is {len(call)} characters, over the {MAX_CHARS} limit"
        )
    sentences = [s.strip() for s in call.split(".") if s.strip()]
    if not 1 <= len(sentences) <= 2:
        raise ValueError(
            f"call must be one or two sentences, found {len(sentences)}"
        )
    if "$1,407" not in call:
        raise ValueError("call must name the exact invalidation price")
    direction_words = ("breaks above", "breaks below", "rallies", "falls")
    if not any(word in call for word in direction_words):
        raise ValueError("call must commit to a direction")
    catalyst_words = ("Fed", "rate cut", "dovish")
    if not any(word in call for word in catalyst_words):
        raise ValueError("call must name one catalyst")


def main() -> None:
    validate(CALL)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(CALL)


if __name__ == "__main__":
    main()
