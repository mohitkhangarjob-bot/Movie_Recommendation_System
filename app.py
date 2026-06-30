import os
import pickle
import requests
import gdown
import streamlit as st

# ---------------- PAGE CONFIG ---------------- #
st.set_page_config(
    page_title="Movie Recommender System",
    page_icon="🎬",
    layout="wide"
)

# ---------------- TMDB API ---------------- #
API_KEY = "8265bd1679663a7ea12ac168da84d2e8"

# ---------------- DOWNLOAD SIMILARITY FILE ---------------- #
FILE_ID = "1AQtgV65aJMQsSziju2Uq6_o4doFgtT-T"


def download_similarity():
    output = "archive/similarity.pkl"

    if not os.path.exists(output):

        os.makedirs("archive", exist_ok=True)

        with st.spinner("Downloading similarity matrix... Please wait (first run only)."):
            gdown.download(
                id=FILE_ID,
                output=output,
                quiet=False
            )


download_similarity()

# ---------------- LOAD DATA ---------------- #
@st.cache_data
def load_data():
    with open("archive/movies.pkl", "rb") as f:
        movies = pickle.load(f)

    with open("archive/similarity.pkl", "rb") as f:
        similarity = pickle.load(f)

    return movies, similarity


movies, similarity = load_data()

# ---------------- FETCH POSTER ---------------- #
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=en-US"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        poster_path = data.get("poster_path")

        if poster_path:
            return "https://image.tmdb.org/t/p/w500" + poster_path

    except Exception as e:
        print(e)

    return "https://via.placeholder.com/500x750?text=No+Poster"

# ---------------- RECOMMEND FUNCTION ---------------- #
def recommend(movie):
    movie_index = movies[movies["title"] == movie].index[0]

    distances = sorted(
        list(enumerate(similarity[movie_index])),
        reverse=True,
        key=lambda x: x[1]
    )

    recommended_names = []
    recommended_posters = []

    for i in distances[1:6]:
        movie_id = movies.iloc[i[0]].movie_id

        recommended_names.append(
            movies.iloc[i[0]].title
        )

        recommended_posters.append(
            fetch_poster(movie_id)
        )

    return recommended_names, recommended_posters

# ---------------- UI ---------------- #
st.title("🎬 Movie Recommender System")

selected_movie = st.selectbox(
    "Type or select a movie",
    movies["title"].values
)

if st.button("Show Recommendation"):

    names, posters = recommend(selected_movie)

    cols = st.columns(5)

    for col, name, poster in zip(cols, names, posters):
        with col:
            st.image(
                poster,
                use_container_width=True
            )
            st.markdown(
                f"<h5 style='text-align:center'>{name}</h5>",
                unsafe_allow_html=True
            )