import pandas as pd
import os
import requests
import time

FILE = "title.basics.tsv"

data = pd.read_csv(
    FILE,
    sep="\t",
    na_values="\\N",
    dtype=str
)
movies = data[
    (data["titleType"] == "movie") &
    (data["startYear"] >= 2000)
]
sample = movies.sample(n=1000).DataFrame()

result = sample[["tconst", "primaryTitle", "startYear"]].rename(
    columns={
        "tconst": "imdb_id",
        "primaryTitle": "title",
        "startYear": "year"
    }
)
