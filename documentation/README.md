# Movie Recommender User Guide
The The Movie Recommender Application helps users decide what movie to watch. Users can search based on genre, release year, rating, and popularity instead of looking through thousands of movies. It  focuses on finding top-rated moviess and presenting them to users.

**Movie Recommender contains two files, main.py and app.py. main.py contains the main functionality of the search system including collecting preferences, connecting to the TMDB API, sorting and filtering movie data, and retrieving the relevant movie information.** 

**The app.py file is mostly used for the streamlit interface.** 

___________________

**Setup**
Before using the application you must have:
- A TMDB access token
- Python 3.0 and above.
- Internet access

In order to begin using the Movie Recommender app you must request an TMDB API key.
1. Visit The Movie Database (https://www.themoviedb.org/).
2. Create an account or sign in.
3. Go to your account settings and find the API section.
4. Follow TMDB's instructions to request an API key/token.
5. Copy your API access token into a new "keys.py" file.

To set up your API token:
1. Create a file named keys.py
2. Add a token access name (ie. token = "YOUR_API_HERE") Make sure to keep this information private- do not upload the token to Github or other online repositiories. 

To start the application, first install streamlit.
1. pip install streamlit requests 
in the same terminal window:
2. run: streamlit run app.py
The application window will open automatically in your web browser. If it does not, Streamlit will provide a local URL in the terminal that you can open manually. 

___________________

**How to Use Movie Recommender**
- Step 1: Choose a genre
Use the genre dropdown menu to select the type of movie you would like to watch.

- Step 2: Set your preferences
Use the rating slider to select the minimum movie rating you want.
Enter a starting year and an ending year to choose the release date range for your recommendations.

- Step 3: Find movies
Click the Find Movies button to search for movies matching your preferences.
The application will retrieve movie information from TMDB and display the matching recommendations.
![Movie_Recommender](images/movie_rec.png)

- Step 4: Browse your recommendations
The results are displayed in columns. Each movie includes information such as:
Movie title
Average user rating
Release date
Number of user ratings
Movie poster
Additional movie details, where available
The application displays up to five recommendations.
![Movie_Recommender](images/results.png)

- Step 5: Visit IMDb
If an IMDb page is available for a movie, click its poster to open the movie's IMDb page in your browser.
![Movie_Recommender](images/IMDB_preview.png)

___________________

**Potential errors and solutions**:
Problem: Application does not start.
- Check: Check to make sure Streamlit is installed and running. Re-run streamlit run app.py and identify potential errors in the terminal.

Problem: No movies are displayed
- Check: Try selecting a different minimum rating or widening the release date range. 
![Movie_Recommender](images/50_error.png)

Problem: Some movie posters are missing
- Check: Some posters may not be available through IMDB.

Problem: Some movie IMDB pages do not open when I click on the poster.
- Check: Not every movie has an IMDB ID, this may result in no direct link. 

Problem: TMDB API error
- Check: Make sure your API token in keys.py is correct and that you have a stable internet connection. 

___________________

**Not currently supported/Important Considerations**
- The application currently allows users to select one genre at a time through the interface.
- Five movie recommendations are displayed at a time
- Movies with 50 or fewer user ratings are excluded from the displayed recommendations.
- An internet connection and a valid TMDB API token are required.

