#import streamlit interface
import streamlit as st
#import the main.py file first, which includes the API call.
import main as mr

#streamlit app interface
#display "now showing" image
st.image(
    "images/now_showing_2.jpg",
    width=600)

#showing title of web app and page configuration
st.title("Welcome to Movie Recommender")
st.set_page_config(layout = "wide", page_icon= "🎬")
st.write("Finally know what to watch!")

#user selects/inputs genre of interest
genre = st.selectbox(
    "Please select your genres of interest",
    ("Action", "Animation", "Comedy", "Crime", "Documentary", "Drama", "Fantasy", "Horror", "Mystery", "Romance", "Science Fiction", "Thriller")
)
#user selects average rating on a slider
rating = st.slider(
    "Rating from 1-10",
    min_value=1,
    max_value=10,
)
#user selects choice start year of search
year_choice_start = st.number_input(
    "Start year",
    min_value=1900,
    max_value=2026,
    value=2000
)
#user selects choice end year of search
year_choice_end = st.number_input(
    "End year",
    min_value=1900,
    max_value=2026,
    value=2026
)
#making the search button
if st.button("Find Movies"):
    #pulling preference dict from main.py
    preferences = {
        "genre_choice": genre,
        "year_choice_start": int(year_choice_start),
        "year_choice_end": int(year_choice_end),
        "rating_choice": float(rating),
    }
    #searching TMDB for preferences, which are defined in main.py
    data = mr.search_tmdb(preferences)
    movies = data["results"]
    poster_path = movies[0]["poster_path"]
    poster_url = "https://image.tmdb.org/t/p/"
    filtered = mr.filter_movies(movies, preferences)

    #filtering movies by recommendation, displaying the top 5 movies that match search criteria (with a minimum of 50 total ratings).
    if filtered:
        recs = mr.sort_movies(filtered)
        count = 0
        cols = st.columns(5)
        for movie in recs:
            if movie.get("vote_count", 0) <= 50:
                continue
            if count == 5:
                break
            #displaying the results in easy to read columns
            with cols[count]:
                st.write(movie["title"])
                st.write(f"⭐ {movie['vote_average']}/10")
                poster_path = movie.get("poster_path")
                if poster_path:
                    poster_url = "https://image.tmdb.org/t/p/w154" + poster_path
                    imdb_url = mr.get_imdb_url(movie["id"])
                    if imdb_url:
                        st.markdown(
                            f"""
                            <a href="{imdb_url}" target="_blank">
                                <img src="{poster_url}"
                                    width="154"
                                    alt="{movie.get('title', 'Movie')} Poster"
                                    style="border-radius: 6px;">
                            </a>
                            """,
                            unsafe_allow_html=True,
                        )
                    else:
                        st.image(poster_url, width=154)
                else:
                    st.write("No poster available")
                st.caption(
                    f"Number of Ratings: {movie.get('vote_count', 0):,}"
                )
                #displaying movie details; title, release date, description, playtime, etc.
                movie_id = movie["id"]
                details = mr.get_movie_details(movie_id)
                st.write("Title:", details["title"])
                st.write("Release date:", details["release_date"])
                st.write("Description:", details["overview"])
                st.write("Playtime:", details["runtime"], "minutes")

            count += 1

        if count == 0:
            st.warning("No movies found with minimum of 50 ratings")
    else:
        st.warning("No movies found. Try changing your preferences.")
