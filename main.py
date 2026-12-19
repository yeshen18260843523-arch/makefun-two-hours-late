# A text you would actually send your boss, if honesty were policy.
# Angle: blame the relationship, not the traffic. The alarm went
# silent, the sleeper stayed loyal, and somehow only one of them
# has to show up two hours late and explain it.

from pathlib import Path

text_to_boss = (
    "Sorry, my alarm clock and I are in a toxic relationship; "
    "it went silent, I stayed, and somehow I'm the one two hours late."
)

word_count = len(text_to_boss.split())
if word_count >= 25:
    raise SystemExit(f"text is {word_count} words; the boss allows under 25")
if any(ord(ch) < 32 for ch in text_to_boss):
    raise SystemExit("no control characters in a text to your boss")

print(text_to_boss)

try:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text_to_boss + "\n", encoding="utf-8")
except OSError:
    # Local preview machines may not allow /output; the print above
    # is still the entry, so do not crash over the file copy.
    pass
