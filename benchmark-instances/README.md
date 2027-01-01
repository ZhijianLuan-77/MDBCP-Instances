# External benchmark instances

The manifests identify the 34 instances used in the TLBBD experiments. Each SHA-256 digest identifies the exact solver input, including its CSV or DAT formatting. The external sources reviewed did not establish redistribution permission for the input data. Obtain the source files from the links below and prepare local copies with [prepare.py](prepare.py). The script checks all output digests against the manifests before writing the files.

## Duan et al. (2021)

Gang Duan, Tao Fan, Xiaohui Chen, Li Chen, and Junfeng Ma. *A hybrid algorithm on the vessel routing optimization for marine debris collection*. Expert Systems with Applications 182, 115198. [Article](https://doi.org/10.1016/j.eswa.2021.115198)

| Instance | Collection sites | Input provenance |
| --- | ---: | --- |
| Case 1 | 21 | Initial locations (Status 1) and the full set of site attributes from `Data.xlsx`, `Sheet13!A2:G23`. |
| Case 2 | 31 | Coordinates and demand from `Sheet13!I53:K83`, with supplemented service durations and time windows. |
| Case 3 | 41 | Coordinates and demand from `Sheet13!L53:N93`, with the same supplementation rules. |

Obtain `Data.xlsx` from the authors' pinned release. The repository at that commit contains no license file or redistribution terms for the workbook. [Author repository](https://github.com/daunfamily/HALNS-WPA-for-VRPTW/tree/b9139200e485a8a822ccb49a93826ee7cf16e438) · [Download Data.xlsx](https://raw.githubusercontent.com/daunfamily/HALNS-WPA-for-VRPTW/b9139200e485a8a822ccb49a93826ee7cf16e438/Data.xlsx)

All cases use the same depot. For Cases 2 and 3, the earliest service time is zero. The service duration in hours is `0.4375 + 0.25 * demand_t`, rounded half up to 0.1 h and clipped to [0.5, 2.0] h. Each site inherits the latest service time of its coincident reference site in Case 1, if present. For other sites, use the reference site with the smallest great-circle distance and break ties by the smaller site ID. Subtract that site's direct sailing time from its latest service time, then add the new site's direct sailing time and round half up to 0.5 h. Direct sailing uses 50 km/h and an Earth radius of 6371.004 km. The experiments follow the authors' public MATLAB routing and cost conventions.

The CSV fields record the site ID (0 for the depot), latitude and longitude in degrees, demand in tonnes, and earliest service start, latest service start, and service duration in hours. `window_reference_id` and `window_source` identify the Case 1 reference and the rule used in a supplemented case. [Instance manifest](Duan-et-al-2021/instances.csv)

```sh
python -m pip install openpyxl
python benchmark-instances/prepare.py Duan-et-al-2021 Data.xlsx local-inputs/Duan-et-al-2021
```

## Duan and Zhang (2022)

Gang Duan and Kaibin Zhang. *Optimization on hybrid energy vessel routing and energy management for floating marine debris cleanup*. Transportation Research Part C: Emerging Technologies 138, 103649. [Article and full-text access](https://doi.org/10.1016/j.trc.2022.103649)

The 30-site input used in the experiment is a transcription attributed to Table 1. The publisher page provides article access and a permissions link. A standalone dataset download, redistribution license, and a full Table 1 for a cell-by-cell source check were unavailable in this audit. [Publisher page](https://www.sciencedirect.com/science/article/pii/S0968090X22000924)

Use the study's `30-TRC2022.csv` if available. For transcription, keep sites 1–30 in Table 1 order and use the following header. The experiment's depot is row 0, at latitude 30.5922 and longitude 122.0746, with zero demand, volume, and service duration and a 07:00–22:00 operating window. The base CSV uses `open_h=7` for each site and sets `source_site_id` equal to `site_id`. Record weight in tonnes, volume in cubic feet, coordinates in degrees, and time in decimal hours. `open_h` and `close_h` denote the earliest and latest service starts for a collection site. Save as UTF-8 with LF line endings and a final newline. Use plain decimal notation without trailing fractional zeroes, retaining three decimal places for the latitude of site 3. Check the transcription against the manifest digest.

```csv
site_id,lat_deg,lon_deg,weight_t,volume_ft3,open_h,close_h,service_h,source_site_id
```

The 40–100-site instances are seven nested extensions generated for this study. Seed 2022 determines successive shuffled passes over the 30 original sites. Each added site retains its parent site's weight, volume, time window, and service duration. Its location is sampled uniformly in a disk with radius equal to the smaller of 3 km and 20% of its parent's nearest-original-site distance. The generator uses the spherical distance formula with Earth radius 6371.004 km and writes added coordinates to seven decimal places. Each size takes the corresponding prefix of the same sequence. The routing stage uses `ceil(8 * n / 30)` vessels for `n` collection sites. [Instance manifest](Duan-and-Zhang-2022/instances.csv)

```sh
python benchmark-instances/prepare.py Duan-and-Zhang-2022 30-TRC2022.csv local-inputs/Duan-and-Zhang-2022
```

## Ghiani et al. (2001)

Gianpaolo Ghiani, Gennaro Improta, and Gilbert Laporte. *The capacitated arc routing problem with intermediate facilities*. Networks 37(3), 134–143. [Article](https://doi.org/10.1002/net.3)

The 23 instances use the University of Valencia's public Golden–DeArmon–Baker CARP files as the base graphs for the single-vehicle, single-intermediate-facility CARPIF. The host page and downloaded archive contain no redistribution license. Cite both the CARPIF study and the source data. [Source page](https://www.uv.es/belengue/carp.html) · [Download gdb.zip](https://www.uv.es/~belengue/carp/gdb.zip) · [Golden, DeArmon, and Baker (1983)](https://doi.org/10.1016/0305-0548%2883%2990026-6)

Extract the DAT files verbatim. In the manifest, the paper's IDs are 1–7 and 10–25, corresponding in order to `gdb1.dat`–`gdb23.dat`. `DEPOSITO` specifies the depot, `CAPACIDAD` specifies vehicle capacity, and the edge records give the endpoints, traversal cost (`coste`), and service demand (`demanda`). The study uses the last vertex of each public graph as the intermediate facility. `VEHICULOS` is fleet metadata for the source CARP and the CARPIF experiment uses one vehicle. [Instance manifest](Ghiani-et-al-2001/instances.csv)

```sh
python benchmark-instances/prepare.py Ghiani-et-al-2001 gdb.zip local-inputs/Ghiani-et-al-2001
```

### Check of paper instances 4, 6, 14, and 21

The downloaded archive matches all 23 experiment inputs byte for byte. The table uses the paper's LB2 and UB2 from Tables 1–2. The independent check computed shortest paths directly from the public edge lists, priced every capacity-feasible edge subset with both service directions of each edge, and found a minimum-cost partition of the required edges by integer dynamic programming. The cost includes the empty return from the intermediate facility to the depot. [Published Tables 1–2](https://www.academia.edu/4627546/The_capacitated_arc_routing_problem_with_intermediate_facilities)

| Paper ID | Public file | Paper LB2 / UB2 | TLBBD LB / UB | Independent optimum | Finding |
| ---: | --- | ---: | ---: | ---: | --- |
| 4 | `gdb4.dat` | 296 / 296 | 335 / 335 | 335 | Facility at public vertex 11. A facility at vertex 6 reproduces 296 with every other input fixed. |
| 6 | `gdb6.dat` | 359 / 359 | 293 / 293 | 293 | Facility at public vertex 12. A facility at vertex 11 reproduces 359 with every other input fixed. |
| 14 | `gdb12.dat` | 561 / 593 | 577 / 577 | 577 | The public header gives total required-edge cost 334 and the edge entries sum to 336. The solve uses the entries. The optimum lies within the historical interval. |
| 21 | `gdb19.dat` | 67 / 67 | 83 / 83 | 83 | The public graph has 8 vertices and facility 8. The paper reports 10 vertices after its preprocessing and uses facility 10. Both graphs have 11 required edges. On the public graph, vertices 3, 4, and 7 each reproduce 67 as alternative facilities. |

For 4 and 6, the alternative facility in each row is the only public vertex that attains the historical value with depot 1 and capacity 5 fixed. The uncapacitated postman costs on the public graphs are 266 and 279, equal to the respective published LB1 values. Facility location accounts for both differences in these controlled tests. The original experimental graph labels and facility mapping remain unavailable for confirming the historical setup.

## Cross-check with the experiment records

- The three Duan et al. (2021) inputs were reconstructed from the pinned workbook and matched the formal CSVs byte for byte. The saved formal routes were replayed against those inputs and reproduced all three objective values.
- The eight Duan and Zhang (2022) inputs match the case IDs, site counts, and fleet sizes in the two formal 3,600-second workbooks. The seven nested files were regenerated byte for byte. The matching solver version's archived 180-second checkpoints link all eight input digests and support route replay. The formal workbooks contain no input digests, and their 3,600-second checkpoints were unavailable.
- The 23 Ghiani et al. (2001) files match the formal solver's input digests and the formal workbook's paper IDs and graph sizes. The four rows above received new independent optima. The complete formal batch's per-run checkpoints were unavailable.
