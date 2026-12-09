"""Extractive text summarizer using classic NLP (no external libraries)."""
import re
import math
from collections import Counter

STOPWORDS = set("""a about above after again all also am an and any are as at be because been
before being below between both but by can could did do does doing down during each few for from
further had has have having he her here hers him his how i if in into is it its just me more most
my no nor not now of off on once only or other our out over own same she should so some such than
that the their them then there these they this those through to too under until up very was we were
what when where which while who whom why will with would you your""".split())


def clean_text(text: str) -> str:
    """Remove extra whitespace and line breaks."""
    return re.sub(r"\s+", " ", text).strip()


def split_sentences(text: str) -> list[str]:
    """Split text into sentences using punctuation."""
    sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'])", clean_text(text))
    return [s for s in sentences if len(s.split()) > 3]


def tokenize(sentence: str) -> list[str]:
    """Lowercase, keep words only, drop stopwords."""
    words = re.findall(r"[a-zA-Z']+", sentence.lower())
    return [w for w in words if w not in STOPWORDS and len(w) > 2]


def word_frequencies(sentences: list[str]) -> dict[str, float]:
    """Normalised word frequency table (max frequency = 1.0)."""
    freq = Counter(w for s in sentences for w in tokenize(s))
    if not freq:
        return {}
    top = max(freq.values())
    return {w: c / top for w, c in freq.items()}


def score_sentences(sentences: list[str], freq: dict[str, float]) -> list[float]:
    """Score = average word weight, with a small bonus for early sentences."""
    scores = []
    for i, s in enumerate(sentences):
        words = tokenize(s)
        base = sum(freq.get(w, 0) for w in words) / (len(words) or 1)
        position_bonus = 0.1 * math.exp(-i / 5)
        scores.append(base + position_bonus)
    return scores


def summarize(text: str, num_sentences: int = 3) -> str:
    """Return the top `num_sentences` sentences in original order."""
    sentences = split_sentences(text)
    if len(sentences) <= num_sentences:
        return " ".join(sentences)
    freq = word_frequencies(sentences)
    scores = score_sentences(sentences, freq)
    top = sorted(range(len(sentences)), key=lambda i: scores[i], reverse=True)[:num_sentences]
    return " ".join(sentences[i] for i in sorted(top))
