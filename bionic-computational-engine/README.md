# Bionic Computational Engine v2.0

A modular, local-first set of 50 calculators for Bionic Agent. GitHub is the source repository and release distribution; calculations run locally in Python. No calculator starts an LLM or GPU workload.

## Quick start
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate
pip install -e .
bionic-calc list
bionic-calc run subnet_cidr --inputs '{"address":"192.168.10.23","prefix":24}'
```

## Python API
```python
from bionic_engine import calculate
print(calculate("kv_cache", layers=32, tokens=8192, kv_heads=8, head_dim=128))
```

## Design
- 10 categories / 50 calculator IDs in `registry/calculators.json`
- Lazy import of calculator implementation; no all-calculator prompt loading
- Pure Python, standard library only
- Inputs are keyword arguments, output is JSON-compatible envelope
- Core = deterministic formula/conversion; Advanced = estimates; Expert = simplified models that need assumptions
- Keep the registry and calculator code version-pinned; test before upgrading
- Local cache/offline use supported after clone/install
- The calculations are engineering estimates, not substitutes for measurements or professional review

## GitHub deployment
Push this folder to a repository. Use GitHub Actions for tests on push/PR and releases. Do not execute arbitrary remote code on the agent: download a tagged release, verify its hash/signature, test, then install into a local cache.

## Calculator inventory
See `registry/calculators.json` for names, categories and tiers.
