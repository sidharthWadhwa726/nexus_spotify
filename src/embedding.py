import numpy as np

def compute_playlist_embedding(track_vectors, weights):
    
    track_vectors = np.array(track_vectors)
    weights = np.array(weights).reshape(-1, 1)

    if np.sum(weights) == 0:
        return np.mean(track_vectors, axis=0)

    return np.sum(track_vectors * weights, axis=0) / np.sum(weights)
