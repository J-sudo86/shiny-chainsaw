import pandas

ratings_data = pandas.read_csv("rating.csv")
movies_data = pandas.read_csv("movie.csv")
movie_metadata = pandas.read_csv("movies_metadata.csv")

#https://www.bing.com/search?q=formula+for+weighted+rating+imdb&qs=n&form=QBRE&sp=-1&ghc=1&lq=0&pq=formula+for+weighted+rating+imdb&sc=12-32&sk=&cvid=8B16ED186DDB45FDA96400B269C639D2

"""
Formula:
WR = (v / (v+m) * R) + (m / (m+v) * C)
Where:
v = number of votes for the movie (vote_count)
m = minimum number of votes required (threshold)
R = average rating of the movie (vote_average)
C = mean rating across all movies

https://www.kaggle.com/datasets/grouplens/movielens-20m-dataset
"""

print(ratings_data.head())
print(ratings_data.info())

# number of ratings for each movie

"""
movie_ids = movies_data["movieId"]

v = {}
R = {}

for rating in ratings_data["movieId"]:
    v[rating] = 0
    R[rating] = 0
    

for rating in ratings_data["movieId"]:
    v[rating] += 1

# number of rating for each movie

index = 0

for rating in ratings_data["movieId"]:
    R[rating] += ratings_data["rating"][index]
    index += 1
    """

# avg rating for each movie

"""C = 0

for rating in ratings_data["rating"]:
    C += rating

C /= len(ratings_data["rating"])

def WeightedRatingForMovie(movie):
    global v, R, C
    our_v = v[movie]
    our_R = R[movie]
    global C

    v = 

    our_threshold = movie_metadata["votecount"].quantile(0.9)

    return (our_v / (our_v+our_threshold) * our_R) + (our_threshold / (our_threshold+our_v) * C)
"""

C = movie_metadata["vote_average"].mean()
m = movie_metadata["vote_count"].quantile(0.9)

eligible_movies = movie_metadata.copy().loc(movie_metadata["vote_count"] >= C)

print(eligible_movies.shape)



def WeightedRatingForMovie(movie):
    if not movie in eligible_movies["belongs_to_collection"]["name"]:
        raise KeyError("Movie not in eligible movie list")
    
    v = movie_metadata[]


print(WeightedRatingForMovie("Auntie Mame (1958)"))