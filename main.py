import os

LINE = (
    "Sorry I'm late: my neighbour's parrot learned my alarm, so I snoozed "
    "the wall for 20 minutes, then remembered parrots have no button."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
