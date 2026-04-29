import re
from typing import List

CUSTOM_STOPWORDS = {
    "a", "an", "the", "is", "am", "are", "was", "were", "be", "been",
    "to", "of", "and", "or", "in", "on", "for", "with", "this", "that",
    "it", "as", "at", "by", "from", "i", "you", "we", "they", "he", "she",
    "my", "your", "our", "their", "me", "him", "her", "them"
}


def clean_text(text: str) -> str:
    if not isinstance(text, str):
        text = str(text)

    text = text.lower()
    text = re.sub(r"http\S+|www\S+", " ", text)
    text = re.sub(r"@\w+", " ", text)
    text = re.sub(r"#", " ", text)
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def remove_stopwords(text: str) -> str:
    words = text.split()
    filtered_words = [word for word in words if word not in CUSTOM_STOPWORDS and len(word) > 1]
    return " ".join(filtered_words)


def preprocess_text(text: str) -> str:
    cleaned = clean_text(text)
    return remove_stopwords(cleaned)


def preprocess_many(texts: List[str]) -> List[str]:
    return [preprocess_text(text) for text in texts]
