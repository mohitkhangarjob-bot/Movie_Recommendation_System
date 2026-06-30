import pickle
import requests
import streamlit as st
import concurrent.futures

st.set_page_config(
    page_title="Movie Recommender System",
    page_icon="🎬",
    layout="wide"
)

API_KEY = "8265bd1679663a7ea12ac168da84d2e8"

@st.cache_data
def load_data():
    with open("movies.pkl", "rb") as f:
        movies = pickle.load(f)
    with open("similarity.pkl", "rb") as f:
        similarity = pickle.load(f)
    return movies, similarity

movies, similarity = load_data()

@st.cache_data(show_spinner=False)
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=en-US"
    try:
        response = requests.get(url, timeout=5)
        data = response.json()
        poster_path = data.get("poster_path")
        if poster_path:
            return "https://image.tmdb.org/t/p/w500" + poster_path
    except Exception:
        pass
    return "https://via.placeholder.com/500x750?text=No+Poster"

def fetch_posters_parallel(movie_ids):
    posters = [None] * len(movie_ids)
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        futures = {executor.submit(fetch_poster, mid): idx
                   for idx, mid in enumerate(movie_ids)}
        for future in concurrent.futures.as_completed(futures):
            idx = futures[future]
            posters[idx] = future.result()
    return posters

def recommend(movie):
    movie_index = movies[movies["title"] == movie].index[0]
    distances = sorted(
        list(enumerate(similarity[movie_index])),
        reverse=True,
        key=lambda x: x[1]
    )
    recommended_names = []
    movie_ids = []
    for i in distances[1:6]:
        recommended_names.append(movies.iloc[i[0]].title)
        movie_ids.append(movies.iloc[i[0]].movie_id)
    recommended_posters = fetch_posters_parallel(movie_ids)
    return recommended_names, recommended_posters

st.title("🎬 Movie Recommender System")

selected_movie = st.selectbox(
    "Type or select a movie",
    movies["title"].values
)

if st.button("Show Recommendation"):
    with st.spinner("Finding recommendations..."):
        names, posters = recommend(selected_movie)
    cols = st.columns(5)
    for col, name, poster in zip(cols, names, posters):
        with col:
            st.image(poster, use_container_width=True)
            st.markdown(
                f"<h5 style='text-align:center'>{name}</h5>",
                unsafe_allow_html=True
            )