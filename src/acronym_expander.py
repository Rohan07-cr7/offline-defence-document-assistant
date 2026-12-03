
import csv
import re
from pathlib import Path

# Project folder ka path
BASE_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = BASE_DIR / "data" / "acronyms.csv"


# CSV file se acronyms load karna
def load_acronyms():
    acronyms = {}

    with open(CSV_PATH, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            acronym = row["acronym"].strip()
            full_form = row["full_form"].strip()

            if acronym and full_form:
                acronyms[acronym] = full_form

    return acronyms


# Text mein acronyms expand karna
def expand_acronyms(text):
    acronyms = load_acronyms()

    for acronym, full_form in sorted(
        acronyms.items(),
        key=lambda item: len(item[0]),
        reverse=True
    ):
        pattern = rf"\b{re.escape(acronym)}\b"

        text = re.sub(
            pattern,
            full_form,
            text,
            flags=re.IGNORECASE
        )

    return text


# Testing
if __name__ == "__main__":
    sample = "The AoN is approved before issuing the RFP. The TEC evaluates offers."

    result = expand_acronyms(sample)

    print("Original Text:")
    print(sample)

    print("\nExpanded Text:")
    print(result)
