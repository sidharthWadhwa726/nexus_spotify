# VibeCheck Recs

Spotify playlist recommendation system for NEXUS ML Hackathon.

## Run
1. Create and enable the virtual Environment.

2. Create a `.env` file: copy `.env.example` to `.env` and fill in your Spotify credentials and other keys.

3. install dependencies: `pip install -r requirements.txt`

4. Run the app:
    - Streamlit app: `streamlit run streamlit_app.py`
    - CLI: `python cli.py --playlist_url <spotify_playlist_url>`
