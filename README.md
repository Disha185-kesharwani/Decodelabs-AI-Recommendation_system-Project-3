Government Scheme Recommendation System

Government Scheme Recommendation System is a content-based recommendation project developed using Python and Scikit-learn. The system suggests relevant government schemes to users based on their profile information such as occupation, gender, and category.

This project demonstrates the implementation of recommendation system concepts using TF-IDF Vectorization and Cosine Similarity.

Problem Statement

Many citizens are unaware of government schemes that may benefit them. Finding relevant schemes can be difficult due to the large number of available programs and varying eligibility criteria.

The objective of this project is to provide personalized government scheme recommendations based on user characteristics.

Features

• Takes user input:

Occupation
Gender
Category

• Uses a Content-Based Filtering approach.

• Converts textual features into numerical vectors using TF-IDF.

• Calculates similarity between user profiles and scheme profiles using Cosine Similarity.

• Displays the Top 5 recommended government schemes.

Technologies Used

• Python

• Pandas

• Scikit-learn

• TF-IDF Vectorizer

• Cosine Similarity

Project Structure

Decodelabs-AI-Recommendation_system-Project-3

│ └── schemes.csv

├── recommendation.py

├── test_dataset.py

├── requirements.txt

└── README.md

Dataset Description

The dataset contains government schemes and their associated features.

Dataset Columns

Column Name	Description
Scheme_Name	Name of the government scheme
Features	Keywords representing the target beneficiaries

Example:

Scheme_Name	Features
PM-KISAN	farmer adult rural low_income
Mudra Loan	entrepreneur business self_employed

Methodology

Load the dataset using Pandas.
Convert scheme features into TF-IDF vectors.
Collect user information.
Create a user profile.
Transform the user profile using the same TF-IDF vectorizer.
Compute Cosine Similarity between the user profile and scheme vectors.
Rank schemes based on similarity scores.
Display the Top 5 recommendations.
