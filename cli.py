import sys
import os
import argparse
import json

# Add project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.spotify_client import SpotifyClient
from src.recommender import recommend


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--playlist_url")
    args = parser.parse_args()

    sp = SpotifyClient()
    if (args.playlist_url): playlist_tracks = sp.get_playlist_tracks(args.playlist_url)
    else:
        args.playlist_url = str(input("Enter Playlist URL:"))
        playlist_tracks = sp.get_playlist_tracks(args.playlist_url)

    recs = recommend(sp, playlist_tracks)

    print(json.dumps({
        "playlist": args.playlist_url,
        "recommendations": recs
    }, indent=2))


if __name__ == "__main__":
    main()
# model.save("/src")