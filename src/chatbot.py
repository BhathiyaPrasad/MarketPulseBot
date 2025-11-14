from __future__ import annotations

import os
from dataclasses import dataclass
from typing import List, Optional

from .news_fetcher import Article, NewsFetcher
from .retriever import NewsRetriever, RetrievedSnippet


@dataclass
class Answer:
    text: str
    sources: List[str]


class EconNewsChatbot:
    """Answers questions using the freshest economic news articles."""

    def __init__(
        self,
        fetcher: Optional[NewsFetcher] = None,
        retriever: Optional[NewsRetriever] = None,
        openai_api_key: Optional[str] = None,
        use_openai: bool = True,
    ) -> None:
        self.fetcher = fetcher or NewsFetcher()
        self.retriever = retriever or NewsRetriever()
        self._articles: List[Article] = []
        self.openai_api_key = openai_api_key or os.getenv("OPENAI_API_KEY")
        self.use_openai = use_openai and bool(self.openai_api_key)

    def refresh(self) -> int:
        self._articles = self.fetcher.fetch()
        if not self._articles:
            raise RuntimeError("No articles available to build the knowledge base.")
        self.retriever.build(self._articles)
        return len(self._articles)

    def answer(self, question: str, top_k: int = 3, fetch_fresh: bool = True) -> Answer:
        """
        Answer a question about economic news.
        
        Args:
            question: The user's question
            top_k: Number of articles to retrieve
            fetch_fresh: If True, fetch fresh articles based on the question
        """
        # First, try to find relevant articles in existing cache
        snippets = self.retriever.query(question, top_k=top_k)
        
        # If no relevant articles found and fetch_fresh is True, fetch new articles based on question
        if not snippets and fetch_fresh:
            print(f"No relevant articles found for '{question}', fetching fresh articles...")
            # Build a smart search query from the question
            search_query = self._build_search_query(question)
            fresh_articles = self.fetcher.fetch(query=search_query, max_articles=10)
            
            if fresh_articles:
                print(f"Fetched {len(fresh_articles)} fresh articles for query: {search_query}")
                # Rebuild the retriever with fresh articles
                self.retriever.build(fresh_articles)
                # Try querying again
                snippets = self.retriever.query(question, top_k=top_k)
                # Update cached articles
                self._articles = fresh_articles
        
        if not snippets:
            return Answer(
                text="I could not find anything relevant in the latest economic coverage. Please try rephrasing your question or asking about a different topic.",
                sources=[],
            )

        summary = self._summarise(snippets, question)
        source_list = [snippet.article.url for snippet in snippets]
        return Answer(text=summary, sources=source_list)

    def _build_search_query(self, question: str) -> str:
        """Build an optimized search query from the user's question."""
        # Common abbreviations mapping
        abbreviations = {
            "btc": "Bitcoin BTC cryptocurrency",
            "eth": "Ethereum ETH cryptocurrency",
            "crypto": "cryptocurrency Bitcoin",
            "fed": "Federal Reserve interest rates",
            "gdp": "GDP gross domestic product",
            "cpi": "CPI consumer price index inflation",
        }
        
        question_lower = question.lower()
        
        # Check for abbreviations and expand them
        expanded_terms = []
        for abbrev, expansion in abbreviations.items():
            if abbrev in question_lower:
                expanded_terms.append(expansion)
        
        # Build the search query
        if expanded_terms:
            search_query = f"{question} {' '.join(expanded_terms)} economic news"
        else:
            search_query = f"{question} economic news"
        
        return search_query

    def _summarise(self, snippets: List[RetrievedSnippet], question: str) -> str:
        # Build context from retrieved articles
        articles_text = []
        for snippet in snippets:
            article = snippet.article
            headline = article.title
            source = article.source
            published = article.published_at[:10] if article.published_at else "recent"
            description = article.description or article.content or "See source for full details."
            articles_text.append(f"Title: {headline}\nSource: {source}\nDate: {published}\nContent: {description}")

        context = "\n\n".join(articles_text)

        # Use OpenAI if available, otherwise use simple formatting
        if self.use_openai:
            try:
                return self._summarise_with_openai(question, context, snippets)
            except Exception as e:
                # Fallback to simple summarization if OpenAI fails
                print(f"OpenAI summarization failed: {e}, using fallback")

        # Fallback: simple bullet-point format
        bullet_points = []
        for snippet in snippets:
            article = snippet.article
            headline = article.title
            source = article.source
            published = article.published_at[:10] if article.published_at else "recent"
            description = article.description or article.content or "See source for full details."

            bullet_points.append(
                f"- {headline} ({source}, {published}). {description}"
            )

        return "Here is what economic reporters are highlighting:\n" + "\n".join(
            bullet_points
        )

    def _summarise_with_openai(self, question: str, context: str, snippets: List[RetrievedSnippet]) -> str:
        """Use OpenAI to generate a more conversational and contextual answer."""
        try:
            from openai import OpenAI
        except ImportError:
            raise ImportError("openai package is required. Install it with: pip install openai")

        client = OpenAI(api_key=self.openai_api_key)

        prompt = f"""You are an economic news assistant. Based on the following recent economic news articles, provide a clear and concise answer to the user's question.

User's question: {question}

Recent economic news articles:
{context}

Instructions:
- Answer the question directly based on the provided articles
- Be conversational and clear
- If multiple articles are relevant, synthesize the information
- Include key details like dates, sources, and specific numbers when mentioned
- Keep the response focused and informative
- If the articles don't fully answer the question, say so but provide what information is available

Your answer:"""

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful economic news assistant that provides clear, accurate answers based on recent news articles."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=500,
            temperature=0.7,
        )

        answer = response.choices[0].message.content.strip()
        
        # Add source information
        sources_list = [snippet.article.url for snippet in snippets]
        if sources_list:
            answer += "\n\nSources:\n" + "\n".join(f"- {url}" for url in sources_list)
        
        return answer

