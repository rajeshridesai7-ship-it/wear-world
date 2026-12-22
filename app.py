import random
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

SYMBOLS = ["🍎", "🚀", "🐼", "🎸", "🌵", "🍕", "🦊", "⚽", "🌈", "👑", "🐙", "🎲"]

# level -> (number of pairs, grid columns)
LEVELS = {
    "easy":   (6, 4),
    "medium": (8, 4),
    "hard":   (12, 6),
}


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/cards")
def cards():
    """Return a freshly shuffled deck for the chosen level."""
    level = request.args.get("level", "easy")
    pairs, cols = LEVELS.get(level, LEVELS["easy"])

    chosen = random.sample(SYMBOLS, pairs)
    deck = [{"id": i, "symbol": s} for i, s in enumerate(chosen * 2)]
    random.shuffle(deck)

    return jsonify({"level": level, "pairs": pairs, "cols": cols, "cards": deck})


if __name__ == "__main__":
    app.run(debug=True)