import os
import requests

TMDB_API_KEY = os.getenv('TMDB_API_KEY')
timeout = (4, 10)
headers = {
    "accept": "application/json",
    "Authorization": f"Bearer {TMDB_API_KEY}"
}

def fetch_poster(movie_id):
    # https://developer.themoviedb.org/reference/find-by-id
    url = f"https://api.themoviedb.org/3/find/{movie_id}?external_source=imdb_id"
    response = requests.get(url, headers=headers, timeout=timeout).json()

    # https://developer.themoviedb.org/docs/image-basics
    return "https://image.tmdb.org/t/p/original" + \
    response.get("movie_results")[0].get("poster_path")
