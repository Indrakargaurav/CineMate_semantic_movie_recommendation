# recommender.py
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load precomputed movie data and vectors
with open("movies.pkl", "rb") as f:
    movies = pickle.load(f)

with open("vectors.pkl", "rb") as f:
    movie_vectors = pickle.load(f)

# Load model (same one used during vector generation)
model = SentenceTransformer('sentence-transformers/all-mpnet-base-v2')

def get_similar_movies(movie_title, k=5):
    matches = movies[movies["title"].str.lower() == movie_title.lower()]
    if matches.empty:
        return []

    idx = matches.index[0]
    query_vec = movie_vectors[idx].reshape(1, -1)
    similarities = cosine_similarity(query_vec, movie_vectors)[0]
    top_k_indices = np.argsort(similarities)[::-1][1:k+1]

    results = movies.iloc[top_k_indices][["id", "title"]].to_dict(orient="records")
    return results

# app.py
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Allow cross-origin requests from React frontend

@app.route("/")
def index():
    return "🎬 Movie Recommender API is running!"

@app.route("/api/recommend", methods=["POST"])
def recommend():
    try:
        data = request.get_json()
        movie = data.get("movie", "").strip()

        if not movie:
            return jsonify({"error": "Movie title is required"}), 400

        recommendations = get_similar_movies(movie)
        if not recommendations:
            return jsonify({"error": f"No recommendations found for '{movie}'"}), 404

        return jsonify({"recommendations": recommendations})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
