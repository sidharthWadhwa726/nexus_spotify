import time
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from .feature_engineering import extract_track_features
from .embedding import compute_playlist_embedding
from .candidate_generator import generate_candidates
from .explain import explain_track


def _chunks(lst, n):
    for i in range(0, len(lst), n):
        yield lst[i:i + n]


def recommend(sp, playlist_tracks):
    start = time.perf_counter()

    artist_cache = {}
    playlist_artist_ids = {t["artists"][0]["id"] for t in playlist_tracks}
    for aid in playlist_artist_ids:
        artist_cache[aid] = sp.get_artist(aid)


    genre_vocab = set()
    for art in artist_cache.values():
        genre_vocab.update(art.get("genres", []))
    genre_vocab = list(genre_vocab)

    track_vectors = []
    weights = []
    playlist_ids = [t["id"] for t in playlist_tracks]
    playlist_audio_map = {}
    for chunk in _chunks(playlist_ids, 100):
        audios = sp.get_audio_features(chunk)
        for tid, audio in zip(chunk, audios):
            playlist_audio_map[tid] = audio

    for t in playlist_tracks:
        aid = t["artists"][0]["id"]
        artist = artist_cache.get(aid) or sp.get_artist(aid)
        artist_cache[aid] = artist
        audio = playlist_audio_map.get(t["id"])
        vec = extract_track_features(t, audio, artist, genre_vocab)
        track_vectors.append(vec)
        weights.append(t.get("popularity", 0) + 1)

    playlist_vec = compute_playlist_embedding(track_vectors, weights)
    mid = time.perf_counter()
    print(f"Built playlist embedding in {mid - start:.2f}s")

    candidates = generate_candidates(sp, playlist_tracks)
    candidate_ids = [c["id"] for c in candidates]

    candidate_audio_map = {}
    for chunk in _chunks(candidate_ids, 100):
        audios = sp.get_audio_features(chunk)
        for tid, audio in zip(chunk, audios):
            candidate_audio_map[tid] = audio

    for c in candidates:
        aid = c["artists"][0]["id"]
        if aid not in artist_cache:
            artist_cache[aid] = sp.get_artist(aid)

    scored = []
    for c in candidates:
        audio = candidate_audio_map.get(c["id"])
        artist = artist_cache[c["artists"][0]["id"]]
        vec = extract_track_features(c, audio, artist, genre_vocab)
        score = cosine_similarity([playlist_vec], [vec])[0][0]
        scored.append((c, score))

    scored.sort(key=lambda x: x[1], reverse=True)

    output = []
    for track,score in scored[:10]:
        output.append({
            "track_id": track["id"],
            "score": round(float(score),4),
            "explanation": explain_track(track, genre_vocab[:3])
        })

    end = time.perf_counter()
    print(f"Candidate scoring + total time: {end - mid:.2f}s, {end - start:.2f}s total")

    return output       