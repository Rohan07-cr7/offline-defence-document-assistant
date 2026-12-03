
from pathlib import Path

from acronym_expander import expand_acronyms
from summarizer import summarize_text
from safety_filter import safety_response


BASE_DIR = Path(__file__).resolve().parent.parent
TEXT_PATH = BASE_DIR / "data" / "dap_2020.txt"


def main():

    print("\n================================")
    print(" OFFLINE DEFENCE DOCUMENT ASSISTANT")
    print("================================")

    while True:

        print("\n1. Expand Defence Acronyms")
        print("2. Summarize DAP 2020 Document")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            user_text = input("\nEnter your text: ")

            # Safety check before processing user input
            warning = safety_response(user_text)

            if warning:
                print("\nSAFETY WARNING:")
                print(warning)
                continue

            result = expand_acronyms(user_text)

            print("\nExpanded Text:")
            print(result)

        elif choice == "2":

            if not TEXT_PATH.exists():
                print("Extracted text file not found.")
                continue

            with open(TEXT_PATH, "r", encoding="utf-8") as file:
                document_text = file.read()

            # Safety check before processing document
            warning = safety_response(document_text)

            if warning:
                print("\nSAFETY WARNING:")
                print(warning)
                continue

            summary = summarize_text(
                document_text,
                sentence_count=5
            )

            print("\nDAP 2020 SUMMARY:")
            print(summary)

        elif choice == "3":

            print("\nThank you for using the assistant!")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()
