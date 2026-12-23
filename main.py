"""Cat-on-shoes late excuse, delivered as one honest line."""
import os

# The shoes are occupied territory now; negotiation has failed.
EXCUSE = (
    "Sorry I'm late — my cat fell asleep on both shoes, they're warm, "
    "he's purring, and moving him would make me the villain here."
)


def deliver():
    # One line only: the cat allows no sequel and no footnote.
    assert 1 <= len(EXCUSE) <= 159 and "\n" not in EXCUSE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    deliver()
