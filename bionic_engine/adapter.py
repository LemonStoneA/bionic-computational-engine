"""Agent-facing adapter: validates plans, runs calculators, caches results."""
from __future__ import annotations
import hashlib, json, inspect
from pathlib import Path
from typing import Any
from .router import calculate, get_calculator

class PlanError(ValueError):
    pass

class LocalResultCache:
    def __init__(self, path: str | Path | None = None):
        self.path = Path(path) if path else None
        self._data = {}
        if self.path and self.path.exists():
            try: self._data = json.loads(self.path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError): self._data = {}

    @staticmethod
    def _key(calculator: str, inputs: dict) -> str:
        payload=json.dumps({"calculator":calculator,"inputs":inputs},sort_keys=True,separators=(",",":"),default=str)
        return hashlib.sha256(payload.encode()).hexdigest()

    def get(self, calculator: str, inputs: dict):
        return self._data.get(self._key(calculator,inputs))

    def put(self, calculator: str, inputs: dict, result: dict):
        self._data[self._key(calculator,inputs)] = result
        if self.path:
            self.path.parent.mkdir(parents=True,exist_ok=True)
            self.path.write_text(json.dumps(self._data,indent=2,ensure_ascii=False),encoding="utf-8")

class BionicAdapter:
    """Consumes a planner JSON plan; the planner itself may be an LLM but execution is deterministic."""
    def __init__(self, cache_path: str | Path | None = None, enable_cache: bool = True):
        self.cache=LocalResultCache(cache_path) if enable_cache else None

    def required_inputs(self, calculator_id: str) -> list[str]:
        meta=get_calculator(calculator_id)
        module=__import__(meta["module"],fromlist=[meta["function"]])
        fn=getattr(module,meta["function"])
        sig=inspect.signature(fn)
        return [name for name,param in sig.parameters.items()
                if param.default is inspect.Parameter.empty and param.kind not in (inspect.Parameter.VAR_POSITIONAL,inspect.Parameter.VAR_KEYWORD)]

    def run_task(self, task: dict) -> dict:
        if not isinstance(task,dict): raise PlanError("Each task must be an object.")
        cid=task.get("calculator")
        if not isinstance(cid,str) or not cid: raise PlanError("Task must specify a calculator ID.")
        try: meta=get_calculator(cid)
        except KeyError: raise PlanError(f"Unknown calculator: {cid}")
        cache_key = self.cache.get(cid, task.get("inputs", {})) if self.cache else None
        if cache_key:
            return {"cached": True, "result": cache_key}
        try:
            inputs = task.get("inputs", {})
            result = calculate(cid, **inputs)
            if self.cache:
                self.cache.put(cid, task.get("inputs", {}), result)
            return {"cached": False, "result": result}
        except Exception as e:
            return {"error": str(e)}

    def run_plan(self, plan: dict) -> dict:
        if not isinstance(plan, dict): raise PlanError("Plan must be an object.")
        tasks = plan.get("tasks", [])
        if not isinstance(tasks, list): raise PlanError("Plan must have a 'tasks' array.")
        results = []
        for task in tasks:
            results.append(self.run_task(task))
        return {"plan": plan, "results": results}

planner_prompt = """You are a planner for the Bionic Computational Engine.

Generate a JSON plan with a 'tasks' array. Each task must have:
- 'calculator': the calculator ID (e.g., 'cpu_gpu_performance')
- 'inputs': a JSON object with the required parameters

Example:
{
  "tasks": [
    {
      "calculator": "cpu_gpu_performance",
      "inputs": {
        "cpu_score": 85,
        "gpu_score": 90,
        "workload_cpu_fraction": 0.5
      }
    }
  ]
}

Available calculators:
"""