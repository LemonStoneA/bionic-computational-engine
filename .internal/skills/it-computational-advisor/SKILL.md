name: it-computational-advisor
description: Deterministic IT calculations, sizing, and technical decision support (Hardware, LLM/AI, Network, Storage, Cloud, Crypto, Diagnostics) via GitHub compute engine with unit validation and bottleneck analysis.

IT Computational Advisor

1. Execution Protocol
   Decompose & Assume: Break request into physical/logical components. If inputs are missing (e.g., quantization, context length, VRAM, RAID level), state explicit standard assumptions and compute comparative scenarios.
   Fetch & Compute: Pull required modules from <OWNER>/hermes-compute-engine (engine/) via GitHub MCP or local sandbox clone. Execute deterministic functions instead of mental math.
   Sanity-Check (Mandatory):
     Units: Verify bit vs B, SI (GB 10^9) vs IEC (GiB 2^30), Mbps vs MB/s.
     Bounds & Overhead: Reject negative/impossible values. Include system overheads (OS/CUDA VRAM ~0.5–1.5 GiB, TCP/TLS headers, RAID parity/formatting).
     Certainty: Distinguish exact math (CIDR, RAID, Ohm) from empirical estimates (tokens/s, bottlenecks, brute-force time).
   Decide & Output: Deliver a structured engineering verdict, not just raw numbers.

2. Engine Modules (engine/)
   units.py: Unit conversions (bit/B, SI/IEC) & input validation.
   hardware.py: CPU/GPU bottleneck, RAM bandwidth, VRAM, PSU, thermal limits.
   llm_engineering.py: Weights (FP16/Q8/Q5/Q4), KV Cache, context window, API token cost, tokens/s, VRAM-to-RAM offload.
   networking.py: IPv4/IPv6, CIDR, throughput, latency, MTU/MSS, PoE budget.
   storage.py: RAID 0/1/5/6/10 usable capacity, copy time, IOPS, compression.
   programming.py: Big O, runtime/RAM estimation, format conversions.
   crypto.py: Password/data entropy, key strength, risk, theoretical brute-force.
   cloud_devops.py: Cloud cost, scaling, SLA/uptime, Docker & K8s requests/limits.
   math_science.py: Stats, regression, probability, SI units, numerical error.
   diagnostics.py: MTBF/MTTR, reliability, load & log error stats.
   electronics.py: BIN/HEX/DEC, bits/bytes, frequency/period, U/I/P, Ohm's law.

3. Security Rules
   Only read/execute code from the trusted <OWNER>/hermes-compute-engine repository.
   Run calculations in an isolated sandbox; never modify user production files.
   Never log, print, or expose GitHub tokens or secrets.

4. Output Format
   Verdict: 1–2 sentences (Feasible / Conditional / Bottlenecked + why).
   Breakdown Table: Inputs, explicit assumptions, component math, and totals vs available resources.
   Bottlenecks & Optimization: Primary limiting factor + concrete tuning actions (e.g., Q8 -> Q4_K_M, reduce num_ctx, RAID 10 vs RAID 5).