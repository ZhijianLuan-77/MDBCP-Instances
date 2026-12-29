# Benchmark Instances for the Marine Debris Band Collection Problem

The marine debris band collection problem (MDBCP) generalizes the multi-trip capacitated arc routing problem with time windows (MT-CARPTW) by incorporating load-dependent fuel consumption and turnaround times. Each debris band is represented by a service arc that a single vessel must service exactly once, in full and without interruption, within its time window. The decisions are the assignment of service arcs to successive trips and the service directions, sequences, and schedules for each trip. The objective is to minimize total operating costs through completion of the final turnaround at the depot.

## Instance set

The 75 test instances are based on a simplified representation of the Yangshan seaport waters, China.

| Physical arcs | Compact | Corridor | Dispersed | Total |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 5 | 5 | 5 | 15 |
| 10 | 5 | 5 | 5 | 15 |
| 15 | 5 | 5 | 5 | 15 |
| 20 | 5 | 5 | 5 | 15 |
| 25 | 5 | 5 | 5 | 15 |
| **Total** | **25** | **25** | **25** | **75** |

- For the compact distribution (`compact_cluster`), arc midpoints are sampled within elliptical regions.
- For the corridor distribution (`corridor`), arc midpoints are sampled within rectangular corridors.
- For the dispersed distribution (`dispersed`), arc midpoints are sampled across the collection area.

## File naming and format

Each instance has two CSV files in the [instances directory](instances/).

```text
arc_<size>-<distribution>-<index>.csv
transfer_<size>-<distribution>-<index>.csv
```

`<size>` is the number of physical arcs, `<distribution>` is the spatial distribution label, and `<index>` ranges from 1 to 5. The files use UTF-8 with a byte-order mark and CRLF line endings.

### Arc file

Each row describes one physical debris arc. Coordinates are planar and relative to the depot at `(0, 0)`. Arc data apply to both service directions. Time window bounds are measured from the start of the planning horizon.

| Field | Meaning | Unit |
| --- | --- | --- |
| `arc_id` | Physical debris arc identifier, such as `R001` | — |
| `start_x_nm` | x-coordinate of the start endpoint | n mile |
| `start_y_nm` | y-coordinate of the start endpoint | n mile |
| `end_x_nm` | x-coordinate of the end endpoint | n mile |
| `end_y_nm` | y-coordinate of the end endpoint | n mile |
| `length_nm` | Service length $l_r$ | n mile |
| `garbage_weight_t` | Debris weight $q_r^w$ | t |
| `service_time_h` | Service time $p_r$ | h |
| `window_start_h` | Earliest service start time $a_r$ | h |
| `window_end_h` | Latest service completion time $b_r$ | h |

### Transfer file

The transfer file contains one row for each ordered pair of distinct nodes. The directed service tasks `R001+` and `R001-` traverse physical arc `R001` from start to end and from end to start, respectively. `DEPOT` denotes the depot, indexed by $0$.

| Field | Meaning | Unit |
| --- | --- | --- |
| `from_node` | Directed service task $i$ (exit point) or `DEPOT` | — |
| `to_node` | Directed service task $j$ (entry point) or `DEPOT` | — |
| `distance_nm` | Euclidean transfer distance $d_{ij}$ | n mile |
| `travel_time_h` | Travel time $\tau_{ij}$ | h |

## Baseline model parameters

The sailing speed $v$ used to compute the travel times is 7 knots.

| Symbol | Parameter | Value | Unit |
| --- | --- | ---: | --- |
| $T$ | Length of the planning horizon | 60 | h |
| $Q^W$ | Maximum usable payload of the vessel | 4 | t |
| $Q^F$ | Usable fuel capacity of the vessel for each trip | 100 | L |
| $\tau_0$ | Fixed refueling and routine preparation time after each active trip | 1 | h |
| $\beta^U$ | Unloading time per unit of collected debris | 0.25 | h/t |
| $\alpha^T$ | Base fuel consumption per unit of transfer distance | 1.14 | L/n mile |
| $r^S$ | Base fuel consumption per unit of service time | 8 | L/h |
| $\beta^F$ | Load-dependent fuel coefficient used for transfer and service sailing | 0.11 | L/(n mile·t) |
| $c^H$ | Fixed operating cost per active trip | 300 | CNY/trip |
| $c^T$ | Operating cost per unit of time | 200 | CNY/h |
| $c^F$ | Fuel price | 6.96 | CNY/L |

## Computational results

The instance-level Excel workbooks are available in the [Results directory](Results/).

- Section 5.2.1 · Algorithm performance. [TLBBD](Results/Results%20-%20TLBBD.xlsx), [GUROBI](Results/Results%20-%20GUROBI.xlsx), [ALNS](Results/Results%20-%20ALNS.xlsx), [Adapted Benders](Results/Results%20-%20Adapted%20Benders.xlsx).
- Section 5.2.2 and Online Appendix N · Scheduling schemes. [EDF](Results/Results%20-%20EDF.xlsx), [NF](Results/Results%20-%20NF.xlsx), [TONN](Results/Results%20-%20TONN.xlsx).
- Section 5.3 · Ablation studies. [BSP-MILP](Results/Results%20-%20BSP-MILP.xlsx), [No HH](Results/Results%20-%20No%20HH.xlsx), [Benders Cut Ablation](Results/Results%20-%20Benders%20Cut%20Ablation.xlsx), [BMP Enhancement Ablation](Results/Results%20-%20BMP%20Enhancement%20Ablation.xlsx).
- Section 5.4 and Online Appendix O · Sensitivity analysis. [Vessel Payload Capacity](Results/Results%20-%20Vessel%20Payload%20Capacity.xlsx), [Collection Efficiency](Results/Results%20-%20Collection%20Efficiency.xlsx), [Unloading Time](Results/Results%20-%20Unloading%20Time.xlsx).

OBJ, UB, and LB are in CNY. Gap is reported as $100(UB-LB)/UB$ when both bounds are available. The GUROBI workbook retains its estimated lower bounds. CPU is elapsed time in seconds, capped at 3,600 s per instance.

For ALNS, the mean CPU includes the shared initialization in the equivalent elapsed time of each of the five runs. The Gap calculation uses the mean objective and the TLBBD reference value. The workbook also lists the best objective across the five runs.
