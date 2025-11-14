from dataclasses import dataclass
from typing import List, Sequence

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .news_fetcher import Article


@dataclass
class RetrievedSnippet:
    article: Article
    score: float


class NewsRetriever:
    """Lightweight semantic search over fetched articles using TF-IDF."""

    def __init__(self) -> None:
        self._vectorizer: TfidfVectorizer | None = None
        self._matrix = None
        self._articles: List[Article] = []

    def build(self, articles: Sequence[Article]) -> None:
        texts = [article.combined_text for article in articles]
        self._vectorizer = TfidfVectorizer(stop_words="english", min_df=1)
        self._matrix = self._vectorizer.fit_transform(texts)
        self._articles = list(articles)

    def query(self, question: str, top_k: int = 3) -> List[RetrievedSnippet]:
        if not self._vectorizer or self._matrix is None:
            raise ValueError("Retriever has not been built yet.")

        question_vec = self._vectorizer.transform([question])
        scores = cosine_similarity(question_vec, self._matrix).flatten()

        if not np.any(scores):
            return []

        best_indices = np.argsort(scores)[::-1][:top_k]
        return [
            RetrievedSnippet(article=self._articles[idx], score=float(scores[idx]))
            for idx in best_indices
            if scores[idx] > 0
        ]

