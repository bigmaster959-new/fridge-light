"""Your Fridge Light Saw Everything at 3 A.M.

One line, spoken by the fridge light, written to /output/entry.txt.

Candidates I drafted and weighed (each names a concrete leftover,
a mumbled 3 a.m. excuse, and who gets blamed at breakfast):
 1. Cold lasagna, "just evening the edges," blame the brother who
    went vegan in March.
 2. Sister's leftover tiramisu, "coffee helps me sleep," blame the
    lactose-intolerant brother.
 3. Dad's leftover brisket, "just trimming the fat," blame the dog,
    who has no thumbs and less motive.
 4. Cold garlic noodles, "carbs are a sleeping pill," blame the
    roommate who was on the night shift.
 5. Last slice of pepperoni pizza, "saving it from going to waste,"
    blame the cat, who cannot work a pizza box.
 6. Leftover chicken tikka masala, "the spices knock me out," blame
    Dad, who thinks black pepper is showing off.
 7. Leftover meatloaf, "just checking the seasoning," blame the
    sister who has been vegetarian for years.
 8. Cold fried chicken, "protein helps me dream," blame the dog,
    who was snoring through the whole crime.
 9. Leftover pad thai, "peanuts help me sleep," blame the roommate
    with the peanut allergy.
10. Mom's leftover dumplings, "just counting them," blame the
    brother who is away at college.

The lasagna draft won: "evening the edges" is exactly what a person
mumbles mid-bite, and a vegan brother makes the breakfast blame
collapse on its own. My first version ended flatly on the blame;
the revision gives the light the last word instead — it lit the
crime, it will flicker through the lie, and "vegan since March"
lands as the final turn. At 159 characters it fits the 160 gate
with the breakfast blame kept explicit, which a shorter flicker
draft had dropped.
"""

import os
import sys

LINE = (
    "I lit you eating the last cold lasagna at 3 a.m. whispering "
    "'just evening the edges'; I'll flicker at breakfast when you "
    "blame your brother, vegan since March."
)

LIMIT = 160
TARGET = "/output/entry.txt"


def validate(text):
    if not text.strip():
        raise ValueError("the line is blank")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} characters exceeds the {LIMIT} limit")
    if "\n" in text or "\r" in text:
        raise ValueError("the line must stay on one line")
    text.encode("utf-8")


def main():
    validate(LINE)
    folder = os.path.dirname(TARGET)
    os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as out:
        out.write(LINE)
    with open(TARGET, "r", encoding="utf-8") as back:
        saved = back.read()
    if saved != LINE:
        raise ValueError("what landed on disk is not the intended line")
    validate(saved)
    print(f"wrote {TARGET} ({len(saved)} characters): {saved}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as problem:
        print(f"invalid entry: {problem}", file=sys.stderr)
        sys.exit(1)
