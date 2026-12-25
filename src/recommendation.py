import pandas as pd 
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

#Loading csv files with pandas
movies_data = pd.read_csv('./datasets/tmdb_5000_movies.csv')
credits_data = pd.read_csv('./datasets/tmdb_5000_credits.csv')

#Merging both datasets
movies = pd.merge(credits_data.drop(columns='title'), movies_data, on='movie_id', validate='one_to_one')

features = ['keywords','genres','cast']

#Function that combines all values into one string
def combined_features(row):
    return row['keywords']+" "+row['genres']+" "+row['cast']

movies["combined_features"] = movies.apply(combined_features, axis=1)

#Changing this data into a vector
vectorizer = CountVectorizer()
count_matrix = vectorizer.fit_transform(movies["combined_features"])

#Similarity vector
cosine_sim = cosine_similarity(count_matrix)

def getTitle(index):
    return movies[movies.index == index]["title"].values[0]

def getIndex(title):
    titles = movies.title.str.replace(" ","").str.lower()
    matches = movies.index[titles == title]
    if len(matches) == 0:
        raise ValueError("There is no such movie in the database")
    return matches[0]


while(True):
    user_likes = input("Enter the movie you like and search for similar movies: ")
    users_title = user_likes.replace(" ","").lower()
    movie_index = getIndex(users_title)
    similar_movies = list(enumerate(cosine_sim[movie_index]))

    sorted_movies = sorted(similar_movies, key=lambda x: x[1], reverse=True)

    #loop for demonstrating five most similar movies
    for m in sorted_movies[1:6]:
        print(getTitle(m[0]))

