from flask import Flask
from redis import Redis

app = Flask(__name__)
redis = Redis(host='redis', port=6379)

@app.route('/')
def hello():
    count = redis.incr('hits')
    return f'<h1>Laporan Praktikum 4</h1><p>Halo! Halaman ini sudah dilihat {count} kali.</p>'

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)