import logging
logging.getLogger("spotipy").setLevel(logging.CRITICAL)
import re
import os
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials


# Load environment variables from .env if present
load_dotenv()


class SpotifyClient:
    def __init__(self):
        client_id = os.getenv("SPOTIPY_CLIENT_ID")
        client_secret = os.getenv("SPOTIPY_CLIENT_SECRET")

        if not client_id or not client_secret:
            raise EnvironmentError(
                "Spotify credentials not found. Please set SPOTIPY_CLIENT_ID and SPOTIPY_CLIENT_SECRET in your environment or .env file."
            )

        self.sp = spotipy.Spotify(
            auth_manager=SpotifyClientCredentials(
                client_id=client_id,
                client_secret=client_secret
            )
        )


    def get_playlist_tracks(self, playlist_url):
        match = re.search(r"playlist/([a-zA-Z0-9]+)", playlist_url)
        if not match:
            raise ValueError("Invalid Spotify playlist URL")

        playlist_id = match.group(1)
        print("USING PLAYLIST ID:", playlist_id)

        tracks = []
        results = self.sp.playlist_items(
            playlist_id,
            additional_types=["track"],
            limit=100,
            market="US"
        )

        while results:
            for item in results["items"]:
                if item["track"]:
                    tracks.append(item["track"])
            results = self.sp.next(results) if results["next"] else None

        return tracks
    def get_audio_features(self, track_ids):
        try:
            return self.sp.audio_features(track_ids)
        except Exception:
            return [None for _ in track_ids]


    def get_artist(self, artist_id):
        return self.sp.artist(artist_id)
