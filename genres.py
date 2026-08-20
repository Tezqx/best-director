import pandas as pd


df = pd.read_csv('TMDB_all_movies.csv')


df_clean = df.dropna(subset=['genres'])


all_genres = set()


for genres_string in df_clean['genres']:

    genres_list = [g.strip() for g in genres_string.split(',')]
    all_genres.update(genres_list)


print("--- ВСЕ ЖАНРЫ В ТВОЕЙ БАЗЕ ДАННЫХ ---")
for genre in sorted(list(all_genres)):
    print(genre)
