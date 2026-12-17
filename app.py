import numpy as np
import pandas as pd
import streamlit as st
import pickle
import requests

songs = pickle.load(open('songs.pkl', 'rb'))
final_score = pickle.load(open('final_score.pkl', 'rb'))

def fetch_poster(song_id):
    poster_path = "https://img.youtube.com/vi/{}/0.jpg".format(song_id)
    return poster_path

def recommend(song):
    index = songs[songs['song_title'] == song].index[0]
    distances = final_score[index]
    song_list = sorted(list(enumerate(final_score[index])),reverse=True, key= lambda x:x[1])[1:6]

    recommended_songs = []
    recommended_songs_posters = []
    recommended_songs_url = []

    for i in song_list:
        song_id = songs.iloc[i[0]].youtubeurlid
        poster_path = "https://img.youtube.com/vi/{}/0.jpg".format(song_id)

        recommended_songs.append(songs.iloc[i[0]].song_title)
        recommended_songs_posters.append(poster_path)
        recommended_songs_url.append(songs.iloc[i[0]].youtube_url)

    return recommended_songs, recommended_songs_posters, recommended_songs_url



st.title("Songs Recommender System")
selected_song = st.selectbox(
    "Want some similar songs?", songs['song_title'].values
)


if st.button("Recommend"):
    names , posters, urls = recommend(selected_song)

    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.image(posters[0])
        st.caption(names[0])
        st.link_button("▶ Play on YouTube", urls[0])
    with col2:
        st.image(posters[1])
        st.caption(names[1])
        st.link_button("▶ Play on YouTube", urls[1])
    with col3:
        st.image(posters[2])
        st.caption(names[2])
        st.link_button("▶ Play on YouTube", urls[2])
    with col4:
        st.image(posters[3])
        st.caption(names[3])
        st.link_button("▶ Play on YouTube", urls[3])
    with col5:
        st.image(posters[4])
        st.caption(names[4])
        st.link_button("▶ Play on YouTube", urls[4])