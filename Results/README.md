# Computational Results

The CSV files use the instance identifiers in the [instance set](../instances/). All arc endpoints for sizes 5–20 lie within a 3 × 2 nautical mile envelope. The 25-arc set spans the 20 × 15 nautical mile study area.

| Manuscript reference | Per-instance results | Summary |
| --- | --- | --- |
| Section 5.2.1 | [Algorithm performance](Section-5.2/algorithm-performance.csv) and [adapted Benders routes](Section-5.2/adapted-benders-routes.csv) | [Table 1 extract](Section-5.2/table-1.csv) |
| Section 5.2.2 and Online Appendix N | [Rule-based scheduling schemes](Section-5.2/scheduling-schemes.csv) | [Table N.1](Online-Appendix/table-n.1.csv) |
| Section 5.3 | [Ablation studies](Section-5.3/ablation-studies.csv) | [Table 2 extract](Section-5.3/table-2.csv) |
| Section 5.4.1 | [Vessel payload capacity](Section-5.4/vessel-payload-capacity.csv) | [Figure 2 data](Section-5.4/figure-2.csv) |
| Section 5.4.2 | [Collection efficiency](Section-5.4/collection-efficiency.csv) | [Figure 3 data](Section-5.4/figure-3.csv) |
| Section 5.4.3 and Online Appendix O | [Unloading time](Online-Appendix/unloading-time.csv) | [Figure O.1 data](Online-Appendix/figure-o.1.csv) |

## Metrics and aggregation

- The Table 1 extract covers TLBBD, GUROBI, and the adaptation of the Benders decomposition algorithm described by Fragkogios et al. (2024). The TLBBD records in the Section 5.2.1 file also supply the baseline rows of Table N.1 and Table 2.
- `OBJ_CNY`, `UB_CNY`, and `LB_CNY` are the objective value, upper bound, and lower bound in CNY. The GUROBI lower bounds are the estimates retained in the result records. GUROBI objective values and upper bounds retain the solver-reported precision.
- `Gap_pct` is in percent. Table 1 and Table 2 average $100(UB-LB)/UB$ over the instances in each group when all gaps are available. Their `#OPT` counts treat a recorded gap below $10^{-8}$ percentage points as zero. `CPU_s` is elapsed computational time in seconds, capped at 3,600 s per instance for these two table summaries.
- For Table N.1, `#FS` counts feasible plans. The lower bound is the TLBBD objective, and the upper bound is the scheduling scheme's objective. Its gap is recomputed as $100(UB-LB)/UB$ for each feasible plan and averaged over those plans. The CPU mean includes all instances in the group. Blank cells indicate unavailable values.
- Each sensitivity figure reports arithmetic means across the 15 ten-arc instances at each parameter setting. The Figure 3 summary gives final ready time in minutes, matching the plotted axis.
