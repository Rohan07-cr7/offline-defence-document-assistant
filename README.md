# Offline Defence Document Assistant

## 1. Project Overview
This project is a basic offline assistant prototype designed to work with public Indian defence procurement documents, particularly the Defence Acquisition Procedure (DAP) 2020.

It provides two main features:
- Acronym expansion using a predefined dictionary.
- Extractive text summarisation.

**Note:** This is a rule-based baseline prototype, not a trained Small Language Model (SLM).

## 2. Project Structure

```text
promact-defence-assistant/
│
├── data/
│   ├── dap_2020.pdf
│   ├── dap_2020.txt
│   └── acronyms.csv
│
├── src/
│   ├── main.py
│   ├── acronym_expander.py
│   ├── summarizer.py
│   └── demo.py
│
├── tests/
│   ├── test_set.csv
│   ├── test_runner.py
│   └── summary_test_runner.py
│
├── models/
│
├── reports/
│   ├── project_report.md
│   └── model_card.md
│
└── README.md
```

## 3. Technologies Used
- Python
- PyMuPDF
- Tesseract OCR
- Pytesseract
- Pillow
- Regular Expressions
- CSV

## 4. Installation

Install the required Python packages:

```bash
pip install pymupdf pytesseract pillow
```

Tesseract OCR must also be installed separately on Windows.

## 5. How to Run

Open the terminal in the project root folder.

### Extract text from PDF

```bash
python src/main.py
```

This extracts text from the DAP 2020 PDF and saves it as `data/dap_2020.txt`.

### Run the assistant

```bash
python src/demo.py
```

Choose an option from the menu:
1. Acronym Expansion
2. Text Summarisation
3. Exit

### Run acronym tests

```bash
python tests/test_runner.py
```

### Run summarisation tests

```bash
python tests/summary_test_runner.py
```

## 6. Current Evaluation
- Acronym expansion: 70 out of 70 prepared test cases passed.
- Summarisation: 30 test cases executed; quality evaluation is pending.

These results apply only to the prepared test cases and do not represent general model accuracy.

## 7. Current Limitations
- No SLM has been trained or fine-tuned.
- Acronym expansion uses a predefined dictionary.
- Context-sensitive acronym disambiguation is not implemented.
- Summarisation uses an extractive approach.
- ROUGE, BERTScore and hallucination evaluation are pending.
- Safety refusal testing is pending.
- GPU memory and CPU inference speed have not been measured.

## 8. AI Tool Disclosure
ChatGPT was used for coding guidance, debugging assistance and documentation support. The project implementation and evaluation status are described transparently.

## 9. Future Improvements
- Add context-aware acronym expansion.
- Integrate and evaluate a small open-source language model.
- Improve summarisation quality.
- Add safety refusal tests.
- Perform reproducible model and performance evaluation.