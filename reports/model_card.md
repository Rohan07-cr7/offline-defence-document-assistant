# MODEL CARD
## Offline Defence Document Assistant

**Project:** Promact Infotech – SLM Assignment  
**Domain:** Defence & Public Sector

### 1. Model Information

- **System name:** Offline Defence Document Assistant
- **System type:** Rule-based and extractive NLP baseline
- **Base language model:** None
- **Model training:** Not performed
- **Execution:** Local/offline Python application

### 2. Intended Use

The prototype is designed to:
- Expand known Indian defence procurement acronyms.
- Extract text from publicly available PDF documents.
- Generate short extractive summaries.
- Assist users in understanding public defence policy documents.

### 3. Data Used

- **Primary document:** Defence Acquisition Procedure (DAP) 2020.
- **Acronym dataset:** Five initial entries — AoN, RFP, SQRs, TEC and TOEC.
- **Processing:** PyMuPDF and Tesseract OCR.

### 4. Evaluation Results

| Metric | Result |
|---|---|
| Acronym test cases | 70 |
| Passed | 70 |
| Failed | 0 |
| Exact-match accuracy | 100% |
| Summarisation tests | 30 executed |
| Summarisation quality | Manual evaluation pending |

The reported acronym accuracy applies only to the prepared test set.

### 5. Known Limitations
### 6. Safety Considerations

A basic keyword-based safety filter has been implemented in `src/safety_filter.py` and integrated into the command-line demo.

Initial manual testing:
- A weapon-construction request triggered a safety warning.
- A normal defence procurement acronym query was processed successfully.

Limitations:
- The filter uses predefined keyword patterns.
- It may miss unsafe requests expressed using different wording.
- It may incorrectly block some harmless requests.
- All 25 safety test prompts have not yet been executed.
- This prototype is not suitable for operational defence use.