import requests
from urllib.parse import quote

API_KEY = "6e7e2edb0b4efb422bc78d88c14be4fc"

def get_movie_details(title):
    try:
        url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={quote(title)}"

        response = requests.get(
            url,
            timeout=10,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        data = response.json()

        if not data["results"]:
            return None

        results = data.get("results", [])

        movie = None

        for item in results:
            if item["title"].lower() == title.lower():
                movie = item
                break

            if movie is None and results:
                movie = results[0]

            if movie is None:
                return None

        poster = None
        if movie.get("poster_path"):
            poster = "https://image.tmdb.org/t/p/w500" + movie["poster_path"]

        return {
            "title": title,
            "poster": poster,
            "rating": movie.get("vote_average", "N/A"),
            "year": movie.get("release_date", "")[:4],
            "overview": movie.get("overview", ""),
            "trailer": f"https://www.youtube.com/results?search_query={quote(title)}+official+trailer"
        }
            
        

    except Exception as e:
        print(e)
        return None