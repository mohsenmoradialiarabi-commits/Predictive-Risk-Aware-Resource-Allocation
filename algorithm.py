import numpy as np
from model import evaluate

def fronts(scores):
    n = len(scores)
    dominates = (scores[:, None, :] <= scores[None, :, :]).all(axis=2) & (scores[:, None, :] < scores[None, :, :]).any(axis=2)
    remaining = np.ones(n, dtype=bool)
    result = []
    while remaining.any():
        ids = np.flatnonzero(remaining & ~dominates[remaining].any(axis=0))
        result.append(ids)
        remaining[ids] = False
    return result

def crowding(scores):
    n, m = scores.shape
    d = np.zeros(n)
    if n <= 2:
        return np.full(n, np.inf)
    for j in range(m):
        order = np.argsort(scores[:, j])
        span = scores[order[-1], j] - scores[order[0], j]
        if span == 0:
            continue
        d[order[[0, -1]]] = np.inf
        d[order[1:-1]] += (scores[order[2:], j]-scores[order[:-2], j])/span
    return d

def rank_distance(scores):
    rank = np.zeros(len(scores), dtype=int)
    distance = np.zeros(len(scores))
    for r, ids in enumerate(fronts(scores)):
        rank[ids] = r
        distance[ids] = crowding(scores[ids])
    return rank, distance

def run(scenario, rng, population=100, generations=200):
    n = len(scenario['demand'])
    nodes = len(scenario['capacity'])
    pop = [(rng.integers(nodes, size=n), rng.uniform(.1, 1, n), rng.choice([.2,.6,.9], n)) for _ in range(population)]
    scores = np.array([evaluate(c, scenario) for c in pop])
    for _ in range(generations):
        rank, dist = rank_distance(scores)
        # Risk-aware tie breaker: prefer lower risk at equal rank.
        def tournament():
            a,b = rng.integers(len(pop), size=2)
            return min((a,b), key=lambda i: (rank[i], -dist[i], scores[i,2]))
        children = []
        for _ in range(population):
            a,b = pop[tournament()], pop[tournament()]
            child = [v.copy() for v in a]
            if rng.random() < .9:
                mask = rng.random(n) < .5
                for j in range(3):
                    child[j][mask] = b[j][mask]
            # Illustrative risk-guided mutation; not the paper's verified operator.
            risk = scenario['sensitivity']*(1-scenario['security'][child[0]])*(1-child[2])
            for i in np.flatnonzero(rng.random(n) < np.minimum(1, (1+4*risk)/n)):
                child[0][i] = rng.integers(nodes)
                child[1][i] = rng.uniform(.1, 1)
                child[2][i] = rng.choice([.2,.6,.9])
            children.append(tuple(child))
        combined = pop + children
        vals = np.vstack([scores, [evaluate(c, scenario) for c in children]])
        rank, dist = rank_distance(vals)
        keep = sorted(range(len(combined)), key=lambda i: (rank[i], -dist[i], vals[i,2]))[:population]
        pop = [combined[i] for i in keep]
        scores = vals[keep]
    ids = fronts(scores)[0]
    return [pop[i] for i in ids], scores[ids]
