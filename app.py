from flask import Flask, request, redirect, jsonify
import sqlite3
import random
import string

app = Flask(__name__)

# Create database
conn = sqlite3.connect('database.db')
cursor = conn.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS urls(
id INTEGER PRIMARY KEY AUTOINCREMENT,
original_url TEXT,
short_code TEXT UNIQUE,
clicks INTEGER DEFAULT 0
)
''')
conn.commit()
conn.close()


# Generate random code
def generate_code():
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for i in range(6))


# Shorten URL
@app.route('/shorten', methods=['POST'])
def shorten_url():

    data = request.json
    original_url = data['url']
    custom_code = data.get('custom')

    short_code = custom_code if custom_code else generate_code()

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    # Check if custom already exists
    cursor.execute("SELECT * FROM urls WHERE short_code=?", (short_code,))
    if cursor.fetchone():
        conn.close()
        return jsonify({"error": "Short code already exists"})

    cursor.execute("INSERT INTO urls(original_url, short_code) VALUES (?,?)",
                   (original_url, short_code))

    conn.commit()
    conn.close()

    short_url = f"http://127.0.0.1:5000/{short_code}"

    return jsonify({"short_url": short_url})


# Redirect + count clicks
@app.route('/<code>')
def redirect_url(code):

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT original_url FROM urls WHERE short_code=?", (code,))
    result = cursor.fetchone()

    if result:
        # Increase click count
        cursor.execute("UPDATE urls SET clicks = clicks + 1 WHERE short_code=?", (code,))
        conn.commit()
        conn.close()
        return redirect(result[0])
    else:
        conn.close()
        return "URL not found"


# Stats API
@app.route('/stats/<code>')
def stats(code):

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT original_url, clicks FROM urls WHERE short_code=?", (code,))
    result = cursor.fetchone()

    conn.close()

    if result:
        return jsonify({
            "url": result[0],
            "clicks": result[1]
        })
    else:
        return "Not found"


if __name__ == "__main__":
    app.run(debug=True)