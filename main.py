import pandas as pd

target_genre = input("Enter a genre (e.g., Action, Drama, Sci-Fi): ")

df = pd.read_csv('TMDB_all_movies.csv')

# deletes the strings wheree the director, rating, votes or genres is not specified
df_clean = df.dropna(
    subset=['director', 'imdb_rating', 'imdb_votes', 'genres'])

# search for the entered genre
df_genre = df_clean[df_clean['genres'].str.contains(
    target_genre, case=False, na=False)]

# filter the film's popularity based on the number of ratings to prevent "no name" films from making it to the top
df_popular = df_genre[df_genre['imdb_votes'] >= 5000]

# grouping films by diretors
director_stats = df_popular.groupby('director').agg(
    avg_rating=('imdb_rating', 'mean'),  # avg rating of the film
    # quantity of the films made by one director
    movie_count=('imdb_rating', 'count')
).reset_index()

# minimum thershold for the number of films to prevent "no name" directors from making it to the top
min_movies = 5
filtered_directors = director_stats[director_stats['movie_count'] >= min_movies]

# sorting directors by avg rating
top_10 = filtered_directors.sort_values(
    by='avg_rating', ascending=False).head(10)
top_10['avg_rating'] = top_10['avg_rating'].round(2)

print(f"\n--- TOP-10 DIRECTORS IN GENRE: {target_genre.upper()} ---")

if top_10.empty:
    print("Not enough directors found for this genre. Please try another one.")
else:
    print(top_10.to_string(index=False))
