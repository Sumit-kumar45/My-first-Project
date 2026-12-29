# My First Project — College Enquiry Chatbot

This repository documents two stages of a Python college enquiry chatbot:

- **Original ML chatbot:** a command-line project using NLTK preprocessing and a TensorFlow/Keras neural network to classify user questions into predefined intents.
- **Ribot:** the newer browser-based chatbot, developed in the `AI chatbot/` directory on this branch. It uses Flask, TF-IDF retrieval, and Ollama to generate streamed responses.

## Current version: Ribot

The actively developed version on `feature/chatbot-enhancements` is located here:

[`AI chatbot/`](./AI%20chatbot/)

Ribot provides:
- A browser-based chat interface.
- A Flask backend with streamed responses.
- TF-IDF retrieval from a local college knowledge base.
- Ollama integration using the Llama 3.2 3B model by default.
- Conversation history for follow-up questions.
- Grounding instructions to reduce unsupported college-specific answers.

See the [Ribot README](./AI%20chatbot/README.md) for setup, configuration, dependencies, project structure, and test instructions.

## Original ML chatbot

The original command-line chatbot uses:
- **NLTK** for text preprocessing.
- **TensorFlow/Keras** for neural-network intent classification.
- **NumPy** for numerical operations.
- **JSON** for intent patterns and predefined responses.
- **Pickle** for saved vocabulary and class data.

The newer Ribot project preserves the original model files and scripts in `AI chatbot/legacy/` for reference. The original project files at the repository's top level are also retained.

## Branches

| Branch | Purpose |
|---|---|
| `main` | Original ML chatbot and its documentation |
| `feature/chatbot-enhancements` | Newer Ribot web chatbot and its documentation |

## Important note

The current Ribot runtime does **not** use the legacy TensorFlow/Keras model. It uses Ollama for language generation and TF-IDF for knowledge retrieval. TensorFlow/Keras integration into the newer Ribot has not been implemented.

This is an educational project, not an official college service. Verify college information with the institution before relying on it.
