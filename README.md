# Movie_Recommender
It is a recommendation system that allows the user to enter the name of a movie and returns the five most similar ones. The goal is to help the user find movies that suit their preferences.

# Datasets

In this project I have used two different datasets (movies and credits) with data of 5000 movies from TMDb.

URL: [You can find it here](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata)

# Requirements

Python 3.11 or newer

# Getting access

You need to clone the repository.

```bash
git clone https://github.com/jakub-przybylski/Movie_Recommender.git
cd Movie_Recommender
 ```

Then install pandas and scikit-learn

 ```bash
pip install pandas
python -m pip install scikit-learn
 ```

# Usage

After doing this you need to run the code.

```bash
python src/recommendation.py
```

Enter a movie title exactly as it appears in the dataset.

### Example
```text
Enter the movie you like and search for similar movies: Toy Story
Toy Story 2
Frankenweenie
Monsters, Inc.
Bolt
The Boxtrolls
```

# Author

* Jakub Przybylski
* jakubprzybylski676@gmail.com
