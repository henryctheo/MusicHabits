import spotipy
from spotipy.oauth2 import SpotifyOAuth

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(scope="user-top-read"))
animalCollectiveURI = "spotify:artist:4kwxTgCKMipBKhSnEstNKj"

results = sp.artist_albums(animalCollectiveURI, album_type="album")
albums = results['items']

while results['next']:
    results = sp.next(results)
    albums.extend(results['items'])

for album in albums:
    print(album['name'])

topTracks = sp.current_user_top_tracks(limit=50, offset=0, time_range='long_term')
for idx, track in enumerate(topTracks['items']):
    print(f"{idx + 1}. {track['name']} - {track['artists'][0]['name']}")
