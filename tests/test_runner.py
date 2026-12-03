
import csv
import sys
from pathlib import Path

# Connect src folder
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR / "src"))

from acronym_expander import expand_acronyms

TEST_FILE = BASE_DIR / "tests" / "test_set.csv"


def normalize(text):
    return " ".join(text.lower().split())


def run_tests():

    passed = 0
    failed = 0

    with open(TEST_FILE, "r", encoding="utf-8-sig", newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:

            if row["category"] != "Acronym":
                continue

            test_id = row["test_id"]
            input_text = row["input_text"]
            expected = row["expected_output"]

            actual = expand_acronyms(input_text)

            if normalize(actual) == normalize(expected):
                passed += 1
                print(f"Test {test_id}: PASSED")

            else:
                failed += 1
                print(f"Test {test_id}: FAILED")
                print("Expected:", expected)
                print("Actual:  ", actual)
                print()

    total = passed + failed

    print("\n========== TEST RESULTS ==========")
    print("Total Tests:", total)
    print("Passed:", passed)
    print("Failed:", failed)

    if total > 0:
        accuracy = (passed / total) * 100
        print(f"Accuracy: {accuracy:.2f}%")

    print("==================================")


if __name__ == "__main__":
    run_tests()
