import os
import tmdb
import wikipedia
from imdb import movies as data
from pandas import Series

if __name__ == "__main__" and not os.path.exists("fetched_data.csv"):
    data[["posterURL", "overview", "release_date"]] = data["imdb_id"].apply(tmdb.fetch_additional_data).apply(Series)
    data["wikipediaURL"] = data["title"].map(wikipedia.fetch_wikipage)

    data.to_csv("fetched_data.csv", index=False)
