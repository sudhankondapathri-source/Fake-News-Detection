import streamlit as st
import joblib
import re

# Load the saved model and vectorizer
model = joblib.load("fake_news_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")


# Text cleaning function
def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"<.*?>", "", text)
    text = re.sub(r"[^\w\s]", "", text)
    text = re.sub(r"\d+", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


# Prediction function
def predict_news(news_text):
    news_text = clean_text(news_text)
    vector = vectorizer.transform([news_text])
    prediction = model.predict(vector)

    if prediction[0] == 0:
        return "🛑 Fake News"
    else:
        return "✅ Real News"


# Streamlit UI
st.set_page_config(page_title="Fake News Detector", page_icon="📰")

st.title("📰 Fake News Detection")
st.write("Enter a news article below and click **Predict**.")

news_input = st.text_area("News Text", height=200)

if st.button("Predict"):
    if news_input.strip() == "":
        st.warning("Please enter some news text.")
    else:
        result = predict_news(news_input)

        if "Fake" in result:
            st.error(result)
        else:
            st.success(result)