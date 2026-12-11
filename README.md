# Bio-Inspired Systems Lab

**Course:** Bio Inspired Systems  
**Course Code:** 23CS5BSBIS  
**College:** B.M.S. College of Engineering, Bengaluru  
**Student:** Nidhi HD  
**USN:** 1BM24CS185

This repository contains Python implementations of the seven algorithms listed in the BIS syllabus, arranged in syllabus order.

## Experiments

| No. | Algorithm | File |
|---|---|---|
| 1 | Genetic Algorithm for Optimization Problems | `01_genetic_algorithm.py` |
| 2 | Particle Swarm Optimization for Function Optimization | `02_particle_swarm_optimization.py` |
| 3 | Ant Colony Optimization for the Traveling Salesman Problem | `03_ant_colony_optimization_tsp.py` |
| 4 | Cuckoo Search | `04_cuckoo_search.py` |
| 5 | Grey Wolf Optimizer | `05_grey_wolf_optimizer.py` |
| 6 | Parallel Cellular Algorithm | `06_parallel_cellular_algorithm.py` |
| 7 | Optimization via Gene Expression Algorithms | `07_gene_expression_algorithm.py` |

A separate file, `supplementary/production_cost_optimization_notebook.py`, preserves the production-cost optimization example from the final notebook pages. It is kept supplementary because the syllabus names Experiment 7 as Gene Expression Algorithm.

## Requirements

- Python 3.9 or later
- No third-party packages required

## Run

Run any experiment from the repository root:

```bash
python 01_genetic_algorithm.py
python 02_particle_swarm_optimization.py
python 03_ant_colony_optimization_tsp.py
python 04_cuckoo_search.py
python 05_grey_wolf_optimizer.py
python 06_parallel_cellular_algorithm.py
python 07_gene_expression_algorithm.py
```

## Notes

- The algorithms use random initialization, so numerical results may vary between runs.
- Experiment 3 uses a small illustrative distance matrix for the TSP.
- The supplementary production-cost notebook output image reports quantity `42` and cost `1764`. The photographed cost expression previously transcribed as `(x - 50) ** 2 + 100` evaluates to `164` at `x = 42`; verify the notebook formula/output before treating those two values as a matching result.
