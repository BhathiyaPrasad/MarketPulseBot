import os
from dataclasses import dataclass
from datetime import datetime
from typing import List, Dict, Any, Optional

DEFAULT_QUERY = "latest economic news inflation central bank GDP markets"


@dataclass
class Article:
    title: str
    description: Optional[str]
    content: Optional[str]
    url: str
    source: str
    published_at: str

    @property
    def combined_text(self) -> str:
        description = self.description or ""
        content = self.content or ""
        return f"{self.title}. {description} {content}".strip()


class NewsFetcher:
    """Fetches recent economic news articles using Tavily search API (searches Google)."""

    def __init__(
        self,
        api_key: Optional[str] = None,
    ) -> None:
        self.api_key = api_key or os.getenv("TAVILY_API_KEY")
        self._tavily_client = None

    def fetch(
        self,
        query: str = DEFAULT_QUERY,
        max_articles: int = 10,
        fallback_articles: Optional[List[Dict[str, Any]]] = None,
    ) -> List[Article]:
        """Fetch economic news using Tavily search API."""
        print(f"NewsFetcher.fetch() called with api_key={'SET' if self.api_key else 'NOT SET'}")
        
        if self.api_key:
            print(f"Attempting to fetch from Tavily with key: {self.api_key[:10]}...")
            articles = self._fetch_from_tavily(
                query=query,
                max_results=max_articles,
            )
            if articles:
                print(f"Successfully fetched {len(articles)} articles from Tavily")
                return articles
            else:
                print("Tavily fetch returned no articles, falling back to sample articles")
        else:
            print("TAVILY_API_KEY not set, using fallback articles")

        if fallback_articles:
            return [Article(**article) for article in fallback_articles]

        print("Using hardcoded fallback articles")
        return _FALLBACK_ARTICLES

    def _get_tavily_client(self):
        """Lazy initialization of Tavily client."""
        if self._tavily_client is None:
            try:
                from tavily import TavilyClient
                if not self.api_key:
                    return None
                self._tavily_client = TavilyClient(api_key=self.api_key)
            except ImportError:
                print("Warning: tavily-python package not installed. Install with: pip install tavily-python")
                return None
        return self._tavily_client

    def _fetch_from_tavily(
        self,
        query: str,
        max_results: int = 10,
    ) -> List[Article]:
        """Fetch articles from Tavily search API."""
        client = self._get_tavily_client()
        if not client:
            print("Tavily client not available. Check if TAVILY_API_KEY is set and tavily-python is installed.")
            return []

        if not self.api_key:
            print("TAVILY_API_KEY not found in environment variables.")
            return []

        try:
            print(f"Searching Tavily for: {query}")
            # Search for economic news with Tavily
            # Tavily searches Google and returns relevant results optimized for AI
            response = client.search(
                query=query,
                search_depth="advanced",  # Use advanced search for better results
                max_results=max_results,
                include_answer=False,  # We'll process content ourselves
            )

            # Tavily returns a dict with 'results' key
            # Handle both dict response and direct list response
            if isinstance(response, dict):
                results = response.get("results", [])
            elif isinstance(response, list):
                results = response
            else:
                print(f"Unexpected Tavily response type: {type(response)}")
                print(f"Response: {response}")
                return []

            if not results:
                print("No results returned from Tavily")
                return []

            print(f"Found {len(results)} results from Tavily")
            articles = []

            for item in results:
                # Extract information from Tavily result
                # Tavily returns: title, url, content, score, published_date (optional)
                title = item.get("title", "Untitled")
                url = item.get("url", "")
                content = item.get("content", "")
                
                if not title or not url:
                    continue  # Skip invalid results
                
                # Extract source from URL or use domain name
                source = self._extract_source_from_url(url)
                
                # Use published_date if available, otherwise current timestamp
                published_date = item.get("published_date")
                if published_date:
                    published_at = published_date
                else:
                    published_at = datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")

                # Use content as description if available
                description = content[:200] + "..." if len(content) > 200 else content if content else title

                articles.append(
                    Article(
                        title=title,
                        description=description,
                        content=content,
                        url=url,
                        source=source,
                        published_at=published_at,
                    )
                )

            print(f"Successfully processed {len(articles)} articles from Tavily")
            return articles

        except Exception as e:
            import traceback
            print(f"Error fetching from Tavily: {e}")
            print(f"Traceback: {traceback.format_exc()}")
            return []

    @staticmethod
    def _extract_source_from_url(url: str) -> str:
        """Extract source name from URL."""
        try:
            from urllib.parse import urlparse
            parsed = urlparse(url)
            domain = parsed.netloc
            # Remove www. prefix
            if domain.startswith("www."):
                domain = domain[4:]
            # Get main domain name
            parts = domain.split(".")
            if len(parts) >= 2:
                return parts[-2].capitalize()  # e.g., "reuters" from "reuters.com"
            return domain
        except Exception:
            return "Unknown Source"


_FALLBACK_ARTICLES: List[Article] = [
    Article(
        title="Global markets steady as central banks signal cautious optimism",
        description="Investors weigh inflation data alongside dovish tone from major central banks.",
        content="Markets across Europe and Asia posted modest gains after new inflation readings suggested price pressures are cooling without tipping economies into recession.",
        url="https://example.com/global-markets-steady",
        source="Example Newswire",
        published_at="2025-11-14T08:00:00Z",
    ),
    Article(
        title="OECD raises 2025 growth outlook amid resilient consumer spending",
        description="The organisation now expects global GDP to expand 3.1% next year.",
        content="Despite lingering geopolitical risks, robust labour markets and stabilising supply chains are supporting demand.",
        url="https://example.com/oecd-growth-outlook",
        source="Example Journal",
        published_at="2025-11-13T10:30:00Z",
    ),
    Article(
        title="Oil prices decline as demand concerns offset supply cuts",
        description="Brent crude slips below $80 per barrel on weaker manufacturing surveys.",
        content="Analysts say easing energy costs could further relieve headline inflation going into 2026.",
        url="https://example.com/oil-prices-decline",
        source="Energy Desk",
        published_at="2025-11-12T14:15:00Z",
    ),
]

