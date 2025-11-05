import spotipy
from spotipy.oauth2 import SpotifyOAuth

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(scope="user-library-read"))
animalCollectiveURI = "spotify:artist:4kwxTgCKMipBKhSnEstNKj"

results = sp.artist_albums(animalCollectiveURI, album_type="album")
albums = results['items']

while results['next']:
    results = sp.next(results)
    albums.extend(results['items'])

for album in albums:
    print(album['name'])

