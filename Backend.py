import requests
import sys
from collections import Counter
import os
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("API_KEY")


sys.stdout.reconfigure(encoding="utf-8")

# takes query and returns list of json elements containing movies from TMDb
def search_movie(movie_name):
    url = "https://api.themoviedb.org/3/search/movie"

    headers = {
        "accept": "application/json"
    }

    params = {
        "api_key": key,
        "query": movie_name
    }

    response = requests.get(url, headers=headers, params=params)
    return response.json()

# Takes json array and returns titles of films with year
def get_titles(movies):
    output = []
    for movie in movies:
        curr = movie["title"] + " (" + movie["release_date"][:4] + ")"
        output.append(curr)
    return output

# Returns movie title + description
def print_movie(movie_json, movie):
    output = movie + "- " + movie_json["overview"]
    return output

# gets similar movies from array of ids from TMDb
def movie_rec(id):
    movie_recs = []

    url = f"https://api.themoviedb.org/3/movie/{id}/similar"

    params = {
        "api_key": key,
        "language": "en-GB",
        "page": 1
    }

    response = requests.get(url, params=params)
    data = response.json()

    movie_recs_json = data["results"]

    for movie in movie_recs_json:
        movie_recs.append(movie)

    return movie_recs

#Narrows down recs from movie_rec() to top three
def get_all_recs(movies):
    top_three = []
    movie_recs = []
    movie_titles = []

    for movie in movies:
        curr = movie_rec(movie)
        movie_recs = movie_recs + curr


    movie_recs = sorted(movie_recs, key=lambda d: d['popularity'])
    movie_recs.reverse()

    for movie in movie_recs:
        if movie["id"] not in movies:
            movie_titles.append(movie["title"])


    common = Counter(movie_titles).most_common(1)

    top_three.append(common[0][0])

    i = 0
    while len(top_three) != 3:
        if movie_titles[i] not in top_three:
            top_three.append(movie_titles[i])
            i += 1
    return top_three

