import pickle
from pathlib import Path
import streamlit as st
from src.preprocessing import preprocess_text

BASE_DIR = Path(__file__).resolve().parent.parent

@st.cache_resource
def load_model():
    with open(BASE_DIR / "best_sentiment_model.pkl", "rb") as f:
        model = pickle.load(f)

    with open(BASE_DIR / "tfidf_sentiment.pkl", "rb") as f:
        tfidf = pickle.load(f)

    with open(BASE_DIR / "stopwords.pkl", "rb") as f:
        stop_words = pickle.load(f)

    return model, tfidf, stop_words

def predict_sentiment(review):
    model, tfidf, stop_words = load_model()
    cleaned_review = preprocess_text(review, stop_words)

    if not cleaned_review:
        raise ValueError(
            "Ulasan tidak memiliki kata yang dapat dianalisis."
        )

    transformed_review = tfidf.transform([cleaned_review])
    prediction = model.predict(transformed_review)[0]

    return {
        "original_review": review,
        "cleaned_review": cleaned_review,
        "sentiment": str(prediction)
    }
