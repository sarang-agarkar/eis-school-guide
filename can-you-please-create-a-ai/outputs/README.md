# EIS School Guide — first draft

A small web app prototype for an AI website assistant for Essence International School, Nagpur. It answers questions using retrieved school-site pages and returns clickable source links. The left panel contains realistic visitor personas and ready-made questions.

## Run it locally

Requires Python 3.9+ and no third-party packages.

```bash
cd outputs
python3 school_agent.py
```

Open [http://localhost:8000](http://localhost:8000). Choose a persona or ask a question. It starts with a small curated set of public website facts, so it works without an API key. In this keyless mode it returns grounded page excerpts and links; it will not invent a fluent answer when the facts are missing.

## Enable synthesized, multi-page answers

Set an OpenAI API key in the server environment before starting the app. The server retrieves up to five relevant pages, supplies those excerpts to the Responses API, and asks the model to synthesize only what the pages support.

```bash
export OPENAI_API_KEY="your-key"
export OPENAI_MODEL="gpt-4.1-mini" # optional
python3 school_agent.py
```

The API key stays on the server and is never sent to the browser. Without it, retrieval and excerpt answers still work.

## Refresh the site index

Clicking “Reindex” is not exposed in the UI. While the server is running, request:

```bash
curl -X POST http://localhost:8000/api/reindex
curl http://localhost:8000/api/status
```

The background crawler starts from the public sitemap and homepage, follows same-domain links, and indexes HTML pages. It saves a snapshot to `school_agent_index.json`. The first draft does not parse PDF contents, JavaScript-only pages or linked external sites. Keep the curated starter pages for documents and admissions until PDF ingestion has been added. Reindex can take a little time; `/api/status` reports the page count and last successful index time.

## Embed on the school website

For a first integration test, host this app on a server and embed its URL in a page using an iframe:

```html
<iframe
  src="https://YOUR-ASSISTANT-HOST/"
  title="Essence International School website assistant"
  width="100%"
  height="760"
  style="border:0;border-radius:16px"
  loading="lazy">
</iframe>
```

The prototype server is intended for local evaluation. Before public launch, deploy it behind HTTPS, restrict reindexing to an administrator, set allowed origins to the school domain, add request limits and logging, and review the school's privacy and retention requirements. The school site may change; confirm admissions, fee, route and event details with the school office.

## Test personas

- **Prospective parent:** “We are considering admission for our child. Where should we start, and what documents are needed?”
- **Current parent:** “My child is in Class 2. What learning approach and activities does the school describe?”
- **Transport-focused parent:** “I live near Wardha Road. Does the school bus cover my area and how is student safety handled?”
- **Student:** “I'm a Class 9 student. What events and activities can I find on the school website?”
- **Educator / visitor:** “I am a teacher exploring the school. What stages, facilities, and public disclosures are available?”

Try a question that needs information from two different pages as well. For facts the site does not publish (such as a particular bus stop, current fee or seat availability), the assistant should say that it cannot confirm the answer and direct the visitor to the contact page.

## What this draft demonstrates

- A mobile-friendly chat panel styled for the school's visitors.
- Persona prompts so non-technical testers can try realistic journeys.
- Same-site crawling, simple text retrieval and citations linking back to relevant pages.
- Optional language-model synthesis over multiple retrieved sources, with an instruction to state when the site does not contain an answer.

This is a functional prototype, not yet a production-ready “complete” knowledge base. Run a reindex, check the resulting source coverage, and review responses against current school pages before deployment.
