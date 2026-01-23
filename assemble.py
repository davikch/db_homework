import os
import tmdb
import wikipedia
from imdb import FILE, result as data

if __name__ == "__main__":
    data["dateFetched"] = os.path.getctime(FILE)
    data["posterURL"] = tmdb.fetch_poster(data["imdb_id"])
    data["wikipediaURL"] = wikipedia.fetch_wikipage(data["title"])

    data.to_csv("fetched_data.csv")
