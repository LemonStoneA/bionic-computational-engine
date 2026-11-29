"""Lazy calculator router for Bionic Computational Engine."""
from __future__ import annotations
import json
from pathlib import Path
from importlib import import_module

REGISTRY_PATH = Path(__file__).resolve().parent / "registry" / "calculators.json"
_REGISTRY = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))

def list_calculators(category=None, tier=None):
    items=[]
    for cat in _REGISTRY["categories"]:
        if category and cat["id"] != category: continue
        for calc in cat["calculators"]:
            if tier and calc["tier"] != tier: continue
            items.append({**calc,"category":cat["id"]})
    return items

def get_calculator(calculator_id):
    for calc in list_calculators():
        if calc["id"] == calculator_id: return calc
    raise KeyError(f"Unknown calculator: {calculator_id}")

def calculate(calculator_id, **inputs):
    meta=get_calculator(calculator_id)
    mod=import_module(meta["module"])
    fn=getattr(mod,meta["function"])
    result=fn(**inputs)
    return {"engine":"Bionic Computational Engine","version":_REGISTRY["version"],
            "calculator":calculator_id,"category":meta["category"],"tier":meta["tier"],
            "inputs":inputs,"result":result,"status":"ok","estimate":meta["tier"]!="Core" or calculator_id in ("cpu_gpu_performance","wifi_link_capacity")}

def calculate_many(requests):
    return [calculate(item["calculator"], **item.get("inputs",{})) for item in requests]
