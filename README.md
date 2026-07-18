# 📰 Fake News Detection using Machine Learning

## 📌 Project Overview

This project detects whether a news article is **Fake** or **Real** using Machine Learning.

The model is trained using Logistic Regression and TF-IDF Vectorization.

A Streamlit web application is used to make predictions.

---

## 🚀 Features

- Data Cleaning
- Exploratory Data Analysis (EDA)
- TF-IDF Feature Extraction
- Logistic Regression Model
- 98.5% Accuracy
- Interactive Streamlit Web App

---

## 📂 Project Structure

```
Fake-News-Detection/
│
├── app.py
├── fake_news_model.pkl
├── tfidf_vectorizer.pkl
├── requirements.txt
├── README.md
├── 01_Data_Exploration.ipynb
│
└── dataset/
    ├── Fake.csv
    └── True.csv
```

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib
- Matplotlib

---

## 📊 Machine Learning Pipeline

1. Load Dataset
2. Data Cleaning
3. Add Labels
4. Merge Dataset
5. Remove Duplicate Records
6. Shuffle Dataset
7. Train-Test Split
8. TF-IDF Vectorization
9. Logistic Regression Training
10. Model Evaluation
11. Web Application using Streamlit

---

## 📈 Model Performance

- Accuracy: **98.56%**

---

## ▶️ Run the Project

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the Streamlit app:

```bash
streamlit run app.py
```

---

## 👨‍💻 Author

**Sudhan Kondapathri**

Integrated M.Tech Artificial Intelligence

VIT Bhopal University