import difflib
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import requests

TMDB_API_KEY = 'd37d257cab98aec7292d7e384cc80c64'  # Replace with your actual TMDB API key

def get_poster_url(movie_title):
    search_url = f"https://api.themoviedb.org/3/search/movie?api_key={TMDB_API_KEY}&query={movie_title}"
    response = requests.get(search_url).json()

    if response['results']:
        poster_path = response['results'][0].get('poster_path')
        if poster_path:
            return f"https://image.tmdb.org/t/p/w500{poster_path}"
    return None

# Load movie data
movies = pd.read_csv('data/movies.csv')

# Replace 'no genres listed' with empty string
movies['genres'] = movies['genres'].replace("(no genres listed)", "")

# Vectorize the genres text
vectorizer = CountVectorizer(tokenizer=lambda x: x.split('|'))
genre_matrix = vectorizer.fit_transform(movies['genres'])

# Compute cosine similarity
similarity = cosine_similarity(genre_matrix)

# Function to recommend movies
def recommend(user_input, num_recommendations=5):
    # Try to find a close match for user input
    close_matches = difflib.get_close_matches(user_input, movies['title'], n=1, cutoff=0.5)

    if not close_matches:
        return [f"❌ No close match found for '{user_input}'"]

    movie_title = close_matches[0]

    # Get index of the best match
    idx = movies[movies['title'] == movie_title].index[0]

    # Get similarity scores
    sim_scores = list(enumerate(similarity[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)[1:num_recommendations+1]

    # Get recommended titles
    recommended_titles = [movies.iloc[i[0]].title for i in sim_scores]

    # Build list with posters
    recommended_movies = []
    for title in recommended_titles:
        poster = get_poster_url(title)
        recommended_movies.append({'title': title, 'poster': poster})

    return recommended_movies
