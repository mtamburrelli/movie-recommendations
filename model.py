import pandas as pd
import streamlit as st
from sklearn.metrics.pairwise import cosine_similarity

movies = pd.read_csv("data/movies.csv")
ratings = pd.read_csv("data/ratings.csv")

#Unir los datos de movies y ratings
df = pd.merge(ratings, movies, on="movieId")

# Reducir dataset inicial
df = df.head(200000)

# Filtrar películas populares
movie_counts = df['title'].value_counts()
popular_movies = movie_counts[movie_counts > 50].index
df = df[df['title'].isin(popular_movies)]

# Filtrar usuarios activos
user_counts = df['userId'].value_counts()
active_users = user_counts[user_counts > 50].index
df = df[df['userId'].isin(active_users)]

#Crear una matriz de usuario-pelicula
movie_matrix = df.pivot_table(
    index='userId',
    columns='title',
    values='rating'
)

movie_matrix = movie_matrix.fillna(0)

similarity = cosine_similarity(movie_matrix.T)

def recommend(movie_name):
    if movie_name not in movie_matrix.columns:
        return []

    idx = movie_matrix.columns.get_loc(movie_name)
    scores = list(enumerate(similarity[idx]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    recommendations = []
    for i in scores[1:6]:
        recommendations.append(movie_matrix.columns[i[0]])

    return recommendations

#Streamlit app

st.title("🎬 Movie Recommender System")

st.write("Selecciona una película y obtén recomendaciones similares")

# Selector de película
movie_list = movie_matrix.columns.tolist()
selected_movie = st.selectbox("Elige una película", movie_list)

# Botón
if st.button("Recomendar"):
    results = recommend(selected_movie)

    if results:
        st.subheader("Películas recomendadas:")
        for movie in results:
            st.write("👉", movie)
    else:
        st.error("Película no encontrada")