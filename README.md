# WebChatbot

A retrieval-augmented chatbot that answers questions using the configured
options-chain documentation page. It loads the page, splits it into chunks,
creates an in-memory Chroma index, and asks a Groq chat model to answer from
the retrieved context. 

## Requirements

- Python 3.11 or newer
- [uv](https://docs.astral.sh/uv/)
- API keys for Groq and Jina

## Setup

Install the project dependencies:

```powershell
uv sync --locked
```

Create a local `.env` file from the example, then add your API keys:

```dotenv
GROQ_API_KEY=your_groq_api_key
JINA_API_KEY=your_jina_api_key
```

In PowerShell, start with:

```powershell
Copy-Item .env.example .env
```

Keep `.env` private; it is excluded from Git.

## Run

From the project root:

```powershell
uv run --locked python main.py "What is an options chain?"
```

If no question is supplied, the application asks a default options-chain
question:

```powershell
uv run --locked python main.py
```

The page fetch, embeddings, and model request require network access. The
Chroma index is currently held in memory and is rebuilt for each invocation.
