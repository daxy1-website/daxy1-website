from flask import Flask
app = Flask(__name__)
@app.route('/')
def home():
    return "<h1>Daxy1 Website LIVE! Uganda Dev 🇺🇬</h1><p>Built in Kampala!</p>"
if __name__ == '__main__':
    app.run()
