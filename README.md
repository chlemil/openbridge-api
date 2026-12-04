# OpenBridge API

A small, dependency-free Python utility for normalizing JSON records from heterogeneous APIs using explicit field mappings.

## Quick start

Requires Python 3.9 or later. Clone the repository and run:

```sh
python openbridge.py examples/input.json examples/mapping.json
```

Expected output:

```json
{"customer_id": 42, "customer_name": "Example"}
```

Mappings associate output field names with dot-separated paths in the source record. The utility supports individual JSON objects and arrays of objects, preserves null values, and reports missing fields explicitly.

## Testing

```sh
python -m unittest discover -s tests -v
```

## Scope and roadmap

This is an initial prototype, not a production-ready API gateway. Planned improvements include schema validation, configurable missing-field handling, and additional mapping examples. Feedback and contributions are welcome.

## License

MIT. See LICENSE.
