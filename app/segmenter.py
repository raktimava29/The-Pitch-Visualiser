import nltk
from nltk.tokenize import sent_tokenize

# Ensure tokenizer is available
try:
    nltk.data.find("tokenizers/punkt")
except LookupError:
    nltk.download("punkt")
    nltk.download("punkt_tab")


def segment_text(text):
    sentences = sent_tokenize(text)
    return [s.strip() for s in sentences if s.strip()]