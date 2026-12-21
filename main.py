"""Text From Dad.

Judge criteria, most important first (from kit competition.yaml):
1. Funny one-line text reply a dad sends his kid, unmistakable dad
   humor, bluntness or unsolicited advice.
2. Lands the laugh: sharp, immediate, kid would actually laugh.
3. Punchiness: hits fast and clean in a single text.
4. Authenticity: sounds like a real dad typed it on a real phone.
5. Originality: fresh angle, not a familiar dad joke reworded.
Gate: /output/entry.txt, UTF-8, 1-160 characters.
"""

import os

TITLE = "Proud of you, now check your tires"
GATE = 160

CANDIDATES = [
    # Winner: pride lands first, then the unsolicited car advice
    # every dad cannot resist (1); the swerve from emotion to tire
    # pressure is the laugh (2); one clean text (3); the photo sent
    # to mother is a specific, real-phone detail (4); fresh angle,
    # no stock dad joke (5). Under 60% of gate.
    "Proud of you. Now check your tire pressure, it looked low in the photo you sent your mother.",
    # Runner-up: blunt and dad-true, but the check-engine line is a
    # premise half the field will write.
    "Call your mother. Also the check engine light means check the engine, not turn the radio up.",
    # Third: fridge-rice authenticity is strong, the laugh is softer
    # and slower than the winner's swerve.
    "Ok. Did you eat? There's rice in the fridge from Sunday. Still good. Smell it first.",
]

LINE = CANDIDATES[0]


def check(line):
    # Revised after first run: also guard the winner against stock
    # dad-text premises the field will flood (thermostat, dad joke
    # label, "hi hungry I'm dad").
    stock = ("thermostat", "i'm dad", "im dad", "dad joke")
    assert not any(word in line.lower() for word in stock)
    assert len(set(CANDIDATES)) == 3
    assert all(1 <= len(c) <= GATE for c in CANDIDATES)
    assert "\n" not in line and line.strip() == line
    assert "  " not in line, "clean single spacing"
    assert line.endswith(".")
    assert len(line) <= int(GATE * 0.6), "humor: under 60% of gate"
    assert 25 <= len(TITLE) <= 45
    # Authenticity guard: a real dad text carries one concrete
    # family detail, not a floating punchline.
    assert "mother" in line and "tire" in line


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{TITLE} | {len(LINE)}/{GATE}: {LINE}")


if __name__ == "__main__":
    main()
