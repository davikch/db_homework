import os
import requests
import dotenv
import datetime

dotenv.load_dotenv()
TMDB_API_KEY = os.getenv('TMDB_API_KEY')
timeout = (10, 20)
headers = {
    "accept": "application/json",
    "Authorization": f"Bearer {TMDB_API_KEY}"
}

def fetch_additional_data(movie_id) -> dict:
    # time.sleep(1)
    # https://developer.themoviedb.org/reference/find-by-id
    url = f"https://api.themoviedb.org/3/find/{movie_id}?external_source=imdb_id"
    response = requests.get(url, headers=headers, timeout=timeout)
    
    if not response.content:
        return {"posterURL": None, "overview": None, "release_date": None}
    print(response.content)

    movie_results = response.json().get("movie_results")
    if not movie_results:
        return {"posterURL": None, "overview": None, "release_date": None}

    poster_path = movie_results[0].get("poster_path")
    overview = movie_results[0].get("overview")
    release_date = movie_results[0].get("release_date")
    
    return {
            "posterURL": None if not poster_path \
                    # https://developer.themoviedb.org/docs/image-basics
                    else "https://image.tmdb.org/t/p/original" + poster_path,
            "overview": overview,
            "release_date": None if not release_date \
                    else datetime.datetime.strptime(release_date, "%Y-%m-%d")
    }
