# CodeAlpha Chatbot for FAQs

A Flask-based FAQ chatbot built for the CodeAlpha Artificial Intelligence internship (Task 2). It preprocesses user questions with NLTK, vectorizes the FAQ dataset using TF-IDF, and returns the closest matching answer via cosine similarity.

## Project Structure

- `app.py` — Flask backend, NLTK text preprocessing, `/faqs` chips endpoint, and cosine similarity matcher
- `faqs.json` — Question-and-answer dataset
- `templates/index.html` — Chat user interface with suggestion chips and clear button
- `static/style.css` — Styling for the chat card, chips, and messages
- `static/script.js` — Client-side logic for loading chips and sending messages to `/chat`
- `requirements.txt` — Python dependencies

## Setup & Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt