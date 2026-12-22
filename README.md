# EduQueryBot — College Enquiry Chatbot

A command-line college enquiry chatbot built with Python. It uses an intent-based neural network to match a user's question with a topic and return one of the configured responses.

## How it works

1. The user's message is tokenized and lemmatized with NLTK.
2. The message is converted into a bag-of-words vector.
3. A trained TensorFlow/Keras model predicts the most likely intent.
4. The chatbot selects a response from `intents.json`.

## Tech stack

- Python
- TensorFlow / Keras
- NLTK
- NumPy
- JSON and Pickle

## Project files

```text
AI chatbot/
├── main.py             # Run the chatbot
├── trainingData.py     # Train the intent classification model
├── intents.json        # Intent patterns and chatbot responses
├── chatbotmodel.h5     # Trained Keras model
├── words.pkl           # Saved vocabulary
└── classes.pkl         # Saved intent labels
```

## Setup

Use a Python version supported by the TensorFlow release you install.

1. Clone this repository:

   ```bash
   git clone https://github.com/Sumit-kumar45/My-first-Project.git
   cd My-first-Project
   ```

2. Open the chatbot project directory:

   ```bash
   cd "AI chatbot"
   ```

3. Install the dependencies:

   ```bash
   python -m pip install numpy nltk tensorflow
   ```

4. Download the NLTK language data required by the tokenizer and lemmatizer:

   ```bash
   python -c "import nltk; nltk.download('punkt'); nltk.download('punkt_tab'); nltk.download('wordnet'); nltk.download('omw-1.4')"
   ```

## Run the chatbot

From inside the `AI chatbot` directory:

```bash
python main.py
```

Type a college-related question at the prompt. Use a goodbye message to end the session.

## Update the chatbot's knowledge

Edit `intents.json` to add or change intent tags, example patterns, and responses. The included model and vocabulary files were trained from the current intent data. If you change the patterns or add intents, retrain the model before running the chatbot:

```bash
python trainingData.py
```

## Important note

The included intent responses contain sample information for Informatics College Pokhara. Review and replace those details in `intents.json` before adapting this chatbot for another college or institution.

## Limitations

This is a learning project using intent classification, not a generative AI chatbot. It can only respond based on the intents and responses configured in its training data.
