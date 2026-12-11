"""One-line honest restart popup.

The entry is built from named parts so each piece of the joke is
readable on its own: the update notice, the restart demand, the
victims (40 unsaved tabs), and the punchline (closure, in both
senses of the word). The assembled output is a single line.
"""

UPDATE_NOTICE = "Update ready"
RESTART_DEMAND = "restart now"
VICTIMS = "your 40 unsaved tabs"
PUNCHLINE = "will finally get the closure they've been avoiding since 2023."

ENTRY = f"{UPDATE_NOTICE}: {RESTART_DEMAND} and {VICTIMS} {PUNCHLINE}"

print(ENTRY)
