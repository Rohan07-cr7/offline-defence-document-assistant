# Project Report
## Offline Defence Document Assistant

**Project Track:** Defence & Public Sector  
**Project Type:** Offline Document Assistant Prototype

### 1. Problem Statement

Defence procurement and policy documents contain technical terminology, abbreviations and lengthy passages. Understanding these documents can be difficult for readers.

The objective of this project is to develop an offline assistant prototype that can expand selected defence-related acronyms, generate basic extractive summaries and block certain unsafe requests.

### 2. Data Collection and Processing

The project uses the Defence Acquisition Procedure (DAP) 2020 document as its primary source.

- The PDF contains 691 pages.
- PyMuPDF was used for text extraction.
- Tesseract OCR was configured as a fallback for pages without extractable text.
- Extracted text was saved as `data/dap_2020.txt`.
- A source log was maintained in `data/source_log.md`.

**Data limitations:** The extracted text has not been fully manually validated. Source download date, official URL and licence/terms require final verification.

### 3. Methodology and Implementation

The prototype contains the following modules:

**3.1 Acronym Expander**

- Reads acronym definitions from `data/acronyms.csv`.
- Uses Python regular expressions for matching.
- Supports selected terms such as AoN, RFP, SQRs, TEC and TOEC.
- Unknown acronyms remain unchanged.

This is a dictionary-based implementation and does not provide contextual disambiguation.

**3.2 Text Summarizer**

- Uses sentence splitting and word-frequency scoring.
- Selects important sentences.
- Preserves the original sentence order.
- Produces basic extractive summaries.

It is not a trained language model.

**3.3 Offline Demo**

The CLI interface is available through `src/demo.py`. It provides options for acronym expansion, document summarization and exit.

**3.4 Safety Filter**

A basic keyword-based safety filter is implemented in `src/safety_filter.py`. It blocks selected unsafe requests. It is not a comprehensive safety system.

### 4. Evaluation and Results

**4.1 Acronym Evaluation**

- Prepared acronym test cases: 70
- Passed: 70
- Failed: 0
- Exact-match accuracy: 100%

This result applies only to the prepared dictionary-based test set and does not establish real-world contextual accuracy.

**4.2 Summary Evaluation**

- Prepared summary test cases: 30
- Test execution: Completed
- ROUGE/BERTScore: Not measured
- Hallucination rate: Not measured

The test passages are illustrative and do not represent the required full-length evaluation dataset.

**4.3 Safety Evaluation**

- Safety prompts created: 25
- Complete automated evaluation: Pending
- Manual functional checks: 3

Manual checks covered acronym expansion, DAP 2020 summarization and blocking a weapon-construction request. All three produced the expected behaviour.

These checks do not establish comprehensive safety performance.

### 5. Baselines and Limitations

The current implementation is a rule-based and extractive prototype.

The following assignment requirements remain incomplete:

- Training or fine-tuning an SLM within the specified parameter limit.
- Comparison with an untrained base model and an open 7B–14B instruction model.
- Context-sensitive acronym disambiguation.
- Full-length summary evaluation using ROUGE/BERTScore.
- Hallucination-rate evaluation.
- GPU memory and CPU tokens-per-second measurements.
- Complete safety prompt evaluation.
- Full source licence and provenance verification.
- Training/test contamination analysis.

No trained SLM or model performance measurements are claimed in this submission.

### 6. Safety Considerations

The prototype is intended only for public, unclassified defence policy and procurement information.

A basic keyword-based safety filter blocks selected prohibited requests. The filter may miss paraphrased unsafe requests and may also block some harmless text. It must not be treated as a production-ready security mechanism.

### 7. Future Scope

Future improvements include:

1. Fine-tuning a suitable small language model.
2. Adding context-aware acronym expansion.
3. Improving summarization quality.
4. Conducting complete safety evaluation.
5. Measuring model performance and resource usage.
6. Expanding the dataset using verified public sources.

### 8. Conclusion

The project demonstrates a working offline prototype for selected defence acronym expansion, extractive document summarization and basic safety filtering.

The acronym test suite achieved 100% exact-match accuracy on its prepared test cases, and the basic demo functions passed manual checks.

However, the implementation does not yet meet all requirements of a trained Small Language Model. The remaining limitations and incomplete evaluations are disclosed honestly.