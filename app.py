from flask import Flask, request, redirect
import os
app = Flask(__name__)

# Meme database - you can add more
memes = [
    {"url": "https://i.imgflip.com/65efzo.jpg", "cap": "When you code with 3% battery 🔋"},
    {"url": "https://i.imgflip.com/1bgw.jpg", "cap": "Jinja Dev Life 🇺🇬"},
    {"url": "https://i.imgflip.com/26am.jpg", "cap": "Me: I will sleep early / Also me at 3AM coding"},
    {"url": "https://i.imgflip.com/1ur9b0.jpg", "cap": "Daxy1 Website is LIVE!"},
    {"url": "https://i.imgflip.com/2fm6x.jpg", "cap": "Uganda to the world!"},
    {"url": "https://i.imgflip.com/1otk96.jpg", "cap": "When Render finally deploys 😭🙏"},
]

HTML_HEAD = """
<html><head><title>Daxy1 Meme Hub 🔥</title><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
body{background:#0f0f0f;color:#fff;font-family:sans-serif;margin:0;padding:10px;text-align:center}
h1{color:#00ff88} 
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:15px;padding:15px}
.card{background:#1e1e1e;border-radius:15px;overflow:hidden;padding-bottom:10px}
.card img{width:100%;height:250px;object-fit:cover}
.btn{background:#00ff88;color:#000;padding:12px 25px;border-radius:25px;text-decoration:none;font-weight:bold;display:inline-block;margin:10px}
input,textarea{width:90%;padding:10px;margin:5px;border-radius:8px;border:none}
</style></head><body>
<h1>🔥 Daxy1 Meme Hub 🔥</h1><p>Uganda Dev 🇺🇬 | Jinja</p>
<a class="btn" href="/add">+ Add Your Meme</a>
<a class="btn" style="background:#333;color:#fff" href="/">Refresh</a>
<div class="grid">
"""

HTML_FOOT = """</div>
<p style="margin:30px">Share this site: <b>daxy1-website.onrender.com</b><br>Built by Daxy1</p>
</body></html>"""

@app.route('/')
def home():
    cards = ""
    for m in reversed(memes):
        cards += f"""<div class="card"><img src="{m['url']}" loading="lazy">
        <p>{m['cap']}</p>
        <a href="https://wa.me/?text=Check this meme from Daxy1 Meme Hub: {m['url']}" style="color:#25D366">Share on WhatsApp</a>
        </div>"""
    return HTML_HEAD + cards + HTML_FOOT

@app.route('/add', methods=['GET','POST'])
def add():
    if request.method == 'POST':
        url = request.form.get('url')
        cap = request.form.get('cap')
        if url:
            memes.append({"url": url, "cap": cap or "Daxy1 Meme 😂"})
        return redirect('/')
    return """
    <html><head><meta name="viewport" content="width=device-width,initial-scale=1">
    <style>body{background:#111;color:#fff;text-align:center;font-family:sans-serif;padding:20px}
    input,textarea{width:95%;padding:12px;margin:10px 0;border-radius:8px;border:none}
    .btn{background:#00ff88;color:#000;padding:12px 30px;border:none;border-radius:25px;font-weight:bold}
    </style></head><body>
    <h1>Add Your Meme 🔥</h1>
    <form method="POST">
    <input name="url" placeholder="Paste Image Link (https://...jpg)" required><br>
    <textarea name="cap" placeholder="Caption - e.g. Ugandan meme 😂"></textarea><br>
    <button class="btn" type="submit">Post Meme</button>
    </form>
    <br><a href="/" style="color:#00ff88">Back to Home</a>
    <p style="margin-top:20px;color:#888">Tip: Upload your meme to imgbb.com first, then paste link here!</p>
    </body></html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
