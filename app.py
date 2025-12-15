from flask import Flask, render_template, request, jsonify
from alphabeta import minimax_alpha_beta

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/move", methods=["POST"])
def ai_move():
    piles = request.json["piles"]

    best_score = -float("inf")
    best_move = None
    best_tree = None

    for i, pile in enumerate(piles):
        for r in range(1, pile + 1):
            new_piles = piles.copy()
            new_piles[i] -= r

            score, tree = minimax_alpha_beta(
                new_piles,
                depth=0,
                alpha=-float("inf"),
                beta=float("inf"),
                is_maximizing=False
            )

            if score > best_score:
                best_score = score
                best_move = (i, r)
                best_tree = tree

    return jsonify({
        "pile": best_move[0],
        "remove": best_move[1],
        "tree": best_tree
    })


if __name__ == "__main__":
    app.run(debug=True)
