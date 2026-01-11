import sys
import os
import streamlit as st
import json

# Ensure project root is on sys.path like CLI
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.spotify_client import SpotifyClient
from src.recommender import recommend


@st.cache_data(show_spinner=False)
def get_recommendations(playlist_url: str):
    sp = SpotifyClient()
    tracks = sp.get_playlist_tracks(playlist_url)
    recs = recommend(sp, tracks)
    return recs


def main():
    st.set_page_config(page_title="Nexus Spotify Recommender", layout="centered")
    st.title("Nexus — Playlist Recommender")

    st.markdown("Enter a Spotify playlist URL and press **Recommend** to get similar tracks.")

    playlist_url = st.text_input("Playlist URL", value="")

    if st.button("Recommend"):
        if not playlist_url:
            st.warning("Please enter a playlist URL.")
            return

        with st.spinner("Fetching playlist and computing recommendations..."):
            try:
                recs = get_recommendations(playlist_url)
            except Exception as e:
                st.error(f"Error while getting recommendations: {e}")
                return

        if not recs:
            st.info("No recommendations found.")
            return

        st.success(f"Top {len(recs)} recommendations")

        for i, r in enumerate(recs, start=1):
            with st.expander(f"{i}. {r['track_id']} — score {r['score']}"):
                st.write(r.get("explanation", ""))
                st.json(r)

    st.markdown("---")
    st.markdown("Tip: Use a public playlist URL like `https://open.spotify.com/playlist/...`")


if __name__ == "__main__":
    main()
