def generate_candidates(sp, playlist_tracks, limit=300):
    artists = set()
    for t in playlist_tracks:
        artists.add(t["artists"][0]["id"])

    candidates = []
    seen = set()
    for artist_id in list(artists)[:5]:
        top_tracks = sp.sp.artist_top_tracks(artist_id)["tracks"]
        for t in top_tracks:
            if t["id"] in seen:
                continue
            seen.add(t["id"])
            candidates.append(t)
            if len(candidates) >= limit:
                return candidates

    return candidates
