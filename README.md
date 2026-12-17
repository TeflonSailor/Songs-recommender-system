# Songs Recommender System

A simple content/similarity-based song recommender built with [Streamlit](https://streamlit.io/). Pick a song from the list and get 5 similar song recommendations with YouTube thumbnails and direct links.

## How it works

- `songs.pkl` — a pandas DataFrame (1509 songs) containing song metadata:
  - `song_title`, `song_singers`, `song_rating`, `youtube_url`, `youtubeurlid`, `tags`, `normalized_rating`
- `final_score.pkl` — a precomputed `1509 x 1509` similarity/score matrix (NumPy array) used to rank similar songs.
- `app.py` — the Streamlit UI. For the selected song it looks up its row in the score matrix, sorts by score, and displays the top 5 matches (excluding the selected song) with their YouTube thumbnail and a "Play on YouTube" link.

## Project structure

```
.
├── app.py              # Streamlit app
├── songs.pkl           # Song metadata (pandas DataFrame)
├── final_score.pkl     # Precomputed similarity score matrix
├── .gitignore
└── README.md
```

## Requirements

- Python 3.9+
- [Streamlit](https://streamlit.io/)
- pandas
- numpy

Install dependencies:

```bash
pip install streamlit pandas numpy
```

## Run locally

```bash
streamlit run app.py
```

Then open the URL shown in the terminal (usually `http://localhost:8501`), choose a song from the dropdown, and click **Recommend**.

## Notes

- The recommender relies on the precomputed `final_score.pkl` matrix. To recommend for a different/new catalog you would need to regenerate both pickle files.
- Thumbnails are loaded from `https://img.youtube.com/vi/<youtubeid>/0.jpg`.
- `songs.pkl` and `final_score.pkl` are included in this repository so the app runs out of the box.
