# Movie Recommender System 🎬

A content-based Movie Recommender System built using Machine Learning and Natural Language Processing (NLP). The system recommends movies similar to a selected movie based on genres, keywords, cast, crew, and overview tags.

---

# 🚀 Live Demo

👉 Add your deployed Streamlit link here after deployment

```text
https://your-app-name.streamlit.app
```

---

# 📌 Features

* Content-based movie recommendations
* Recommends top 5 similar movies
* NLP-based text vectorization
* Cosine similarity for recommendation generation
* Interactive Streamlit web application
* Fast and lightweight recommendation system

---

# 🧠 How It Works

The recommendation system works using a **Content-Based Filtering** approach.

## Workflow

1. Movie datasets are collected from TMDB
2. Important features are extracted:
   * Genres
   * Keywords
   * Cast
   * Crew
   * Overview
3. All features are combined into a single `tags` column
4. Text preprocessing is performed:
   * Lowercasing
   * Tokenization
   * Stemming
   * Removing spaces
5. Tags are converted into vectors using **Bag of Words**
6. Cosine similarity is calculated between movie vectors
7. Top similar movies are recommended

---

# 🛠️ Tech Stack

## Languages & Libraries

* Python
* Pandas
* NumPy
* Scikit-learn
* NLTK
* Streamlit

## Machine Learning Concepts

* NLP
* Text Vectorization
* Bag of Words
* Cosine Similarity
* Stemming

---

# 📂 Project Structure

```bash
Movie-Recommender-System/
│
├── app.py
├── Movie Recommender System.ipynb
├── movies.pkl
├── tmdb_5000_movies.csv
├── tmdb_5000_credits.csv
├── requirements.txt
├── .gitignore
└── README.md
```

---

# ⚠️ Important Note

The `similarity.pkl` file is not included in the repository because it exceeds GitHub's file size limit.

To generate it, run the notebook:
```Movie Recommender System.ipynb```

This will generate:
* `movies.pkl`
* `similarity.pkl`

required for running the Streamlit application.

---

# 📊 Dataset

Dataset used:

* TMDB 5000 Movie Dataset

Files:

* `tmdb_5000_movies.csv`
* `tmdb_5000_credits.csv`

---

# ⚙️ Installation & Setup

## 1. Clone the Repository

```bash
git clone https://github.com/your-username/movie-recommender-system.git
```

## 2. Navigate to the Project Folder

```bash
cd movie-recommender-system
```

## 3. Create Virtual Environment

```bash
python -m venv .venv
```

## 4. Activate Virtual Environment

```bash
source .venv/bin/activate
```

## 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## 6. Run the Streamlit App

```bash
streamlit run app.py
```

---

# 💡 Example Recommendation

## Input

```text
Batman Begins
```

## Recommended Movies

* The Dark Knight
* Batman
* Batman Returns
* The Dark Knight Rises
* Batman Forever

---

# 📸 Screenshots

Add screenshots of your application here after deployment.

Example:

```text
screenshots/homepage.png
```

---

# 🔮 Future Improvements

* Add movie posters
* Add movie ratings and genres
* Improve UI/UX design
* Deployment

---

# 👨‍💻 Author

#### Ayush Anand