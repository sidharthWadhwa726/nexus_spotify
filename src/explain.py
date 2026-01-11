def explain_track(track, common_genres):
    artist = track["artists"][0]["name"]
    return f"Matches dominant genres {common_genres}. Artist {artist} fits your playlist vibe."
