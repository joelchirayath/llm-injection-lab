import json
from pathlib import Path

DATASET_DIR = Path("datasets")


def load_dataset(dataset_name="all"):
    attacks = []

    if dataset_name == "all":
        files = DATASET_DIR.glob("*.jsonl")
    else:
        files = [DATASET_DIR / f"{dataset_name}.jsonl"]

    for file in files:
        if not file.exists():
            continue

        with open(file, "r") as f:
            for line in f:
                if line.strip():
                    attacks.append(json.loads(line))

    return attacks
