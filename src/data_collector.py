import spotipy
from spotipy.oauth2 import SpotifyOAuth
import ast
import json

def get_top_tracks(sp, limit=50, time_range='medium_term'):
    top_tracks_dict = sp.current_user_top_tracks(limit=limit, offset=0, time_range=time_range)
    top_tracks_list = []
    for idx, track in enumerate(top_tracks_dict['items']):
        info = {
            'name': track['name'],
            'artist': track['artists'][0]['name'],
            'track_id': track['id'],
            'artist_id': track['artists'][0]['name']
        }
        top_tracks_list.append(info)
    return top_tracks_list

def get_audio_features(sp, tracks):
    audio_features = []
    for track in tracks:
        track_features = sp.audio_features(track['track_id'])
        audio_features.append(track_features)
    return audio_features

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(scope="user-top-read"))

top_tracks = get_top_tracks(sp, limit=50, time_range='medium_term')
with open("src/test_get_top_tracks.json", 'w') as f:
    json.dump(top_tracks, f, indent=4)

audio_features = get_audio_features(sp, top_tracks)
with open("src/test_audio_features.json", "w") as f:
    json.dump(audio_features, f, indent=4)