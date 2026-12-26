import csv
import random
import streamlit as st

st.set_page_config(page_title="Mood Music Matcher", page_icon="🎵")
st.title("Mood Music Matcher")
st.write("Choose how you're feeling and get song recommendations.")

try:
    with open("songs.csv", newline="", encoding="utf-8") as file:
        songs = list(csv.DictReader(file))
except FileNotFoundError:
    st.error("songs.csv is missing. Add it to the project folder.")
    st.stop()

if not songs:
    st.warning("Your playlist is empty. Add songs to songs.csv.")
    st.stop()

moods = sorted({
    song.get("mood", "").strip().lower()
    for song in songs
    if song.get("mood", "").strip()
})

if not moods:
    st.warning("No moods found. Check the mood column in songs.csv.")
    st.stop()

chosen_mood = st.selectbox("How are you feeling?", moods)

if st.button("Find songs"):
    matches = [
        song for song in songs
        if song.get("mood", "").strip().lower() == chosen_mood
    ]

    recommendations = random.sample(matches, min(3, len(matches)))

    st.subheader(f"Songs for a {chosen_mood} mood")
    for song in recommendations:
        st.write(
            f"**{song.get('title', 'Unknown title')}** by "
            f"{song.get('artist', 'Unknown artist')} "
            f"— {song.get('genre', 'Unknown genre')}"
        )