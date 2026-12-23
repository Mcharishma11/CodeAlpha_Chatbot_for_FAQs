import json
import re
from pathlib import Path

from flask import Flask, jsonify, render_template, request
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
FAQ_PATH = BASE_DIR / "faqs.json"

for resource in ("punkt", "punkt_tab", "stopwords", "wordnet"):
    try:
        nltk.data.find(
            f"tokenizers/{resource}" if "punkt" in resource else f"corpora/{resource}"
        )
    except LookupError:
        nltk.download(resource, quiet=True)

STOP_WORDS = set(stopwords.words("english"))
LEMMATIZER = WordNetLemmatizer()


def preprocess(text: str) -> str:
    tokens = re.findall(r"[a-z0-9]+", text.lower())
    cleaned = [
        LEMMATIZER.lemmatize(tok) for tok in tokens if tok not in STOP_WORDS
    ]
    return " ".join(cleaned)


with FAQ_PATH.open("r", encoding="utf-8") as f:
    FAQS = json.load(f)

PROCESSED_QUESTIONS = [preprocess(item["question"]) for item in FAQS]
VECTORIZER = TfidfVectorizer()
FAQ_MATRIX = VECTORIZER.fit_transform(PROCESSED_QUESTIONS)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/faqs", methods=["GET"])
def get_faqs():
    return jsonify([item["question"] for item in FAQS])


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    user_message = (data.get("message") or "").strip()
    if not user_message:
        return jsonify({"reply": "Please type a question first.", "confidence": 0}), 400

    user_vec = VECTORIZER.transform([preprocess(user_message)])
    scores = cosine_similarity(user_vec, FAQ_MATRIX)[0]
    best_idx = int(scores.argmax())
    best_score = float(scores[best_idx])
    confidence = round(best_score * 100)

    if best_score < 0.2:
        return jsonify({
            "reply": "I don't have an exact answer for that yet. Try tapping one of the suggested questions above!",
            "confidence": confidence,
        })

    return jsonify({
        "reply": FAQS[best_idx]["answer"],
        "confidence": confidence,
    })


if __name__ == "__main__":
    app.run(debug=True)