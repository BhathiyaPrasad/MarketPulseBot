# Economic News Chatbot

This project provides a chatbot that answers questions about the latest economic developments. It features a Next.js frontend with a modern chat interface and a Python backend API that searches Google for fresh economic news using Tavily API, processes them with OpenAI GPT, indexes them with TF-IDF, and returns concise answers with supporting sources.

## Prerequisites

- Python 3.11+
- Node.js 18+ and npm
- A Tavily API key (for Google search) set as the `TAVILY_API_KEY` environment variable
- An OpenAI API key (for intelligent responses) set as the `OPENAI_API_KEY` environment variable
- Without Tavily key, the chatbot falls back to a small offline sample so you can still test the flow

## Setup

### Backend Setup

```bash
python -m venv .venv
source .venv/Scripts/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Export your API keys:

```bash
# For Tavily (searches Google for latest economic news)
set TAVILY_API_KEY=your_tavily_key_here   # PowerShell: $env:TAVILY_API_KEY="..."

# For OpenAI (processes and synthesizes the news into intelligent responses)
set OPENAI_API_KEY=your_openai_api_key_here   # PowerShell: $env:OPENAI_API_KEY="..."
```

**Note:** You can also create a `.env` file in the root directory:
```
TAVILY_API_KEY=your_tavily_key_here
OPENAI_API_KEY=your_openai_api_key_here
```

📖 **For detailed step-by-step instructions on how to get and set up API keys, see [API_KEYS_SETUP.md](API_KEYS_SETUP.md)**

**How it works:** Tavily searches Google for the latest economic news, OpenAI processes and synthesizes the information into intelligent, conversational responses. Both keys are recommended for the best experience.

### Frontend Setup

```bash
cd frontend
npm install
```

## Usage

### Web Interface (Recommended)

1. Start the API server:
```bash
python api_server.py
```
The API will run on `http://localhost:8000`

2. In a new terminal, start the Next.js frontend:
```bash
cd frontend
npm run dev
```
The frontend will run on `http://localhost:3000`

3. Open your browser and navigate to `http://localhost:3000` to start chatting!

### Command Line Interface

Ask one-off questions directly:

```bash
python -m src.main -q "What are central banks signaling about rates?"
```

Or start an interactive session:

```bash
python -m src.main
```

Sample output:

```
Loaded 3 economic articles.
Ask me anything about the latest economic developments (type 'exit' to quit).
> How is inflation looking?
Here is what economic reporters are highlighting:
- Global markets steady as central banks signal cautious optimism (Example Newswire, 2025-11-14). Investors weigh inflation data alongside dovish tone from major central banks.
- OECD raises 2025 growth outlook amid resilient consumer spending (Example Journal, 2025-11-13). The organisation now expects global GDP to expand 3.1% next year.

Sources:
- https://example.com/global-markets-steady
- https://example.com/oecd-growth-outlook
```

## How It Works

1. `NewsFetcher` uses Tavily API to search Google for the latest economic news articles (with graceful fallback).
2. `NewsRetriever` builds a TF-IDF index over article text for semantic search.
3. `EconNewsChatbot` matches user questions to the most relevant articles using TF-IDF.
4. OpenAI GPT-3.5 processes the retrieved articles and synthesizes them into intelligent, conversational answers.
5. The FastAPI server exposes the chatbot as a REST API.
6. The Next.js frontend provides a modern, responsive chat interface.

## Project Structure

```
chat_bot/
├── src/              # Python chatbot core
│   ├── chatbot.py   # Main chatbot logic
│   ├── news_fetcher.py  # News API integration
│   ├── retriever.py     # TF-IDF search
│   └── main.py          # CLI entry point
├── api_server.py        # FastAPI REST server
├── frontend/            # Next.js frontend
│   └── src/
│       └── app/         # Next.js app directory
├── requirements.txt     # Python dependencies
└── README.md
```

Feel free to extend this by adding LLM-based summarisation, caching, or alternative news sources.

