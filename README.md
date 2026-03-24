# Movie Recommender

A content-free **collaborative filtering** demo that suggests movies similar to a title you choose. It uses **cosine similarity** between movies based on how users rated them, exposed through a small **Streamlit** web UI.

---

## Overview

| | |
|---|---|
| **Approach** | Item–item collaborative filtering (movies compared by rating vectors across users) |
| **Similarity** | Cosine similarity (`scikit-learn`) on a user–movie rating matrix |
| **Interface** | Streamlit (`selectbox` + recommendations list) |

Ratings and movie metadata are expected in CSV form compatible with the [MovieLens](https://grouplens.org/datasets/movielens/) layout (`movieId`, `userId`, `rating`, plus `title` and related fields in `movies.csv`).

---

## Features

- Loads `ratings.csv` and `movies.csv`, merges them, then **filters** to a tractable subset (first chunk of ratings, popular movies, active users—see `model.py`).
- Builds a **dense** user–movie matrix for that subset, computes **movie–movie cosine similarity**, and returns the top similar titles (excluding the query).
- **Streamlit** app to pick a movie and display recommended titles.

---

## Requirements

- **Python** 3.10+ (3.12 is used in development)
- **Data**: place `movies.csv` and `ratings.csv` under `data/` at the project root.

Install dependencies (example):

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

---

## Dataset setup (for GitHub clones)

Large dataset files are intentionally **not versioned** in this repository (to stay within GitHub file-size limits).  
After cloning, download a MovieLens dataset and place the CSVs under `data/`.

### Option A: Use your existing local files

Expected files:

```text
data/movies.csv
data/ratings.csv
```

### Option B: Download from GroupLens

1. Download a MovieLens dataset from [GroupLens Datasets](https://grouplens.org/datasets/movielens/).
2. Extract the archive.
3. Copy `movies.csv` and `ratings.csv` into this project’s `data/` directory.

Example:

```bash
mkdir -p data
cp /path/to/ml-*/movies.csv data/movies.csv
cp /path/to/ml-*/ratings.csv data/ratings.csv
```

---

## Usage

From the project directory, with the virtual environment activated:

```bash
streamlit run model.py
```

The app opens in your browser. Choose a movie from the dropdown and click the button to see recommendations.

---

## Project layout

```
recommendations/
├── README.md
├── model.py          # Data load, filtering, similarity, Streamlit UI
└── data/
    ├── movies.csv
    └── ratings.csv
```

---

## Implementation notes

- **Subset only**: The script intentionally uses a **sample** of ratings and popularity filters so the pivot and similarity matrix fit in memory. Running the **full** MovieLens rating file without similar safeguards can require **large RAM** or a **sparse** matrix workflow instead.
- **Duplicate titles**: If several `movieId`s share the same `title`, column names in the pivot can collide; the dataset is assumed to behave sensibly for the demo.

---

## License

This repository is for learning and demonstration. MovieLens data is subject to the [GroupLens terms](https://grouplens.org/datasets/movielens/) for the dataset you use.
