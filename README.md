# Music API

A REST API built with Python and Flask that serves music data including artists, albums and songs. Uses SQLite for persistent storage. Built as part of a freelance portfolio.

## Endpoints

### Artists
| Method | Endpoint | Description |
|---|---|---|
| GET | /artists | Returns all artists |
| GET | /artists/<id> | Returns one artist by ID |
| POST | /artists | Adds a new artist |

### Albums
| Method | Endpoint | Description |
|---|---|---|
| GET | /albums | Returns all albums with artist name |
| POST | /albums | Adds a new album |

### Songs
| Method | Endpoint | Description |
|---|---|---|
| GET | /songs | Returns all songs with artist and album |
| POST | /songs | Adds a new song |

## Tech Stack
- Python 3.11
- Flask
- SQLite3
- python-dotenv

## Setup

1. Clone the repository:
   git clone https://github.com/KB-Dusk/music-api.git

2. Navigate into the folder:
   cd music-api

3. Create and activate a virtual environment:
   python3 -m venv venv
   source venv/bin/activate

4. Install dependencies:
   pip install flask python-dotenv

5. Run the API:
   python3 app.py

6. API will be available at:
   http://127.0.0.1:5000

## Example Requests

Add an artist:
curl -X POST http://127.0.0.1:5000/artists \
-H "Content-Type: application/json" \
-d '{"name": "Kendrick Lamar", "genre": "Hip Hop"}'

Get all artists:
curl http://127.0.0.1:5000/artists

Add a song:
curl -X POST http://127.0.0.1:5000/songs \
-H "Content-Type: application/json" \
-d '{"title": "N95", "artist_id": 1, "album_id": 1, "duration_seconds": 213}'

## Notes
- The .env file is excluded from version control
- Database file (music.db) is excluded from version control
- Use curl or Postman Desktop Agent to test POST endpoints