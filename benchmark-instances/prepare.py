"""Recreate the 34 benchmark inputs from locally obtained source files."""

import argparse
import csv
from decimal import Decimal, ROUND_HALF_UP
from hashlib import sha256
from io import StringIO
import math
from pathlib import Path
import random
from zipfile import ZipFile


GROUPS = ("Duan-et-al-2021", "Duan-and-Zhang-2022", "Ghiani-et-al-2001")
RADIUS_KM = 6371.004
ESWA_FIELDS = (
    "site_id", "lat_deg", "lon_deg", "demand_t", "earliest_h", "latest_h", "service_h",
)
TRC_FIELDS = (
    "site_id", "lat_deg", "lon_deg", "weight_t", "volume_ft3",
    "open_h", "close_h", "service_h", "source_site_id",
)


def csv_bytes(fields, rows, line_ending="\n"):
    stream = StringIO(newline="")
    writer = csv.writer(stream, lineterminator=line_ending)
    writer.writerow(fields)
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8")


def great_circle_eswa(left, right):
    a, b = map(math.radians, left)
    c, d = map(math.radians, right)
    h = math.sin((c - a) / 2) ** 2 + math.cos(a) * math.cos(c) * math.sin((d - b) / 2) ** 2
    return 2 * RADIUS_KM * math.asin(math.sqrt(min(1.0, h)))


def eswa_service(weight):
    h = Decimal("0.4375") + Decimal("0.25") * Decimal(str(weight))
    h = h.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    return float(min(Decimal("2"), max(Decimal("0.5"), h)))


def eswa_inputs(source):
    from openpyxl import load_workbook

    workbook = load_workbook(source, read_only=True, data_only=True)
    try:
        sheet = workbook["Sheet13"]
        reference = [tuple(cell.value for cell in row) for row in sheet["A2:G23"]]
        depot, sites = reference[0], reference[1:]
        base = [(row[0] - 1, *row[1:]) for row in reference]
        payloads = {"Case 1.csv": csv_bytes(ESWA_FIELDS, base, "\r\n")}
        port = depot[1:3]
        known = {row[1:3]: row for row in sites}
        fields = (*ESWA_FIELDS, "window_reference_id", "window_source")
        for filename, cells in (("Case 2.csv", "I53:K83"), ("Case 3.csv", "L53:N93")):
            rows = [(0, *depot[1:], 0, "public_depot")]
            for i, row in enumerate(sheet[cells], start=1):
                lat, lon, weight = (cell.value for cell in row)
                point = lat, lon
                if point in known:
                    match = known[point]
                    latest, method = match[5], "same_coordinates"
                else:
                    match = min(sites, key=lambda r: (great_circle_eswa(point, r[1:3]), r[0]))
                    direct = great_circle_eswa(port, point) / 50
                    hours = direct + match[5] - great_circle_eswa(port, match[1:3]) / 50
                    latest = float(Decimal(str(2 * hours)).quantize(Decimal("1"), rounding=ROUND_HALF_UP) / 2)
                    method = "nearest_slack"
                rows.append((i, lat, lon, weight, 0, latest, eswa_service(weight), match[0] - 1, method))
            payloads[filename] = csv_bytes(fields, rows)
        return payloads
    finally:
        workbook.close()


def great_circle_trc(left, right):
    if left == right:
        return 0.0
    a, b = (math.radians(90.0 - site[0]) for site in (left, right))
    delta_lon = math.radians(left[1] - right[1])
    cosine = math.sin(a) * math.sin(b) * math.cos(delta_lon) + math.cos(a) * math.cos(b)
    return RADIUS_KM * math.acos(max(-1.0, min(1.0, cosine)))


def trc_inputs(source):
    original_payload = source.read_bytes()
    reader = csv.reader(StringIO(original_payload.decode("utf-8-sig")))
    if tuple(next(reader, ())) != TRC_FIELDS:
        raise ValueError("The Table 1 CSV header must match the documented schema.")
    original = list(reader)
    if len(original) != 31 or any(len(row) != len(TRC_FIELDS) for row in original):
        raise ValueError("The Table 1 CSV must contain the depot and 30 collection sites.")
    points = [tuple(map(float, row[1:3])) for row in original]
    radii = {
        i: min(3.0, 0.2 * min(great_circle_trc(points[i], points[j])
                              for j in range(1, 31) if j != i))
        for i in range(1, 31)
    }
    rng = random.Random(2022)
    expanded = list(original)
    while len(expanded) < 101:
        parents = list(range(1, 31))
        rng.shuffle(parents)
        for i in parents:
            bearing = 2 * math.pi * rng.random()
            step = radii[i] * math.sqrt(rng.random()) / RADIUS_KM
            lat, lon = map(math.radians, points[i])
            moved_lat = math.asin(math.sin(lat) * math.cos(step)
                                  + math.cos(lat) * math.sin(step) * math.cos(bearing))
            moved_lon = lon + math.atan2(math.sin(bearing) * math.sin(step) * math.cos(lat),
                                         math.cos(step) - math.sin(lat) * math.sin(moved_lat))
            moved = f"{math.degrees(moved_lat):.7f}", f"{math.degrees(moved_lon):.7f}"
            expanded.append((str(len(expanded)), *moved, *original[i][3:8], str(i)))
            if len(expanded) == 101:
                break
    return {
        "30-TRC2022.csv": original_payload,
        **{f"{n}-TRC2022.csv": csv_bytes(TRC_FIELDS, expanded[:n + 1]) for n in range(40, 101, 10)},
    }


def carp_inputs(source, filenames):
    with ZipFile(source) as archive:
        members = {}
        for name in archive.namelist():
            filename = Path(name).name
            if filename in filenames:
                if filename in members:
                    raise ValueError(f"Duplicate archive member for {filename}")
                members[filename] = name
        return {filename: archive.read(members[filename]) for filename in filenames}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("group", choices=GROUPS)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    manifest = Path(__file__).resolve().parent / args.group / "instances.csv"
    with manifest.open(encoding="utf-8", newline="") as stream:
        expected = {row["filename"]: row["sha256"] for row in csv.DictReader(stream)}

    if args.group == GROUPS[0]:
        payloads = eswa_inputs(args.source)
    elif args.group == GROUPS[1]:
        payloads = trc_inputs(args.source)
    else:
        payloads = carp_inputs(args.source, expected)

    if payloads.keys() != expected.keys():
        raise ValueError("Prepared instance names differ from the manifest.")
    for filename, payload in payloads.items():
        if sha256(payload).hexdigest() != expected[filename]:
            raise ValueError(f"SHA-256 mismatch for {filename}")
        target = args.output / filename
        if target.exists() and target.read_bytes() != payload:
            raise FileExistsError(target)

    args.output.mkdir(parents=True, exist_ok=True)
    for filename, payload in payloads.items():
        target = args.output / filename
        if not target.exists():
            with target.open("xb") as stream:
                stream.write(payload)
    print(f"Verified {len(payloads)} instances in {args.output}")


if __name__ == "__main__":
    main()

