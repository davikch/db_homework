import os
from sqlalchemy import Table, Column, Integer, String, Date, Text
from sqlalchemy import create_engine, inspect
from sqlalchemy.orm import registry
import dotenv


# https://docs.sqlalchemy.org/en/20/orm/mapping_styles.html#imperative-mapping
mapper_registry = registry()

movie_table = Table(
        "movies",
        mapper_registry.metadata,
        Column("imdb_id", String, primary_key=True),
        Column("title", String),
        Column("release_date", Date),
        Column("overview", Text),
        Column("runtimeMinutes", Integer),
        Column("posterURL", String),
        Column("wikipediaURL", String),
        )
class Movie:
    pass

mapper_registry.map_imperatively(Movie, movie_table)


dotenv.load_dotenv()
PASSWORD = os.getenv("POSTGRES_PASSWORD")
DB = os.getenv("POSTGRES_DB")
USER = os.getenv("POSTGRES_USER")

engine = create_engine(f"postgresql://{USER}:{PASSWORD}@localhost:5432/{DB}")
mapper_registry.metadata.create_all(engine)

movie_columns = inspect(engine).get_columns("movies")
