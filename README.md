# Movie Recommendation System 🎬

A Content-Based Movie Recommender System using Machine Learning. It suggests movies similar to your favorites based on genres, keywords, cast, and crew.

## 🚀 Overview

This project uses **Cosine Similarity** to recommend movies.

1. The `model.py` script processes the TMDB dataset and trains the model.
2. The `app.py` script runs a Flask web server to display recommendations.

## 🛠️ Tech Stack

- **Python:** Pandas, NumPy, Scikit-Learn
- **Web:** Flask, HTML/CSS

## ⚙️ Setup & Installation

1.  **Clone the repository:**

    ```bash
    git clone [https://github.com/aniket-dev863/AI_Project-.git](https://github.com/aniket-dev863/AI_Project-.git)
    cd AI_Project-
    ```

2.  **Install dependencies:**

    ```bash
    pip install pandas flask scikit-learn
    ```

3.  **Generate the Model:**
    _(Note: The large `similarity.pkl` file is excluded from this repo. You must generate it locally.)_
    Run the training script:

    ```bash
    python model.py
    ```

    This will create `movies.pkl` and `similarity.pkl` in your folder.

4.  **Run the Application:**

    ```bash
    python app.py
    ```

5.  **Open in Browser:**
    Go to `http://127.0.0.1:5000`

## 📂 Project Structure

- `app.py`: Main application file.
- `model.py`: Script to process data and generate similarity matrix.
- `static/` & `templates/`: Frontend assets.
- `tmdb_*.csv`: Raw datasets.
