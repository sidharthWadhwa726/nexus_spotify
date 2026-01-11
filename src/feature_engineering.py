import numpy as np

def extract_track_features(track, audio, artist, genre_vocab):
    vec = []
    genre_vec = [1 if g in artist["genres"] else 0 for g in genre_vocab]
    vec.extend(genre_vec)
    vec.append(track["popularity"] / 100.0)
    vec.append(artist["popularity"] / 100.0)
    vec.append(track["duration_ms"] / 60000.0)

    vec.append(1.0 if track["explicit"] else 0.0)
    if audio:
        vec.extend([
            audio["energy"],
            audio["danceability"],
            audio["valence"],
            audio["tempo"] / 200.0
        ])
    else:
        vec.extend([0, 0, 0, 0])

    return np.array(vec, dtype=np.float32)
