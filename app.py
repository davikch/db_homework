from flask import Flask, render_template, abort, request
from db_init import engine
from sqlalchemy import text

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():

    query = ""
    if request.method == "POST":
        query = request.form.get("search", "").strip()

    with engine.connect() as conn:
        if query:
            # Use ILIKE for case-insensitive search
            sql = text(
                "SELECT imdb_id, title, release_date, \"posterURL\" "
                "FROM movies WHERE title ILIKE :q"
            )
            result = conn.execute(sql, {"q": f"%{query}%"})
        else:
            sql = text(
                "SELECT imdb_id, title, release_date, \"posterURL\" "
                "FROM movies"
            )
            result = conn.execute(sql)
        movies = result.fetchall()

    return render_template("index.html", movies=movies, query=query)

@app.route("/movie/<imdb_id>")
def movie_page(imdb_id):

    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT * FROM movies WHERE imdb_id = :id"), {"id": imdb_id}
        )
        movie = result.fetchone()

    if not movie:
        abort(404)

    return render_template("movie.html", movie=movie)


if __name__ == "__main__":
    app.run(debug=True, port=10500, host="0.0.0.0")

