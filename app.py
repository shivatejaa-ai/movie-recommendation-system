from flask import Flask, render_template, request, jsonify
from recommender import recommend
from tmdb import get_movie_details

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


# 👇 ADD STEP 2 HERE
@app.route("/search")
def search():

    from recommender import new_df

    query = request.args.get("q", "").lower()

    results = new_df[
        new_df["title"].str.lower().str.contains(query, na=False)
    ]["title"].head(8).tolist()

    return jsonify(results)


# 👇 Your existing recommendation route
@app.route("/recommend", methods=["POST"])
def recommendations():

    movie = request.form["movie"]

    recommended_titles = recommend(movie)

    movies = []

    for title in recommended_titles:
        details = get_movie_details(title)

        if details:
            movies.append(details)

    return render_template(
        "recommendations.html",
        movie=movie,
        movies=movies
    )


if __name__ == "__main__":
    app.run(debug=True)