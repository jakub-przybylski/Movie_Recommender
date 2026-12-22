import pandas as pd 

#Loading csv files with pandas
movies_data = pd.read_csv('./datasets/tmdb_5000_movies.csv')
credits_data = pd.read_csv('./datasets/tmdb_5000_credits.csv')

#Merging both datasets
movies = pd.merge(credits_data, movies_data, on='movie_id')

#Preprocessing and cleaning data 
movies.dropna(inplace = True)

features = ['keywords','genres','cast','crew']

#In this function the values from 'features' will be connected into one string

def combineToString(row):
    return "row['keywords']+" "+row['genres']+" "+row['cast']+" "+row['crew']"




