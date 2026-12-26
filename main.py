#!/usr/bin/env python3
"""Santa's Backup Reindeer: The One-Line Naming Contest entry.

The creative idea: "Mayday" is the international distress call, and it is
traditionally repeated ("Mayday, Mayday"). So the backup reindeer's name is
also his alarm bell — he sleeps in his harness with one ear up, because if
Santa ever has to say his name twice, Christmas is already going wrong.
The name is a single word that can stand in the roster next to Dasher,
Dancer and Prancer, while the reason turns the backup's standby life into
one concrete, funny scene.
"""

import os

ENTRY = (
    "Mayday — the backup who sleeps in his harness with one ear up, "
    "because if Santa says his name twice, Christmas is already going wrong."
)


def main() -> None:
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass  # best-effort only; stdout is the deliverable


if __name__ == "__main__":
    main()

# Creative note: four angles were drafted (Mayday / Airbag / Overtime /
# Harmony). Mayday won because the distress call is repeated by convention,
# so the name itself encodes the emergency: one "Mayday" is just his name,
# two means the backup is flying tonight. The harness-and-one-ear-up image
# sells the standby life in a single scene, and at 134 of 160 characters the
# line keeps its punch without crowding the limit.
