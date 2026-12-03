
import re
from pathlib import Path
from collections import Counter

BASE_DIR = Path(__file__).resolve().parent.parent
TEXT_PATH = BASE_DIR / "data" / "dap_2020.txt"


def summarize_text(text, sentence_count=5):

    # Split text into sentences
    sentences = re.split(r'(?<=[.!?])\s+', text)

    # Remove very short sentences
    sentences = [
        sentence.strip()
        for sentence in sentences
        if len(sentence.split()) > 5
    ]

    if not sentences:
        return "No useful text found."

    # Count word frequency
    words = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())

    stop_words = {
        "the", "and", "for", "are", "was", "with",
        "this", "that", "from", "have", "has", "will",
        "shall", "into", "their", "which", "been"
    }

    word_frequency = Counter(
        word for word in words
        if word not in stop_words
    )

    # Score each sentence
    sentence_scores = {}

    for sentence in sentences:
        sentence_words = re.findall(
            r'\b[a-zA-Z]{3,}\b',
            sentence.lower()
        )

        score = sum(
            word_frequency[word]
            for word in sentence_words
        )

        sentence_scores[sentence] = score

    # Select top sentences
    important_sentences = sorted(
        sentence_scores,
        key=sentence_scores.get,
        reverse=True
    )[:sentence_count]

    # Preserve original sentence order
    summary = [
        sentence for sentence in sentences
        if sentence in important_sentences
    ]

    return "\n".join(summary)


if __name__ == "__main__":

    with open(TEXT_PATH, "r", encoding="utf-8") as file:
        document_text = file.read()

    result = summarize_text(document_text, sentence_count=5)

    print("\nDEFENCE DOCUMENT SUMMARY\n")
    print(result)
