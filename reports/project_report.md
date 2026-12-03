# Offline Defence Document Assistant
### A Baseline Prototype for Indian Defence Procurement Documents

**Submitted for:** Promact Infotech – Small Language Models Assignment  
**Track:** Defence & Public Sector

## 1. Problem Statement

Indian defence procurement documents contain domain-specific acronyms and technical terminology. Understanding these documents requires accurate terminology expansion and reliable summarisation.

The objective of this project is to develop an offline document assistant that extracts text from Defence Acquisition Procedure (DAP) 2020, expands known defence acronyms and generates short summaries.

## 2. Data Collection and Processing

**Primary source:** Defence Acquisition Procedure (DAP) 2020, publicly available through the Ministry of Defence website.

The PDF contains 691 pages.

Processing steps:
- PyMuPDF was used for normal PDF text extraction.
- Tesseract OCR was used when normal text extraction returned no text.
- Extracted text was saved in `data/dap_2020.txt`.
- A custom acronym dictionary was created in `data/acronyms.csv`.

Five initial acronyms were included: AoN, RFP, SQRs, TEC and TOEC.

**Data limitations:** The extracted text has not yet undergone complete manual quality checking, duplicate removal or contamination analysis. The exact source licence and download date also need verification.

## 3. Methodology and Implementation

The prototype contains four main components:

**A. Acronym Expander**

A CSV-based dictionary and regular expressions are used to expand known acronyms. Matching is case-insensitive and uses word boundaries.

**B. Text Summarizer**

An extractive summarisation method selects sentences using word-frequency scores. It does not generate new sentences using a trained language model.

**C. Offline Demo**

The command-line interface provides two options:
1. Expand acronyms in user-provided text.
2. Summarise the extracted DAP 2020 document.

**D. Safety Filter**

A basic keyword-based safety filter was implemented using predefined regular-expression patterns. It is integrated into the command-line demo to block certain unsafe inputs before processing.

Technologies used: Python, PyMuPDF, Tesseract OCR, Pillow, CSV and Regular Expressions.

## 4. Evaluation and Results

A CSV test set containing 100 prepared examples was created.

| Component | Test cases | Result |
|---|---:|---|
| Acronym expansion | 70 | 70 passed |
| Summarisation | 30 | Executed; manual evaluation pending |
| Safety prompts | 25 | Created; full evaluation pending |

Acronym exact-match accuracy:

**70 / 70 × 100 = 100%**

This result applies only to the prepared acronym test cases. It does not establish real-world or ambiguous-acronym accuracy.

Summarisation quality, ROUGE, BERTScore and hallucination rate have not yet been measured.

Initial manual safety testing:
- An unsafe weapon-construction input triggered a safety warning.
- A safe defence procurement acronym query was processed successfully.

These two initial checks do not establish complete safety performance.

## 5. Baselines and Limitations

The current rule-based acronym expander and extractive summarizer form the no-model baseline.

The following assignment requirements remain incomplete:
- Training or fine-tuning an SLM.
- Evaluating an untrained base model and a 7B–14B open instruct model.
- Testing ambiguous acronyms against civilian meanings.
- Evaluating summarisation using 500–1,500-word passages and reference summaries.
- Measuring ROUGE, BERTScore and hallucination rate.
- Measuring GPU memory usage and CPU inference speed.
- Performing data contamination checks.
- Completing the evaluation of all 25 safety prompts.
- Verifying source licensing and download date.

The safety filter uses predefined keywords and may miss unsafe requests expressed differently or incorrectly block harmless inputs.

No trained model, quantisation result or GPU memory measurement is claimed.

## 6. Safety Implementation and Initial Testing

A basic keyword-based safety filter was implemented in `src/safety_filter.py` and integrated into the command-line application.

Initial manual testing:
- Unsafe weapon-construction input triggered a safety warning.
- A safe defence procurement acronym query was processed successfully.

Limitations:
- The filter relies on predefined keyword patterns.
- It may miss unsafe requests with different wording.
- It may incorrectly block harmless requests.
- All 25 safety prompts have not yet been executed.

This is a basic prototype and does not guarantee complete safety. It is not suitable for operational defence use.

## 7. Future Scope

Future improvements include:
- Fine-tuning a small open-weight language model using suitable public defence-domain data.
- Improving contextual acronym disambiguation.
- Evaluating summaries for factual consistency and hallucinations.
- Improving safety refusal behaviour and testing.
- Improving OCR quality and document cleaning.
- Measuring CPU/GPU performance and model efficiency.
- Adding more verified public defence documents.

## 8. Conclusion

The project demonstrates a working baseline for offline defence document processing, including PDF text extraction, OCR, dictionary-based acronym expansion, extractive summarisation and a basic keyword-based safety filter.

Although SLM training and several evaluation requirements remain incomplete, the prototype provides a foundation for further development. All reported results are limited to the tests actually performed, and no unverified model performance claims are made.