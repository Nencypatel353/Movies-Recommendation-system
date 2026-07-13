import nltk
import sklearn
import streamlit as st
import pickle
import joblib

st.title("Movie recommendation system")

with open("movies.pickle" ,'rb') as m:
    movies = pickle.load(m)

similarities = joblib.load("simlarity.joblib")

movie_names = movies['title'].values


def recommend(name_movie):
    movie_index = movies[movies['title'] == name_movie].index[0]
    recommendations = similarities[movie_index]
    movie_list = sorted(enumerate(recommendations) , reverse=True , key=lambda x:x[1])[1:6]
    recommendedmovies_list = []
    for i in movie_list:
        recommendedmovies_list.append(movies.iloc[i[0]].title)

    return recommendedmovies_list

    

name_movie = st.selectbox("Enter the movie name" , movie_names)

if st.button("Recommend"):
    r= recommend(name_movie)
    st.write("The recommended Movies are :")

    for i in r:
        st.write(i)