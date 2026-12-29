# Ribot — AI College Enquiry Chatbot

A learning-focused upgrade of the original college enquiry chatbot. The project now has a Flask web interface, a small TF-IDF retrieval layer over a local college knowledge base, and optional AI-generated responses through the OpenAI Responses API. The original TensorFlow/NLTK intent-classifier files are preserved in `legacy/`.

## What it can do

- Chat through a browser instead of only the terminal.
- Retrieve relevant college information from `data/college_knowledge.json`.
- With an OpenAI API key, generate natural conversational answers grounded in retrieved documents.
- Without an API key, return the closest stored answer in knowledge-only mode.
- Keep recent conversation turns in the browser and send a limited history with each request.
- Avoid guessing institution-specific facts when the knowledge base has no answer.

## Requirements

- Python 3.10 or newer.
- An OpenAI API key for AI-generated responses. API usage may incur charges; ChatGPT subscriptions and API billing are separate.

## Windows setup (VS Code terminal)

```powershell
# Open the extracted project directory
py -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` and set your API key:

```env
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-6.2-sol
FLASK_DEBUG=false
```

Keep `.env` private. It is excluded by `.gitignore`. Never paste your API key into GitHub, screenshots, or chat messages.

Start the app:

```powershell
python app.py
```

Open http://127.0.0.1:5000 in your browser. Stop the server with `Ctrl+C`.

If no API key is configured, the app runs in knowledge-only mode. This is useful for testing the interface, but it is not generative AI.

## Run tests

```powershell
python -m unittest discover -s tests -v
```

## Project structure

```text
Ribot-AI-College-Chatbot/
├── app.py
├── chatbot/
│   ├── ai.py
│   └── knowledge.py
├── data/
│   └── college_knowledge.json
├── legacy/                 # Original neural-network chatbot files
├── static/
│   ├── app.js
│   └── style.css
├── templates/
│   └── index.html
├── tests/
├── .env.example
├── .gitignore
└── requirements.txt
```

## Important: verify the college data

The starter knowledge base is derived from the original `intents.json` supplied with this project. It may contain outdated information or mistakes. Verify all fees, admission requirements, course names, durations, operating hours, and facilities with the institution before using the chatbot publicly. Update `data/college_knowledge.json` with approved information.

## Architecture

1. The browser sends a message and recent conversation turns to Flask.
2. The retrieval layer ranks local knowledge documents using TF-IDF similarity.
3. If `OPENAI_API_KEY` is configured, the backend sends the question, retrieved context, and recent turns to an OpenAI model using the Responses API.
4. The system instructions tell the model not to invent college-specific facts.
5. If no API key is configured, the app returns the best matching stored answer instead.

This is a small retrieval-augmented generation (RAG) starter, not a production-ready admissions system. Before public deployment, add authentication or abuse controls as appropriate, HTTPS, monitoring, privacy disclosures, and an approved/maintained knowledge source.

## Original project

The original `main.py`, `trainingData.py`, `intents.json`, model, and pickle files are preserved in `legacy/` for comparison and continued learning. The new web app does not require TensorFlow to run.
