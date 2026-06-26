import pandas as pd
import ast
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


movies = pd.read_csv("data/tmdb_5000_movies.csv")
credits = pd.read_csv("data/tmdb_5000_credits.csv")


movies = movies.merge(credits, on="title")


movies = movies[
    [
        "movie_id",
        "title",
        "overview",
        "genres",
        "keywords",
        "cast",
        "crew",
    ]
]

movies.dropna(inplace=True)



def convert(text):
    result = []
    for i in ast.literal_eval(text):
        result.append(i["name"])
    return result



def convert_cast(text):
    result = []
    counter = 0
    for i in ast.literal_eval(text):
        if counter != 3:
            result.append(i["name"])
            counter += 1
        else:
            break
    return result



def fetch_director(text):
    result = []
    for i in ast.literal_eval(text):
        if i["job"] == "Director":
            result.append(i["name"])
    return result


movies["genres"] = movies["genres"].apply(convert)
movies["keywords"] = movies["keywords"].apply(convert)
movies["cast"] = movies["cast"].apply(convert_cast)
movies["crew"] = movies["crew"].apply(fetch_director)

movies["overview"] = movies["overview"].apply(lambda x: x.split())


for feature in ["genres", "keywords", "cast", "crew"]:
    movies[feature] = movies[feature].apply(
        lambda x: [i.replace(" ", "") for i in x]
    )

movies["tags"] = (
    movies["overview"]
    + movies["genres"]
    + movies["keywords"]
    + movies["cast"]
    + movies["crew"]
)

new_df = movies[["movie_id", "title", "tags"]]

new_df["tags"] = new_df["tags"].apply(lambda x: " ".join(x))
new_df["tags"] = new_df["tags"].apply(lambda x: x.lower())

cv = CountVectorizer(max_features=5000, stop_words="english")

vectors = cv.fit_transform(new_df["tags"]).toarray()

similarity = cosine_similarity(vectors)


def recommend(movie):
    movie = movie.lower()

    try:
        movie_index = new_df[
            new_df["title"].str.lower() == movie
        ].index[0]

    except IndexError:
        return []

    distances = list(enumerate(similarity[movie_index]))

    movies_list = sorted(
        distances,
        reverse=True,
        key=lambda x: x[1]
    )[1:11]

    recommendations = []

    for i in movies_list:
        recommendations.append(new_df.iloc[i[0]].title)

    return recommendations