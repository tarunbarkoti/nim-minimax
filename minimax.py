def minimax(piles, is_maximizing):
    if all(p == 0 for p in piles):
        return -1 if is_maximizing else 1

    if is_maximizing:
        best = -float("inf")
        for i, pile in enumerate(piles):
            for r in range(1, pile + 1):
                new_piles = piles.copy()
                new_piles[i] -= r
                score = minimax(new_piles, False)
                best = max(best, score)
        return best
    else:
        best = float("inf")
        for i, pile in enumerate(piles):
            for r in range(1, pile + 1):
                new_piles = piles.copy()
                new_piles[i] -= r
                score = minimax(new_piles, True)
                best = min(best, score)
        return best
