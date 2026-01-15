import streamlit as st
import joblib
import pandas as pd




# Load the saved files
movies = joblib.load('movies_.pkl')
similarity = joblib.load('similarity_.pkl')


def recommend(movie_name):
   
    movie_index = movies[movies['title'] == movie_name].index[0]
    
   
    top_movies = sorted(
        enumerate(similarity[movie_index]),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]
    
   
    recommendations = []
    for i in top_movies:
        title = movies.iloc[i[0]]['title']
        score = i[1]  
        recommendations.append((title, score))
    
    return recommendations


st.set_page_config(page_title="Movie Recommender", layout="centered")
st.title("Movie Recommender System")
st.write("Content-based recommendation using NLP & cosine similarity")

movie_list = movies['title'].values
selected_movie = st.selectbox("Select a movie", movie_list)

if st.button("Recommend"):
    st.subheader("Recommended Movies:")
    results = recommend(selected_movie)
    
  
    for movie, score in results:
        st.write(f"{movie} — Similarity: {score:.2f}")
    
   
    avg_score = sum([score for _, score in results]) / len(results)
    st.write(f"Average similarity score: {avg_score:.2f}")
