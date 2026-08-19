from flask import Flask, request, jsonify
from database import Database
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
db = Database()

# --- ARTISTS ---

@app.route('/artists', methods=['GET'])
def get_artists():
    # returns all artists as JSON
    artists = db.get_all_artists()
    return jsonify(artists), 200

@app.route('/artists/<int:artist_id>', methods=['GET'])
def get_artist(artist_id):
    # returns one artist by id, 404 if not found
    artist = db.get_artist(artist_id)
    if not artist:
        return jsonify({'error': 'Artist not found'}), 404
    return jsonify(artist), 200

@app.route('/artists', methods=['POST'])
def add_artist():
    # reads JSON from request body and adds a new artist
    data = request.get_json()
    if not data or 'name' not in data or 'genre' not in data:
        return jsonify({'error': 'name and genre are required'}), 400
    artist_id = db.add_artist(data['name'], data['genre'])
    return jsonify({'message': 'Artist added', 'id': artist_id}), 201

# --- ALBUMS ---

@app.route('/albums', methods=['GET'])
def get_albums():
    # returns all albums as JSON
    albums = db.get_all_albums()
    return jsonify(albums), 200

@app.route('/albums', methods=['POST'])
def add_album():
    # reads JSON from request body and adds a new album
    data = request.get_json()
    if not data or 'title' not in data or 'artist_id' not in data or 'release_year' not in data:
        return jsonify({'error': 'title, artist_id and release_year are required'}), 400
    album_id = db.add_album(data['title'], data['artist_id'], data['release_year'])
    return jsonify({'message': 'Album added', 'id': album_id}), 201

# --- SONGS ---

@app.route('/songs', methods=['GET'])
def get_songs():
    # returns all songs as JSON
    songs = db.get_all_songs()
    return jsonify(songs), 200

@app.route('/songs', methods=['POST'])
def add_song():
    # reads JSON from request body and adds a new song
    data = request.get_json()
    if not data or 'title' not in data or 'artist_id' not in data or 'duration_seconds' not in data:
        return jsonify({'error': 'title, artist_id and duration_seconds are required'}), 400
    song_id = db.add_song(
        data['title'],
        data['artist_id'],
        data.get('album_id'),
        data['duration_seconds']
    )
    return jsonify({'message': 'Song added', 'id': song_id}), 201

# --- RUN ---

if __name__ == '__main__':
    app.run(debug=True)