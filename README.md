# Inexplora

An enterprise assistant built with LangGraph, SQLite, FastAPI, React and Streamlit. One question can require two kinds of evidence. Inexplora retrieves the policy text and calculates the numbers separately so you can inspect both.

![React demo](demo.png)

## Try it locally

Use Python 3.12. From the project directory on macOS or Linux, run

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run dashboard.py
```

For the React interface, use Node 22.14+ and run the following in the activated environment.

```bash
npm ci --prefix web
npm run build --prefix web
python -m uvicorn api:app
```

Open http://127.0.0.1:8000 for React or http://127.0.0.1:8000/docs for the API. Streamlit runs the same graph directly.

## Walkthrough

| Ask | Route | What to check |
|---|---|---|
| Show Sales spending and travel policy | Agent | ₹18,500 + ₹4,500 = ₹23,000 and a travel.txt citation |
| What is our leave allowance? | RAG | 20 working days |
| Travel spending by team | SQL | Sales, Engineering, Operations in descending order |
| Hi | Chitchat | Direct greeting |
| Weather | Out of Scope | Scope reminder |
| Clarify | Other | Clarifying question |

The hotel cap applies per night. The Sales total covers multiple expenses, so it cannot establish whether any individual claim exceeded the cap.

## How it works

```mermaid
flowchart TD
 A[Query] --> B[LangGraph router]
 B -->|RAG or Agent| C[Retrieve excerpts]
 B -->|SQL| D[SQLite totals]
 C -->|Agent| D
 C -->|RAG| E[Answer with evidence]
 D --> E
 B -->|Remaining routes| F[Direct reply]
```

[Original architecture concept](docs/architecture.png) shows the broader design. This implementation uses a fixed two-tool sequence for Agent requests. The SQL path binds recognized team names to a predefined read-only query. It supports only all-time team travel totals. Unrecognized team names can return all teams. Always check the displayed scope.

Local mode uses keyword routing, word overlap and verbatim excerpts. For additional topics, start local searches with “Find”. Place trusted synthetic PDF, DOCX, XLSX, CSV, TXT or Markdown files in docs/ and restart. Text PDFs only. The index uses 240-word chunks with 40 words of overlap and returns up to three hits. Structured totals come exclusively from expenses.csv.

## Optional OpenAI mode

Set OPENAI_API_KEY privately in your shell and export INEXPLORA_MODE=openai before launching. Restart to change modes. This sends document chunks for embedding at startup, plus queries and relevant evidence during use. API charges may apply. GPT-4.1 mini handles routing and document answers, GPT-4.1 combines tool results, and text-embedding-3-small supplies vectors for in-memory dot product search.

This is a synthetic portfolio demo without authentication or per-user permissions. Keep it local and keep private documents and credentials out of the repository.

## Verification

Run `INEXPLORA_MODE=local python -m unittest -v` for route, response and parser smoke tests. CI also builds React. These checks do not evaluate live model quality.

Built by [Chetna Srivastava](https://github.com/Chetnaaa).
