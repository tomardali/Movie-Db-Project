import tkinter as tk
from tkinter import Text, Label
import Backend

window = tk.Tk()
window.title("Movie Recommendation Engine")
window.geometry("1250x500")


def run_search():
    global search_movies
    text = search_var.get()
    response = Backend.search_movie(text)
    search_movies = Backend.get_titles(response["results"])

    suggestion_list.delete(0, tk.END)

    for movie in search_movies:
        suggestion_list.insert(tk.END, movie)
window.bind("<Return>", run_search)

# adds selected movies to the text boxes
def on_double_click(event):
    global movie1, movie2, movie3, movies
    i = suggestion_list.curselection()
    movie = suggestion_list.get(i)
    movie_temp = movie[:-7]
    movie_json = Backend.search_movie(movie_temp)["results"][0]
    movie_output = Backend.print_movie(movie_json, movie)
    if movie3 == False:
        movies.append(movie_json["id"])
    if movie1 == False:
        movie1_T.insert(tk.END, movie_output)
        movie1 = True
    elif movie2 == False:
        movie2_T.insert(tk.END, movie_output)
        movie2 = True
    elif movie3 == False:
        movie3_T.insert(tk.END, movie_output)
        movie3 = True

# adds reccomendations to text boxes
def get_recs():
    global movies
    recs = Backend.get_all_recs(movies)
    recs_json = []
    for i in range(3):
        recs_json.append(Backend.search_movie(recs[i])["results"][0])

    #recs = list(map(Backend.get_titles, recs_json))
    movie4_T.insert(tk.END, Backend.print_movie(recs_json[0], recs[0]))
    movie5_T.insert(tk.END, Backend.print_movie(recs_json[1], recs[1]))
    movie6_T.insert(tk.END, Backend.print_movie(recs_json[2], recs[2]))
    


movie1 = False
movie2 = False
movie3 = False
movies = []
    
search_var = tk.StringVar()
search_entry = tk.Entry(window, textvariable=search_var, font=("Arial", 12), width = 80)
search_entry.pack()
search_button = tk.Button(window, text="Search", command=run_search)
search_button.pack()
suggestion_button = tk.Button(window, text="Generate Recommendations", command=get_recs)
suggestion_button.pack()

suggestion_list = tk.Listbox(window, font=("Arial", 12), width = 80)
suggestion_list.pack()
suggestion_list.bind("<Double-Button-1>", on_double_click)

movie1_T = Text(window, height = 40, width = 25)
movie1_T.pack(side=tk.LEFT)

movie2_T = Text(window, height = 40, width = 25)
movie2_T.pack(side=tk.LEFT)

movie3_T = Text(window, height = 40, width = 25)
movie3_T.pack(side=tk.LEFT)

movie4_T = Text(window, height = 40, width = 25)
movie4_T.pack(side=tk.RIGHT)

movie5_T = Text(window, height = 40, width = 25)
movie5_T.pack(side=tk.RIGHT)

movie6_T = Text(window, height = 40, width = 25)
movie6_T.pack(side=tk.RIGHT)



window.mainloop()