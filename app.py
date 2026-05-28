import streamlit as st
import pickle

# Load data
movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# App title
st.title("Movie Recommender System")

# Movie dropdown
movies_list = movies['title'].values

selected_movie_name = st.selectbox(
    'Select a movie',
    movies_list
)

# Recommendation function
def recommend(movie):

    movie_index = movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movie_distances = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []

    for i in movie_distances:
        recommended_movies.append(
            movies.iloc[i[0]].title
        )

    return recommended_movies


# Button
if st.button('Recommend'):

    recommendations = recommend(selected_movie_name)

    for movie in recommendations:
        st.write(movie)