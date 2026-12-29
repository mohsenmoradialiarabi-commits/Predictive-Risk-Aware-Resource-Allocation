import argparse
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from model import make_scenario
from algorithm import run

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--seed', type=int, default=42)
    p.add_argument('--out', default='results')
    args = p.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(args.seed)
    scenario = make_scenario(rng)
    _, scores = run(scenario, rng)
    np.savetxt(out/'summary.csv', scores, delimiter=',', header='latency_proxy,energy_proxy,risk', comments='')
    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection='3d')
    ax.scatter(scores[:,0], scores[:,1], scores[:,2])
    ax.set_xlabel('Latency proxy')
    ax.set_ylabel('Energy proxy')
    ax.set_zlabel('Risk')
    ax.set_title('Illustrative nondominated solutions')
    fig.tight_layout()
    fig.savefig(out/'pareto.png', dpi=200)
    plt.close(fig)
    print('Saved illustrative results to', out)

if __name__ == '__main__':
    main()
