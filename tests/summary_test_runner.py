
import csv
import sys
from pathlib import Path

# Connect src folder
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR / "src"))

from summarizer import summarize_text

TEST_FILE = BASE_DIR / "tests" / "test_set.csv"


def run_summary_tests():

    total = 0

    with open(TEST_FILE, "r", encoding="utf-8-sig", newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:

            if row["category"] != "Summary":
                continue

            total += 1

            test_id = row["test_id"]
            input_text = row["input_text"]
            expected = row["expected_output"]

            actual = summarize_text(
                input_text,
                sentence_count=2
            )

            print("\n" + "=" * 50)
            print("Test ID:", test_id)
            print("\nOriginal Text:")
            print(input_text)

            print("\nExpected Key Points:")
            print(expected)

            print("\nGenerated Summary:")
            print(actual)

    print("\n================================")
    print("Total Summary Tests:", total)
    print("Manual evaluation required.")
    print("================================")


if __name__ == "__main__":
    run_summary_tests()
