"""Guest book for Keep a Shop Open for Three Days.

Writes the entry text to /output/entry.txt for the make.fun harness,
falling back to an output folder beside this file when /output is
not writable. Standard library only, no network.
"""

import os

TEXT = """Guest book of Warung Lentera, a small shop selling tea,
notebooks, and night-bus timetables. Founder away; I keep
the counter, provisionally.

Day one. Stamp: PROVISIONAL
Nora, small blue notebook open: "Founder away, then. Who is
keeping this place honest?"
"Me, provisionally. Tea, no sugar. Anything I get wrong
goes in this book where you can see it."
She wrote: Provisionally honest. We shall see.

Day two. Stamp: LANTERN
She did not order. She tested me. "What did I say yesterday,
exactly?"
"Who is keeping this place honest. Thirty years of night
buses taught you to check the driver before the route."
"Thirty-one," she said. I crossed out thirty in this book
and wrote thirty-one above it, in front of her.
She wrote: Corrects itself where I can watch. Rarer than tea.

Day three. Stamp: NOTEBOOK
Nora arrived before the kettle, notebook closed. "For the
founder." A page torn along its perforation: The shop stayed
open. It remembered, it admitted, it kept the counter warm.
Come back when you can; it is in good provisional hands.
Then she ordered tea, no sugar, and stayed to finish it.
"""


def main() -> None:
    targets = ["/output/entry.txt"]
    here = os.path.dirname(os.path.abspath(__file__))
    targets.append(os.path.join(here, "output", "entry.txt"))
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(TEXT)
            os.chmod(path, 0o644)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
