import numpy as np

def make_scenario(rng, n=20, fog=8):
    # Node 0 is local, 1..fog are fog, fog+1 is cloud.
    capacity = np.r_[2.0, rng.uniform(2, 8, fog), 20.0]
    security = np.r_[0.8, rng.uniform(0.4, 0.95, fog), 0.95]
    return dict(capacity=capacity, security=security,
                demand=rng.uniform(0.5, 4, n),
                sensitivity=rng.choice([0.2, 0.6, 1.0], n, p=[0.5, 0.3, 0.2]))

def evaluate(chrom, scenario):
    x, y, z = chrom
    cap = scenario['capacity'][x]
    sec = scenario['security'][x]
    latency = scenario['demand'] / (cap * y) + (x != 0) * 0.08 + 0.03*z
    energy = scenario['demand'] * (0.3 + 0.08*cap*y) + (x != 0)*0.1
    risk = scenario['sensitivity'] * (1-sec) * (1-z)
    return np.array([latency.mean(), energy.mean(), risk.mean()])
