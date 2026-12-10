import os

LETTER = (
    "Hey. I know that sick feeling — I watched my first trade halve overnight "
    "and kept refreshing like the numbers owed me an apology. Here's the one "
    "thing I wish someone had told me: never put in money you'd miss at rent "
    "time. The loss stings, but it doesn't make you stupid — it makes you "
    "someone who just paid for a lesson. You paid for it once — now it's yours "
    "to keep. I'm proud you told me."
)

os.makedirs(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), exist_ok=True)
with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LETTER + "\n")
