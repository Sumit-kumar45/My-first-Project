# College Enquiry Chatbot — Original ML Version

This repository contains the original command-line college enquiry chatbot built with Python and traditional machine-learning techniques. It was created as a learning project to understand text preprocessing, intent classification, neural networks, and response selection.

## How it works

1. The user enters a question in the command line.
2. NLTK preprocesses the text, including tokenization and stemming/normalization used by the project.
3. A trained TensorFlow/Keras neural network predicts the question's intent.
4. The chatbot selects a matching response from `intents.json`.

The chatbot uses a predefined set of intents and responses. It does **not** generate new answers like a large language model (LLM).

## Technologies

- **Python** — application and training scripts
- **NLTK** — text preprocessing
- **TensorFlow / Keras** — neural-network intent classifier
- **NumPy** — numerical operations
- **JSON** — intent patterns and response data
- **Pickle** — saved vocabulary and class data

## Project files

| File | Purpose |
|---|---|
| `main.py` | Runs the command-line chatbot |
| `trainingData.py` | Prepares training data and trains the neural network |
| `intents.json` | Stores intent tags, example patterns, and responses |
| `chatbotmodel.h5` | Saved trained Keras model |
| `words.pkl` | Saved vocabulary |
| `classes.pkl` | Saved intent classes |

The model and pickle files are generated artifacts used by the chatbot. Keep them together with the Python scripts and `intents.json`.

## Setup

Use a Python version compatible with the TensorFlow release installed on your system.

Create and activate a virtual environment on Windows:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

Install the required packages:

```powershell
pip install numpy nltk tensorflow
```

If your project includes a `requirements.txt`, you can install its pinned dependencies with:

```powershell
pip install -r requirements.txt
```

## Run the chatbot

From the directory containing the project files:

```powershell
python main.py
```

If you have changed the training patterns or intents and need to rebuild the model and its supporting files, run:

```powershell
python trainingData.py
```

Then start the chatbot again with `python main.py`.

## Customizing the chatbot

Edit `intents.json` to add or update intent tags, example user patterns, and predefined responses. After changing the training patterns or intent structure, retrain the model using `trainingData.py`.

## Project versions

The `main` branch preserves this original ML-based command-line chatbot.

The newer web-based project, **Ribot**, is maintained separately on the `feature/chatbot-enhancements` branch in the `AI chatbot/` directory. Ribot uses Flask, TF-IDF knowledge retrieval, and Ollama for streamed language-model responses. The original TensorFlow/Keras chatbot is retained in Ribot's `legacy/` directory for reference; it is not part of Ribot's current runtime.

---

*Educational project — verify package compatibility and review the code before using it in a public or production environment.*
