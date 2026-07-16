# 🎬 Movie Recommendation System

> Content-based movie recommendation engine using TF-IDF and Cosine Similarity

![Python](https://img.shields.io/badge/Python-3.12-blue?style=flat&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-deployed-red?style=flat&logo=streamlit)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-ML-orange?style=flat&logo=scikit-learn)
![TMDB](https://img.shields.io/badge/TMDB-API-brightgreen?style=flat)
![Status](https://img.shields.io/badge/Status-Live-brightgreen?style=flat)

## 🔗 Live Demo
**[👉 Click here to try the app](https://movierecommendationsystem-jucegnszdpuvpwyludqzqt.streamlit.app/)**

---

## 📸 Screenshot
![Movie Recommender](<img width="1265" height="659" alt="image" src="https://github.com/user-attachments/assets/2db2a804-a347-4149-932f-e19db709550e" />
<img width="1276" height="659" alt="image" src="https://github.com/user-attachments/assets/73a23712-e3e9-422d-8ace-aed432072059" />
)

---

## 🧠 How It Works
Movie Dataset (TMDB 5000)
↓
Feature Engineering
(overview + genres + keywords + cast + crew)
↓
TF-IDF Vectorization (3000 features)
↓
Cosine Similarity Matrix (4806 × 4806)
↓
Top 5 Most Similar Movies + Posters

1. **Dataset:** TMDB 5000 Movies dataset (4806 movies)
2. **Feature Engineering:** Combined overview, genres, keywords, cast and crew into unified tags
3. **Vectorization:** TF-IDF converts movie tags to numerical vectors
4. **Similarity:** Cosine Similarity finds closest movies
5. **Posters:** Fetched live from TMDB API

---

## ✨ Features

- 🎬 Select from 4806 movies
- 🎯 Get top 5 similar movie recommendations
- 🖼️ Movie posters fetched via TMDB API
- ⚡ Parallel poster loading for fast response
- 🎭 Clean dark-themed UI

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.12 | Core language |
| Pandas | Data processing |
| Scikit-learn | TF-IDF + Cosine Similarity |
| NumPy | Matrix operations |
| Streamlit | Web application |
| TMDB API | Movie poster fetching |
| concurrent.futures | Parallel poster loading |
| Pickle | Model serialization |

---

## 📁 Project Structure
Movie_Recommendation_System/
├── app.py                          ← Streamlit application
├── movies.pkl                      ← Processed movie data
├── similarity.pkl                  ← Cosine similarity matrix (88MB)
├── requirements.txt                ← Dependencies
├── Movie Recommendations System.ipynb  ← EDA + model building
├── tmdb_5000_movies.csv           ← Raw dataset
├── tmdb_5000_credits.csv          ← Credits dataset
└── README.md
