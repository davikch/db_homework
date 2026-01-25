import pandas as pd
import typing

FILE = "title.basics.tsv"

data = pd.read_csv(
    FILE,
    sep="\t",
    na_values="\\N",
    dtype=str
)

data["startYear"] = data["startYear"].map(int, na_action="ignore")

def int_or_none(a):
    try:
        return int(a)
    except ValueError:
        return None

data["runtimeMinutes"] = data["runtimeMinutes"].map(int_or_none, na_action="ignore")

movies = typing.cast(
        pd.DataFrame,
        data[
    (data["titleType"] == "movie") &
    (data["startYear"] >= 2000) &
    (data["isAdult"] == "0")
]
        )


movies = movies.sample(n=500)

movies = movies.drop(columns=["titleType", "originalTitle", "endYear", "startYear", "isAdult"])
movies = movies.rename(
    columns={
        "tconst": "imdb_id",
        "primaryTitle": "title",
    }
)
