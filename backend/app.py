from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
import feedparser
from gtts import gTTS

app = Flask(__name__)
CORS(app)

RSS_URL = "http://feeds.bbci.co.uk/news/rss.xml"

@app.route("/news", methods=["GET"])
def get_news():
    category = request.args.get("category", "general")

    rss_feeds = {
        "general": "http://feeds.bbci.co.uk/news/rss.xml",
        "technology": "http://feeds.bbci.co.uk/news/technology/rss.xml",
        "sports": "http://feeds.bbci.co.uk/sport/rss.xml"
    }

    feed_url = rss_feeds.get(category, rss_feeds["general"])

    feed = feedparser.parse(feed_url)

    articles = []
    for entry in feed.entries[:6]:
        articles.append({
            "title": entry.title,
            "summary": entry.summary
        })

    return jsonify(articles)

@app.route("/speak", methods=["POST"])
def speak():
    text = request.json.get("text")

    tts = gTTS(text=text, lang='en')

    file_path = "speech.mp3"
    tts.save(file_path)

    return send_file(file_path, mimetype="audio/mpeg")

if __name__ == "__main__":
    import os

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
