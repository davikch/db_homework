import sys

import pandas as pd
import db_init

def prune_columns(dataframe):
    table_columns = [col["name"] for col in db_init.movie_columns]
    return dataframe[[c for c in dataframe.columns if c in table_columns]]

def remove_duplicates(dataframe):
    with db_init.engine.connect() as conn:
        existing_ids = pd.read_sql("SELECT imdb_id FROM movies", conn)
    return dataframe[~dataframe['imdb_id'].isin(existing_ids['imdb_id'])]

def dump_to_sql(csv_input):
    df = pd.read_csv(csv_input)
    df = prune_columns(df)
    df = remove_duplicates(df)
    df.to_sql('movies', con=db_init.engine, if_exists='append', index=False)
    print("Dumped?")

if len(sys.argv) >= 2:
    for i in range(1, len(sys.argv)):
        dump_to_sql(sys.argv[i])
else:
    print("Please provide a csv.")
