MAX_DEPTH = 4  # limit tree depth for visualization

def minimax_alpha_beta(piles, depth, alpha, beta, is_maximizing):
    node = {
        "state": piles.copy(),
        "children": [],
        "player": "MAX" if is_maximizing else "MIN",
        "pruned": False
    }

    if all(p == 0 for p in piles) or depth >= MAX_DEPTH:
        score = -1 if is_maximizing else 1
        node["score"] = score
        return score, node

    if is_maximizing:
        best = -float("inf")
        for i, pile in enumerate(piles):
            for r in range(1, pile + 1):
                new_piles = piles.copy()
                new_piles[i] -= r
                val, child = minimax_alpha_beta(new_piles, depth + 1, alpha, beta, False)
                node["children"].append(child)
                best = max(best, val)
                alpha = max(alpha, val)
                if beta <= alpha:
                    node["pruned"] = True
                    break
        node["score"] = best
        return best, node
    else:
        best = float("inf")
        for i, pile in enumerate(piles):
            for r in range(1, pile + 1):
                new_piles = piles.copy()
                new_piles[i] -= r
                val, child = minimax_alpha_beta(new_piles, depth + 1, alpha, beta, True)
                node["children"].append(child)
                best = min(best, val)
                beta = min(beta, val)
                if beta <= alpha:
                    node["pruned"] = True
                    break
        node["score"] = best
        return best, node
