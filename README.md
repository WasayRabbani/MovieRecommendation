# Movie Recommender System

This is a **Content-Based Movie Recommender System** built using Python, NLP, and cosine similarity.  
It recommends movies similar to a selected movie based on genres, keywords, cast, crew, and overview.

---

## Features

- Preprocessing of movie dataset (`tmdb_5000_movies.csv` + `tmdb_5000_credits.csv`)
- Feature extraction from **genres, keywords, cast, crew, overview**  
- Text vectorization using **CountVectorizer**  
- Cosine similarity calculation between movie tags  
- Returns **top 5 recommended movies** for any input movie  
- Can show similarity score for each recommendation  

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/WasayRabbani/Movie-Recommendation-System.git
cd movie-recommender

2. Create a virtual environment:
python -m venv env
source env/bin/activate   # Linux/Mac
env\Scripts\activate      # Windows

3. Install dependencies:
pip install -r requirements.txt
Then run code once The "File.ipynb"

4. Run the Streamlit app:
streamlit run app.py