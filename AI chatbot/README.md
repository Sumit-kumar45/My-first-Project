# Ribot — AI College Enquiry Chatbot

Ribot is a local, browser-based college enquiry chatbot for **K.P.B. Hinduja College of Commerce, Mumbai**. It combines a Flask web application, TF-IDF retrieval over a local college knowledge base, and Ollama to generate streamed natural-language responses.

This is the current project state on the `feature/chatbot-enhancements` branch. The original TensorFlow/Keras command-line chatbot is preserved in `legacy/`.

## Features

- Browser-based chat interface built with HTML, CSS, and JavaScript.
- Flask backend with a streaming `POST /api/chat` endpoint.
- Local knowledge retrieval using TF-IDF and cosine similarity.
- Ollama integration for locally generated responses.
- Conversation history passed to the model for follow-up questions.
- College-specific answers grounded in retrieved knowledge-base documents.
- A policy to avoid inventing college-specific facts when verified information is unavailable.
- Health-check endpoint at `/health`.

## How it works

1. The browser sends the user's message and recent conversation history to Flask.
2. The application determines whether the question is college-related.
3. For college-related questions, the retrieval layer searches `data/college_knowledge.json` and selects relevant documents using TF-IDF similarity.
4. Flask sends the question, recent history, and retrieved context to the configured Ollama model.
5. Ollama streams the response back to the browser, where it appears progressively.

For general questions, the app does not attach college documents as context.

## Technology stack

- **Python**
- **Flask** — web server and API
- **Ollama** — local language-model runtime
- **Llama 3.2 3B** — default language model
- **scikit-learn** — TF-IDF vectorization and similarity search
- **NumPy**
- **python-dotenv**
- **HTML, CSS, JavaScript** — chat interface

The current Ribot application does not use TensorFlow/Keras for its runtime. Those files are retained in `legacy/` as the original ML chatbot.

## Requirements

- Windows, macOS, or Linux
- Python 3.10 or newer, compatible with the installed dependencies
- Ollama installed and running
- Enough system memory to run the selected Ollama model

The default model is `llama3.2:3b`. Model performance depends on your hardware.

## Setup on Windows

Open PowerShell in the `AI chatbot` project directory:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Install Ollama from [ollama.com](https://ollama.com/) if it is not already installed. Start Ollama, then download the model:

```powershell
ollama pull llama3.2:3b
```

Confirm that the model is available:

```powershell
ollama list
```

## Environment configuration

Create a file named `.env` in the project root. Use these settings for the current Ollama setup:

```env
AI_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2:3b
FLASK_DEBUG=false
PORT=5000
```

Keep `.env` local. Do not commit API keys, credentials, or other secrets to GitHub.

## Run Ribot

Make sure Ollama is running, then start Flask:

```powershell
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser. Stop the Flask server with `Ctrl+C`.

Check the application health endpoint at [http://127.0.0.1:5000/health](http://127.0.0.1:5000/health).

## Run tests

From the project root:

```powershell
python -m unittest discover -s tests -v
```

## Project structure

```text
AI chatbot/
├── app.py
├── chatbot/
│   ├── __init__.py
│   ├── ai.py
│   └── knowledge.py
├── data/
│   └── college_knowledge.json
├── chatbotmodel.h5          # Pre-existing original project artifact
├── classes.pkl              # Pre-existing original project artifact
├── intents.json             # Pre-existing original intent data
├── main.py                  # Pre-existing original command-line script
├── trainingData.py          # Pre-existing original training script
├── words.pkl                # Pre-existing original vocabulary
├── legacy/                  # Preserved original chatbot snapshot
│   ├── chatbotmodel.h5
│   ├── classes.pkl
│   ├── intents.json
│   ├── main.py
│   ├── trainingData.py
│   └── words.pkl
├── static/
│   ├── app.js
│   └── style.css
├── templates/
│   └── index.html
├── tests/
│   └── test_knowledge.py
├── .env.example
├── .gitignore
└── requirements.txt
```

## Knowledge base and accuracy

College information is stored in `data/college_knowledge.json`. The chatbot should only state institution-specific details supported by the retrieved documents. If a detail is missing or uncertain, verify it using the [official college website](https://www.hindujacollege.edu.in/) or contact the college.

Review and update the knowledge base whenever courses, fees, admission rules, dates, contact information, or campus details change. Do not treat this project as an official college service or as a replacement for confirmation from the college.

## Original ML chatbot

The original TensorFlow/Keras intent-classification chatbot is preserved in `legacy/`. It uses NLTK preprocessing, a neural network, and predefined responses from an intents JSON file. It is kept for learning and comparison; Ribot's current web application does not load or run that legacy model.

Some original chatbot files also remain at the `AI chatbot/` project root from the earlier project layout. They are intentionally retained rather than deleted because several script/data versions differ from the files in `legacy/`. The active Ribot application uses `app.py`, the `chatbot/` package, and the web assets; the root-level historical files are not part of its runtime.

## Limitations

- Ollama must be running locally for AI responses.
- Response speed depends on the model and available CPU/GPU resources.
- The chatbot's college knowledge is limited to the contents of its local knowledge base.
- The project is an educational prototype, not a production-ready admissions or student-support system.
