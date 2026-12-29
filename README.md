# RAP-MOGA simulation starter

**Status: illustrative prototype, not a verified reproduction of the paper.**
The original source and full mathematical specification were not available to this implementation. The model, parameters and baselines below are provisional. Do not report these outputs as the paper's experimental results.

## Run
Python 3.10+:
```
pip install -r requirements.txt
python main.py --seed 42 --out results
```
Outputs: `results/summary.csv` and `results/pareto.png`. A single seeded run is provided, not the 30 independent runs described in the manuscript.

## Model assumptions
20 tasks, 8 fog nodes, one cloud, plus one local execution option. Tasks have synthetic demand and sensitivity. Chromosome X selects an execution node, Y is a resource fraction, Z is an encryption strength. Objectives (minimize): mean estimated latency, mean energy proxy, mean risk. These are simplified proxies, not calibrated physical measurements. Risk is sensitivity * (1-security) * (1-encryption); forecast is a simple mean-reverting estimate. Risk-aware crowding and mutation are illustrative. Capacity constraints, queues, task arrivals, deadline misses and full baselines are NOT modeled. The implementation uses nondominated sorting and a simple risk-aware evolutionary loop; it is not a validated implementation of RAP-MOGA.

## Before publication
Reconcile all equations and encoding with the manuscript; implement constraints, arrival/degradation model and baselines; validate against tests and run independent experiments with documented seeds. Replace sample results and document normalization and HV reference point. No license is included; choose one before public release. Upload only code and data you have rights to share.

