"""FAQ matching engine: NLTK preprocessing + TF-IDF + cosine similarity."""
import json
import re
import string
from pathlib import Path

import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def _ensure_nltk():
    for pkg, path in [("punkt", "tokenizers/punkt"), ("punkt_tab", "tokenizers/punkt_tab"),
                      ("stopwords", "corpora/stopwords"), ("wordnet", "corpora/wordnet")]:
        try:
            nltk.data.find(path)
        except LookupError:
            nltk.download(pkg, quiet=True)


_ensure_nltk()
_LEMMA = WordNetLemmatizer()
# Keep question words/negations out of the stop list so they don't erase meaning
_STOP = set(stopwords.words("english")) - {"not", "no"}


def preprocess(text: str) -> str:
    """Lowercase -> strip punctuation -> tokenize -> remove stopwords -> lemmatize."""
    text = text.lower()
    text = re.sub(f"[{re.escape(string.punctuation)}]", " ", text)
    tokens = word_tokenize(text)
    tokens = [_LEMMA.lemmatize(t) for t in tokens if t not in _STOP and t.strip()]
    return " ".join(tokens)


class FAQBot:
    def __init__(self, faq_path: str = "faqs.json", threshold: float = 0.25):
        self.faqs = json.loads(Path(faq_path).read_text(encoding="utf-8"))
        self.threshold = threshold
        # Index question + answer text so keyword-style queries also match
        docs = [preprocess(f["question"] + " " + f["question"] + " " + f["answer"]) for f in self.faqs]
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2))
        self.matrix = self.vectorizer.fit_transform(docs)

    def ask(self, user_input: str, top_k: int = 3) -> dict:
        cleaned = preprocess(user_input)
        if not cleaned:
            return {"answer": None, "score": 0.0, "matched": None, "suggestions": []}
        scores = cosine_similarity(self.vectorizer.transform([cleaned]), self.matrix).ravel()
        order = scores.argsort()[::-1][:top_k]
        best = int(order[0])
        if scores[best] >= self.threshold:
            return {"answer": self.faqs[best]["answer"], "score": float(scores[best]),
                    "matched": self.faqs[best]["question"], "suggestions": []}
        return {"answer": None, "score": float(scores[best]), "matched": None,
                "suggestions": [self.faqs[int(i)]["question"] for i in order]}
