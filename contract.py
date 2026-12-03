"""Check a rectangular weekly media and KPI panel."""

import argparse
import csv
from datetime import date
from decimal import Decimal, InvalidOperation
from itertools import product
from pathlib import Path
import sys


def rows(path, fields):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if tuple(reader.fieldnames or ()) != fields:
            raise ValueError(f"INVALID_HEADER {path}: expected {','.join(fields)}")
        for row in reader:
            if None in row or any(not value or value != value.strip() for value in row.values()):
                raise ValueError(f"INVALID_ROW {path}:{reader.line_num}")
            yield reader.line_num, row


def valid_number(value):
    try:
        number = Decimal(value)
        return number.is_finite() and number >= 0
    except InvalidOperation:
        return False


def check(calendar, mapping, observations, geos):
    weeks = [date.fromisoformat(row["week"]) for _, row in rows(calendar, ("week",))]
    if not weeks or any(week.weekday() != 0 for week in weeks):
        raise ValueError("INVALID_CALENDAR expected at least one Monday")
    if any((later - earlier).days != 7 for earlier, later in zip(weeks, weeks[1:])):
        raise ValueError("INVALID_CALENDAR expected sorted, consecutive weeks")

    channel_map = {}
    model_channels = set()
    for line, row in rows(mapping, ("channel", "model_channel")):
        channel, model_channel = row["channel"], row["model_channel"]
        if channel in channel_map or model_channel in model_channels:
            raise ValueError(f"DUPLICATE_MAPPING {mapping}:{line} channel={channel}")
        channel_map[channel] = model_channel
        model_channels.add(model_channel)
    if not channel_map:
        raise ValueError("EMPTY_MAPPING expected at least one channel")
    if len(set(geos)) != len(geos):
        raise ValueError("DUPLICATE_GEO geography arguments must be unique")

    expected = set(product(geos, (week.isoformat() for week in weeks), channel_map))
    seen = set()
    kpis = {}
    issues = []
    fields = ("geo", "week", "channel", "spend", "exposure", "kpi")
    for line, row in rows(observations, fields):
        key = (row["geo"], row["week"], row["channel"])
        label = "/".join(key)
        source = f"{observations}:{line}"
        if key[2] not in channel_map:
            issues.append(f"UNMAPPED_CHANNEL channel={key[2]} {source}")
            continue
        if key not in expected:
            issues.append(f"UNEXPECTED_CELL {label} {source}")
            continue
        if key in seen:
            issues.append(f"DUPLICATE_CELL {label} {source}")
            continue
        seen.add(key)
        invalid_fields = [field for field in fields[3:] if not valid_number(row[field])]
        for field in invalid_fields:
            issues.append(f"INVALID_VALUE {label} column={field} {source}")
        if "kpi" not in invalid_fields:
            value = Decimal(row["kpi"])
            previous = kpis.setdefault(key[:2], value)
            if value != previous:
                issues.append(f"INCONSISTENT_KPI {label} column=kpi {source}")

    for key in sorted(expected - seen):
        issues.append("MISSING_CELL " + "/".join(key))
    print(f"Coverage {len(seen)}/{len(expected)} expected geo-week-channel cells "
          f"({len(geos)} geos, {len(weeks)} weeks, {len(channel_map)} channels)")
    for issue in issues:
        print(issue, file=sys.stderr)
    return int(bool(issues))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", action="version", version="1.0.0")
    parser.add_argument("calendar", type=Path)
    parser.add_argument("mapping", type=Path)
    parser.add_argument("observations", type=Path)
    parser.add_argument("--geos", nargs="+", required=True)
    args = parser.parse_args()
    try:
        return check(args.calendar, args.mapping, args.observations, args.geos)
    except (OSError, ValueError, csv.Error) as error:
        print(f"INPUT_ERROR {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
