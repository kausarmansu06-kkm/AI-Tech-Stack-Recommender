
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

print("====================================")
print("     AI TECH STACK RECOMMENDER")
print("====================================")

# Load dataset
data = pd.read_csv("raw_skills.csv")

# Check dataset
if data.empty:
    print("Dataset is empty!")
    exit()

# Get user skills
user_input = input("\nEnter at least 3 skills (comma separated): ")

user_skills = user_input.lower().strip()

# Convert skills into TF-IDF vectors
vectorizer = TfidfVectorizer()

job_vectors = vectorizer.fit_transform(data["Skills"].astype(str))

user_vector = vectorizer.transform([user_skills])

# Calculate similarity
similarity = cosine_similarity(user_vector, job_vectors)[0]

# Store scores
data["Similarity"] = similarity * 100

# Sort recommendations
recommendations = data.sort_values(
    by="Similarity", ascending=False
).head(3)

# Display results
print("\n===== TOP 3 RECOMMENDATIONS =====")

for index, row in recommendations.iterrows():
    print("\nJob Role:", row["Job_Role"])
    print("Skills Required:", row["Skills"])
    print("Match Score:", round(row["Similarity"], 2), "%")

print("\nRecommendation completed successfully!")
