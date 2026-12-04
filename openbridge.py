"""Normalize JSON records using explicit source-to-target field mappings."""
import argparse
import json
from pathlib import Path


def normalize(record, mapping):
    if not isinstance(record, dict) or not isinstance(mapping, dict):
        raise ValueError("record and mapping must be JSON objects")
    result = {}
    for target, source in mapping.items():
        if not isinstance(source, str) or not source:
            raise ValueError("source paths must be nonempty strings")
        value = record
        for key in source.split("."):
            if not isinstance(value, dict) or key not in value:
                raise ValueError(f"Missing source field: {source}")
            value = value[key]
        result[target] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("mapping", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        mapping = json.loads(args.mapping.read_text(encoding="utf-8"))
        result = [normalize(row, mapping) for row in data] if isinstance(data, list) else normalize(data, mapping)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
