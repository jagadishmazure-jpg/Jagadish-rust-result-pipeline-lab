# Rust Result Pipeline Lab

By Aventure Cloud

Ok/Err pipeline, ?-style short-circuit, map/and_then chaining, and error context.

## Honest limits

This is an offline Python simulation of Rust ideas. It is not compiled Rust,
it does not use a Rust toolchain, and it makes no claim about Rust performance.
All data is fictional (NorthHarvest). Standard library only, no network.

## Run

```bash
python3 scripts/demo.py
python3 scripts/eval_gate.py
python3 -m pytest -q
```
