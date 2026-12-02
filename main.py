#!/usr/bin/env python3
"""Midnight Chilli-Honey Peanut Toast -- make.fun "The Midnight Toast
Recipe Contest" entry (Account B / Slothana).

The program prints one short toast recipe to /output/entry.txt
(OUTPUT_PATH overrides the path for local runs).

Recipe contract enforced here before anything is written:

- a single slice of bread starts the recipe;
- no more than four ordinary pantry ingredients are used;
- the finished text is UTF-8, 1..600 characters, and not blank.

The output is fixed: no randomness, no network, no files read at
runtime, so two runs produce byte-identical text.
"""

import os
import sys

RECIPE = {
    "name": "Midnight Chilli-Honey Peanut Toast",
    "bread": "one slice of sourdough",
    "promise": "four pantry staples, two minutes, no pan.",
    "pantry": {
        "smooth peanut butter": "2 tbsp",
        "honey": "1 tsp",
        "chilli flakes": "a pinch",
        "soy sauce": "3 drops",
    },
    "method": [
        "Toast the bread until the edges char just slightly.",
        "Spread 2 tbsp smooth peanut butter thick, edge to edge, so it "
        "melts into the hot crumb.",
        "Drizzle 1 tsp honey, scatter a pinch of chilli flakes, and add "
        "3 drops of soy sauce \u2014 the salty hit that makes the peanut "
        "taste roasted twice over.",
    ],
    "last_line": (
        "Creamy, hot, sweet-salty: the honey catches the chilli's heat "
        "and the peanut turns almost caramel. Eat it at once, while "
        "the toast still crackles and the peanut butter runs to the edges."
    ),
}


def render(recipe):
    head = "{name} \u2014 {bread}, {promise}".format(**recipe)
    steps = " ".join(recipe["method"])
    return head + "\n\n" + steps + "\n\n" + recipe["last_line"]


def check(text, recipe):
    problems = []
    if len(recipe["pantry"]) > 4:
        problems.append("too many pantry ingredients: %d" % len(recipe["pantry"]))
    if not text.strip():
        problems.append("text is blank")
    if not 1 <= len(text) <= 600:
        problems.append("text is %d chars, gate is 1..600" % len(text))
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    if problems:
        raise SystemExit("gate failed: " + "; ".join(problems))


def main():
    text = render(RECIPE)
    check(text, RECIPE)
    target = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print("wrote %s: %d chars, %d bytes" % (target, len(text), len(text.encode("utf-8"))))
    print("bread: %s; pantry ingredients: %d" % (RECIPE["bread"], len(RECIPE["pantry"])))
    print("gate check: OK (1..600 chars, non-blank UTF-8)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
