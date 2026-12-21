"""Grandpa's funniest one-liner.

The joke I keep coming back to: a grandpa who is not confused by the
technology at all — he is quietly keeping score. The smart speaker
wishes him sweet dreams, something his wife has not bothered to say
in half a century, and he reports it to the family like a man filing
a formal complaint. The warmth is in the complaint; he is not leaving,
he is just making sure everyone knows he noticed.
"""

import os

# Tightened after a re-read: dropped "I" and "last night" because a
# grandpa texting the family group starts mid-story, swapped the
# formal "has not" for the contraction he would actually type, and
# split the punchline into its own short sentence so "All three of
# us" lands like an afterthought he added before hitting send.
LINE = (
    "Told Alexa goodnight and she said 'sleep tight, sweet dreams.' "
    "Your grandma hasn't said that in 51 years. "
    "We're in couples counseling now. All three of us."
)


def write_entry():
    """Write the one-liner where the grader expects to find it."""
    # The harness reads /output/entry.txt, so that folder gets first
    # try. When it is not writable (running this by hand on a laptop,
    # say), the output folder next to this script is the fallback;
    # writing there too when both work keeps the README's
    # `cat output/entry.txt` honest on any machine.
    candidates = ["/output", os.path.join(os.path.dirname(__file__), "output")]
    written = None
    for folder in candidates:
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            written = written or path
        except OSError:
            continue
    if written is None:
        raise RuntimeError("could not write entry.txt anywhere")
    return written


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {len(LINE)} characters to {written}")
