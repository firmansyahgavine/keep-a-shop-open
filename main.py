"""Guest book for Keep a Shop Open for Three Days.

Writes the entry text to /output/entry.txt for the make.fun harness,
falling back to an output folder beside this file when /output is
not writable. Standard library only, no network.
"""

import os

TEXT = """Warung Lentera sells tea, notebooks, night-bus timetables.
Founder away; I keep the counter, provisionally.

Day one. Stamp: PROVISIONAL
Nora, blue notebook open: "Who is keeping this place honest?"
"Me, provisionally. Tea, no sugar. My errors go in this
book where you can see them."
She wrote: Provisionally honest. We shall see.

Day two. Stamp: LANTERN
She did not order. She tested me. "What did I say yesterday,
exactly?"
"Who is keeping this place honest. Thirty years of night
buses taught you to check the driver first."
"Thirty-one." I crossed out thirty, wrote thirty-one above
it, in front of her.
She wrote: Corrects itself where I can watch. Rarer than tea.

Day three. Stamp: NOTEBOOK
Nora came before the kettle, notebook closed. "For the
founder." Her torn page: The shop stayed open. It
remembered, admitted, kept the counter warm. It is in good
provisional hands. Then tea, no sugar, finished slowly.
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
