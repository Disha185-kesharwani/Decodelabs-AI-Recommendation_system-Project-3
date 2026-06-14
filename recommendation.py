import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
df = pd.read_csv("Data/schemes.csv")

print("Dataset loaded successfully!")
print(df.head())

# Convert scheme features into vectors
vectorizer = TfidfVectorizer()

scheme_vectors = vectorizer.fit_transform(df["Features"])

print("\nVectorization completed!")
print("Shape:", scheme_vectors.shape)

print("\nEnter your details:")

occupation = input("Occupation (student/farmer/entrepreneur/etc.): ").lower()
gender = input("Gender (male/female): ").lower()
category = input("Category (student/farmer/business/worker/etc.): ").lower()

user_profile = f"{occupation} {gender} {category}"
print("\nUser Profile:", user_profile)

user_vector = vectorizer.transform([user_profile])

print("\nUser vector created successfully!")
print("Shape:", user_vector.shape)

# Calculate similarity scores
similarity_scores = cosine_similarity(user_vector, scheme_vectors)

similarity_scores = cosine_similarity(user_vector, scheme_vectors)


# Get similarity scores as a 1D array
scores = similarity_scores.flatten()

# Get indices of top 5 schemes
top_indices = scores.argsort()[-5:][::-1]

print("\nTop 5 Recommended Schemes:\n")

recommendation_found = False

for index in top_indices:
    if scores[index] > 0:
        recommendation_found = True
        print(f"{df.iloc[index]['Scheme_Name']} ")

if not recommendation_found:
    print("No matching schemes found.")