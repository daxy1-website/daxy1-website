from flask import Flask
import os
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html><head><title>Daxy1 Meme Hub 🔥</title>
    <style>body{background:#111;color:#fff;text-align:center;font-family:sans-serif}
    h1{color:#00ff88;font-size:40px}
    .card{background:#222;padding:20px;margin:20px;border-radius:15px}
    a{color:#00ff88;text-decoration:none;font-size:20px}
    </style></head><body>
    <h1>🔥 Daxy1 Website LIVE! 🔥</h1>
    <h2>Uganda Dev 🇺🇬</h2>
    <div class='card'><h2>Welcome to Meme Hub!</h2>
    <p>Your site is working on Render!</p>
    <a href='/memes'>View Memes</a></div>
    <p>Built by Daxy1 | Jinja, Uganda</p>
    </body></html>
    """

@app.route('/memes')
def memes():
    return "<h1 style='text-align:center'>Meme Zone Coming Soon 😂<h1><a href='/'>Back Home</a>"

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
