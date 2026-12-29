# Benchmark Instances for the Marine Debris Band Collection Problem

This repository provides the benchmark instances and computational results for the marine debris band collection problem (MDBCP).

## Instances

The [instances](instances/) directory contains 75 instances based on the Yangshan seaport waters, with 5, 10, 15, 20, and 25 debris bands and three spatial distributions: compact, corridor, and dispersed.

Each instance consists of two CSV files:

- `arc_*.csv`: debris-band coordinates, service lengths, weights, service times, and time windows.
- `transfer_*.csv`: travel distances and times between directed service tasks and the depot.

## Computational results

The [Results](Results/) directory contains instance-level results for algorithm comparisons, scheduling schemes, ablation studies, and sensitivity analyses.

Objective values and bounds are in CNY, and CPU times are in seconds. When both bounds are available, the optimality gap (%) is calculated as $100(UB-LB)/UB$. ALNS gaps use the mean objective and the TLBBD reference value.

For the model, parameter settings, and experimental design, refer to the accompanying manuscript.
