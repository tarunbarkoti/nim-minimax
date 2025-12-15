# Minimax Algorithm – Nim Game

This project is a simple implementation of the **Minimax algorithm**
applied to the classic game of **Nim**.

I built this mainly to understand how game tree search works in
turn-based games and how theoretical ideas from game theory
translate into actual code.

---

## What is Nim?

Nim is a mathematical game of strategy where:
- There are multiple piles of objects
- Players take turns removing objects from a single pile
- The player who removes the last object wins

Despite its simple rules, Nim is a great example of a game with
clear winning and losing states.

---

## How Minimax is Used Here

- The AI assumes the human player plays optimally
- Each game state is assigned a utility value:
  - +1 → winning position
  - -1 → losing position
- The AI searches the game tree recursively to decide the best move
---

## Alpha–Beta Pruning

After implementing the basic Minimax algorithm, I added
alpha–beta pruning to reduce the number of states explored.

The idea is simple:
- `alpha` stores the best value the maximizing player can guarantee
- `beta` stores the best value the minimizing player can guarantee
- When `beta <= alpha`, further exploration of that branch is unnecessary

This significantly improves performance for larger pile sizes,
while still producing the same optimal moves as plain Minimax.

# Depth is kept for future extensions (visualization / cutoffs)

## Tech Stack

- Python
- Flask
- HTML / CSS / JavaScript
- Jinja2 templates

---

## How to Run

```bash
pip install -r requirements.txt
python app.py
