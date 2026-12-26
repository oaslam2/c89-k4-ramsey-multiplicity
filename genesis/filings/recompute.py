"""Recompute the paired comparisons in the Vouch filing prompt replay."""
import csv
import math
import random
from pathlib import Path
from statistics import median

CONTROLS = ("retrain", "hand", "counter", "cache", "linear")
MEASURES = ("wall", "cpu")
REPEATS = 15
DRAWS = 20_000


def load():
    groups = {"A": {}, "B": {}}
    names = [control + "_" + clock for clock in MEASURES for control in CONTROLS]
    with Path(__file__).with_name("ratios.csv").open(newline="") as f:
        records = csv.DictReader(f)
        if records.fieldnames != ["block", "repeat", *names]:
            raise ValueError("Unexpected columns")
        for record in records:
            block, repeat = record["block"], int(record["repeat"])
            if block not in groups or repeat in groups[block] or None in record:
                raise ValueError("Unexpected block, repeated observation or extra field")
            ratios = {key: float(record[key]) for key in names}
            if any(x <= 0 or not math.isfinite(x) for x in ratios.values()):
                raise ValueError("Invalid ratio")
            groups[block][repeat] = ratios
    for records in groups.values():
        if set(records) != set(range(1, REPEATS + 1)):
            raise ValueError("Incomplete block")
    return groups


def summarize(values, draws):
    distribution = sorted(median(values[j] for j in sample) for sample in draws)
    return median(values), distribution[499], distribution[19499]


def main():
    for index, (block, records) in enumerate(load().items()):
        rng = random.Random(361104 + index)
        draws = [rng.choices(range(REPEATS), k=REPEATS) for _ in range(DRAWS)]
        print(f"Block {block}   Time saved (%) with 95% paired bootstrap interval")
        for clock in MEASURES:
            for control in CONTROLS:
                key = control + "_" + clock
                values = [100 * (1 - records[r][key]) for r in sorted(records)]
                center, low, high = summarize(values, draws)
                print(f"{clock:4}  {control:7}  {center:+6.2f}  [{low:+6.2f}, {high:+6.2f}]")
        print()


if __name__ == "__main__":
    main()
