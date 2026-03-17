# URL Shortener (Flask)

A simple URL shortener built using Flask and SQLite.

## Features
- Shorten long URLs
- Custom short URLs (e.g., /lucky)
- Redirect to original URL
- Click tracking
- Stats API

## Tech Stack
- Python
- Flask
- SQLite

## How to Run

1. Install Flask
pip install flask

2. Run the server
python app.py

3. Open in browser
http://127.0.0.1:5000

## API Endpoints

### Shorten URL
POST /shorten

Example:
{
"url": "https://www.google.com",
"custom": "lucky"
}

### Redirect
GET /<short_code>

### Stats
GET /stats/<short_code>

## Example

Short URL:
http://127.0.0.1:5000/lucky

Stats:
http://127.0.0.1:5000/stats/lucky