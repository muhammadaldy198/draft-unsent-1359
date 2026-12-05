import os

# One poem, written exactly as judged.

POEM = """Draft, Unsent

At 1:47 I wrote it whole:

Dad's toolbox is still under my stairs,
your name on the level in blue tape.
Come get it before I start using it
the way he taught us — wrong end first,
swearing at the nail for bending.

Then mercy began editing.
It took the toolbox, the stairs, the tape.
It took Dad, because Dad was the reason
neither of us could say the rest.

What was left was: Come home.
What was left was: Come.
What was left was: hey

My thumb hovered over send
until the screen went black
and showed me my own face,
older, in the kitchen light.

The draft still says hey,
saved in a phone that keeps everything
except the one thing it was for.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(POEM)
