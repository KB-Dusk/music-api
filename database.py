import sqlite3

class Database:
    def __init__(self, db_path='music.db'):
        # stores the path but doesn't open a connection yet
        self.db_path = db_path
        self._create_tables()

    def _get_connection(self):
        # creates a new connection each time it's called
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _create_tables(self):
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS artists (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                genre TEXT NOT NULL
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS albums (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                artist_id INTEGER NOT NULL,
                release_year INTEGER NOT NULL,
                FOREIGN KEY (artist_id) REFERENCES artists (id)
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS songs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                artist_id INTEGER NOT NULL,
                album_id INTEGER,
                duration_seconds INTEGER NOT NULL,
                FOREIGN KEY (artist_id) REFERENCES artists (id),
                FOREIGN KEY (album_id) REFERENCES albums (id)
            )
        ''')
        conn.commit()
        conn.close()

    # --- ARTIST METHODS ---

    def get_all_artists(self):
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM artists')
        result = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return result

    def get_artist(self, artist_id):
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM artists WHERE id = ?', (artist_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None

    def add_artist(self, name, genre):
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO artists (name, genre) VALUES (?, ?)',
            (name, genre)
        )
        conn.commit()
        artist_id = cursor.lastrowid
        conn.close()
        return artist_id

    # --- ALBUM METHODS ---

    def get_all_albums(self):
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT albums.*, artists.name as artist_name
            FROM albums
            JOIN artists ON albums.artist_id = artists.id
        ''')
        result = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return result

    def add_album(self, title, artist_id, release_year):
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO albums (title, artist_id, release_year) VALUES (?, ?, ?)',
            (title, artist_id, release_year)
        )
        conn.commit()
        album_id = cursor.lastrowid
        conn.close()
        return album_id

    # --- SONG METHODS ---

    def get_all_songs(self):
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT songs.*, artists.name as artist_name, albums.title as album_title
            FROM songs
            JOIN artists ON songs.artist_id = artists.id
            LEFT JOIN albums ON songs.album_id = albums.id
        ''')
        result = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return result

    def add_song(self, title, artist_id, album_id, duration_seconds):
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO songs (title, artist_id, album_id, duration_seconds) VALUES (?, ?, ?, ?)',
            (title, artist_id, album_id, duration_seconds)
        )
        conn.commit()
        song_id = cursor.lastrowid
        conn.close()
        return song_id