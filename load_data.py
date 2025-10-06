import pandas as pd

# Load the movies dataset
movies = pd.read_csv('data/movies.csv')

# Show the first 5 rows
print("🔹 First 5 rows:")
print(movies.head())

# Show column info
print("\n🔹 Data info:")
print(movies.info())

# Show unique genres sample
print("\n🔹 Example genres:")
print(movies['genres'].unique()[:10])
