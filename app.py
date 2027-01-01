
import streamlit as st

from dotenv import load_dotenv

from modules.ai_engine import FilmForgeAI
film_forge = FilmForgeAI()

st.title("FilmForgeAI")
st.write("AI Film Script Recommender")

idea = st.text_input("Enter your film idea")

if st.button("Generate Script"):
    if idea:
        result = film_forge.generate_script(idea)
        st.write(result)
from modules.recommender import recommend_genres
from modules.database import (
    initialize_database,
    save_movie,
    get_movies
)
from modules.exporters import export_txt

load_dotenv()

st.set_page_config(
    page_title="FilmForge AI",
    page_icon="🎬",
    layout="wide"
)

initialize_database()

st.title("🎬 FilmForge AI")

st.subheader(
    "Your AI-powered Movie Story & Screenplay Generator"
)

menu = st.sidebar.selectbox(
    "Navigation",
    [
        "Home",
        "Movie Name Generator",
        "Story Generator",
        "Screenplay Generator",
        "Genre Recommender",
        "My Movies"
    ]
)

try:
    ai = FilmForgeAI()
except Exception as e:
    ai = None
    st.sidebar.error(str(e))


if menu == "Home":

    st.header("Welcome to FilmForge AI")

    st.write(
        "Turn your imagination into a complete movie concept."
    )

    st.info(
        "Generate titles, stories, characters and screenplays."
    )


elif menu == "Movie Name Generator":

    st.header("🎬 AI Movie Name Generator")

    idea = st.text_area("Describe your movie")

    language = st.selectbox(
        "Select language",
        ["English", "Hindi", "Odia"]
    )

    if st.button("Generate Movie Names"):

        if ai and idea.strip():

            with st.spinner("Generating titles..."):

                result = ai.generate_titles(
                    idea,
                    language
                )

            st.markdown(result)

            st.download_button(
                "Download Titles",
                export_txt(result),
                "movie_titles.txt"
            )


elif menu == "Story Generator":

    st.header("📖 AI Story Generator")

    idea = st.text_area("Enter your movie idea")

    genre = st.selectbox(
        "Movie genre",
        [
            "Action",
            "Romance",
            "Thriller",
            "Drama",
            "Comedy",
            "Horror",
            "Mystery",
            "Sci-Fi"
        ]
    )

    language = st.selectbox(
        "Language",
        ["English", "Hindi", "Odia"]
    )

    if st.button("Generate Story"):

        if ai and idea.strip():

            with st.spinner("Writing your story..."):

                result = ai.generate_story(
                    idea,
                    genre,
                    language
                )

            st.session_state["story"] = result

            st.markdown(result)

            st.download_button(
                "Download Story",
                export_txt(result),
                "movie_story.txt"
            )


elif menu == "Screenplay Generator":

    st.header("🎥 Screenplay Generator")

    story = st.text_area(
        "Paste your movie story",
        value=st.session_state.get("story", ""),
        height=250
    )

    language = st.selectbox(
        "Screenplay language",
        ["English", "Hindi", "Odia"]
    )

    if st.button("Generate Screenplay"):

        if ai and story.strip():

            with st.spinner("Writing screenplay..."):

                result = ai.generate_screenplay(
                    story,
                    language
                )

            st.session_state["screenplay"] = result

            st.markdown(result)

            st.download_button(
                "Download Screenplay",
                export_txt(result),
                "screenplay.txt"
            )


elif menu == "Genre Recommender":

    st.header("🤖 ML Movie Genre Recommender")

    idea = st.text_area(
        "Describe your movie concept"
    )

    if st.button("Recommend Genres"):

        if idea.strip():

            results = recommend_genres(idea)

            for name, score in results:

                st.write(
                    f"**{name}** — {score:.2%} similarity"
                )


elif menu == "My Movies":

    st.header("💾 My Saved Movies")

    movies = get_movies()

    if not movies:

        st.info("No saved movies yet.")

    else:

        for movie in movies:

            with st.expander(movie[1] or "Untitled Movie"):

                st.write("Idea:", movie[2])
                st.write("Genre:", movie[3])
                st.write("Language:", movie[4])
                st.write("Story:", movie[5])
                st.write("Screenplay:", movie[6])
