class NimGame:
    def __init__(self, piles):
        self.piles = piles

    def is_terminal(self):
        return all(p == 0 for p in self.piles)

    def get_moves(self):
        moves = []
        for i, pile in enumerate(self.piles):
            for remove in range(1, pile + 1):
                new_piles = self.piles.copy()
                new_piles[i] -= remove
                moves.append((i, remove, new_piles))
        return moves
