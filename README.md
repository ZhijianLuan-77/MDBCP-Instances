# Benchmark Instances for the Marine Debris Band Collection Problem

The Marine Debris Band Collection Problem (MDBCP) is a single-vessel, multi-trip arc routing problem with time windows. Each floating debris band is represented by a physical arc. The vessel services each arc exactly once, traversing it end to end in either direction within its service time window. Each trip starts at the depot with no collected debris and the full usable fuel budget and ends at the same depot for unloading and refueling. Each trip is subject to payload and fuel limits. Fuel consumption depends on the carried load, and unloading time depends on the weight collected. The objective is to minimize the sum of fixed trip costs, fuel costs, and time costs through completion of the final depot turnaround.

## Instance set

The benchmark comprises 75 synthetic instances based on a simplified representation of the Yangshan seaport waters. Instance size is measured by the number of physical debris arcs. Each combination of size and spatial distribution has five instances.

| Physical arcs | Compact cluster | Corridor | Dispersed | Total |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 5 | 5 | 5 | 15 |
| 10 | 5 | 5 | 5 | 15 |
| 15 | 5 | 5 | 5 | 15 |
| 20 | 5 | 5 | 5 | 15 |
| 25 | 5 | 5 | 5 | 15 |
| **Total** | **25** | **25** | **25** | **75** |

- `compact_cluster` places arc midpoints in compact elliptical regions.
- `corridor` places arc midpoints in narrow, elongated strips.
- `dispersed` places arc midpoints across the collection area.

## File naming and format

Each instance has two files in the [instances directory](instances/).

```text
arc_<size>-<pattern>-<replicate>.csv
transfer_<size>-<pattern>-<replicate>.csv
```

`<size>` is the number of physical arcs, `<pattern>` is one of the three spatial labels above, and `<replicate>` is an index from 1 to 5. For example, `arc_5-corridor-1.csv` and `transfer_5-corridor-1.csv` form one instance. The files are comma-delimited and use UTF-8 with a byte-order mark and CRLF line endings.

### Arc file

Each row describes one physical debris arc. The endpoint coordinates are planar offsets from the depot at `(0, 0)`. Length, debris weight, service time, and time window apply to both service directions. Time window bounds are measured from the start of the planning horizon.

| Field | Meaning | Unit |
| --- | --- | --- |
| `arc_id` | Physical debris arc identifier, such as `R001` | — |
| `start_x_nm` | Start endpoint x-coordinate | Nautical miles |
| `start_y_nm` | Start endpoint y-coordinate | Nautical miles |
| `end_x_nm` | End endpoint x-coordinate | Nautical miles |
| `end_y_nm` | End endpoint y-coordinate | Nautical miles |
| `length_nm` | Length of the service arc | Nautical miles |
| `garbage_weight_t` | Debris weight collected by servicing the arc | Metric tonnes |
| `service_time_h` | Duration of one complete service traversal | Hours |
| `window_start_h` | Earliest service start | Hours |
| `window_end_h` | Latest service completion | Hours |

### Transfer file

Each row describes an ordered transfer between two distinct nodes. For an arc `R001`, task `R001+` enters at the start endpoint and exits at the end endpoint, and task `R001-` runs in the reverse direction. `DEPOT` denotes the common depot. An instance with $n$ physical arcs has $2n(2n+1)$ transfer rows, including transfers to and from the depot and the zero-distance, zero-time transfers between the opposite directions of each physical arc.

| Field | Meaning | Unit |
| --- | --- | --- |
| `from_node` | Origin task (exit point) or `DEPOT` | — |
| `to_node` | Destination task (entry point) or `DEPOT` | — |
| `distance_nm` | Euclidean distance between the origin and destination points | Nautical miles |
| `travel_time_h` | Time to sail between those points | Hours |

## Baseline model parameters

Use the service and transfer times recorded in the CSV files. The transfer times correspond to a sailing speed of 7 knots. The upper bound on the number of trips, $H^{\max}$, equals the number of physical arcs.

| Symbol | Parameter | Value | Unit |
| --- | --- | ---: | --- |
| $T$ | Planning horizon | 60 | h |
| $Q^W$ | Usable payload capacity per trip | 4 | t |
| $Q^F$ | Usable fuel budget per trip | 100 | L |
| $\tau_0$ | Fixed refueling and preparation time per active trip | 1 | h |
| $\beta^U$ | Unloading time per unit of collected debris | 0.25 | h/t |
| $\alpha^T$ | Base transfer fuel consumption per unit distance | 1.14 | L/nautical mile |
| $r^S$ | Base service fuel consumption per unit time | 8 | L/h |
| $\beta^F$ | Additional fuel consumption per unit distance and carried weight | 0.11 | L/(nautical mile × t) |
| $c^H$ | Fixed operating cost per active trip | 300 | CNY/trip |
| $c^T$ | Time-related operating cost | 200 | CNY/h |
| $c^F$ | Fuel price | 6.96 | CNY/L |

For a trip returning with $W$ tonnes, depot turnaround takes $\tau_0 + \beta^U W$ hours. Turnaround after the last trip must also finish within $T$. A transfer of distance $d$ at load $L$ consumes $d(\alpha^T + \beta^F L)$ litres. Servicing an arc of length $l$, duration $p$, and debris weight $q$ at an entry load of $L$ consumes $r^S p + \beta^F l(L + q/2)$ litres. The service formula uses the average load under uniform collection along the arc. The fuel model covers transfer and service movements.
