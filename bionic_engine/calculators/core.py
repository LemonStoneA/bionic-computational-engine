"""Calculator implementations. Inputs are keyword arguments; results are JSON-safe."""
import math, statistics as stats

def _positive(x, name):
    x=float(x)
    if x < 0: raise ValueError(f"{name} must be >= 0")
    return x

def cpu_gpu_performance(cpu_score, gpu_score, workload_cpu_fraction=0.5):
    f=float(workload_cpu_fraction)
    if not 0 <= f <= 1: raise ValueError("workload_cpu_fraction must be between 0 and 1")
    return {"weighted_score": float(cpu_score)*f+float(gpu_score)*(1-f), "cpu_share":f, "gpu_share":1-f,
            "note":"Weighted score is a simplified estimate, not a benchmark."}

def cpu_gpu_bottleneck(cpu_capacity, gpu_capacity, demand=1.0):
    c,g,d=map(float,(cpu_capacity,gpu_capacity,demand))
    if min(c,g,d)<=0: raise ValueError("capacities and demand must be > 0")
    utilization={"cpu":d/c,"gpu":d/g}
    bottleneck=min(utilization,key=utilization.get) if max(utilization.values())<=1 else max(utilization,key=utilization.get)
    return {"utilization":utilization,"limiting_component":min(("cpu","gpu"),key=lambda k: {"cpu":c,"gpu":g}[k]),"capacity_ratio_cpu_gpu":c/g}

def ram_bandwidth(channel_count, data_rate_mt_s, bus_width_bits=64):
    return float(channel_count)*float(data_rate_mt_s)*float(bus_width_bits)/8/1000 # GB/s (decimal)

def vram_requirement(model_params_billion, bits_per_parameter, overhead_gb=0, context_tokens=0, kv_bytes_per_token=0):
    weights=float(model_params_billion)*1e9*float(bits_per_parameter)/8/1e9
    return {"weights_gb_decimal":weights,"total_estimated_gb":weights+float(overhead_gb)+float(context_tokens)*float(kv_bytes_per_token)/1e9,
            "warning":"Estimate excludes framework/workspace variability unless included in overhead."}

def power_psu(component_watts, margin_percent=25, efficiency=0.9):
    total=sum(map(float,component_watts))
    if not 0< float(efficiency)<=1: raise ValueError("efficiency must be in (0,1]")
    return {"dc_load_w":total,"recommended_psu_w":total*(1+float(margin_percent)/100),"estimated_wall_w":total/float(efficiency)}

def thermal_cooling(power_w, ambient_c, thermal_resistance_c_per_w):
    t=float(ambient_c)+float(power_w)*float(thermal_resistance_c_per_w)
    return {"estimated_temperature_c":t,"delta_c":float(power_w)*float(thermal_resistance_c_per_w)}

def subnet_cidr(address, prefix):
    import ipaddress
    net=ipaddress.ip_network(f"{address}/{int(prefix)}", strict=False)
    return {"network":str(net.network_address),"broadcast":str(net.broadcast_address) if net.version==4 else None,
            "netmask":str(net.netmask),"prefix":net.prefixlen,"total_addresses":net.num_addresses,
            "usable_hosts":max(0,net.num_addresses-2) if net.version==4 and net.prefixlen<31 else net.num_addresses,
            "version":net.version}

def network_bandwidth(size_bytes, bandwidth_mbps):
    b=float(size_bytes); m=float(bandwidth_mbps)
    if b<0 or m<=0: raise ValueError("size_bytes >= 0 and bandwidth_mbps > 0 required")
    return {"seconds":b*8/(m*1e6),"minutes":b*8/(m*1e6)/60}

def transfer_latency(data_bytes, bandwidth_bps, latency_ms=0):
    t=float(data_bytes)*8/float(bandwidth_bps)+float(latency_ms)/1000
    return {"seconds":t,"latency_component_seconds":float(latency_ms)/1000}

def mtu_mss(mtu, ip_version=4, tcp_options_bytes=0, vlan_tags=0):
    ip_header=20 if int(ip_version)==4 else 40
    ethernet_payload=int(mtu)-int(vlan_tags)*4
    mss=ethernet_payload-ip_header-20-int(tcp_options_bytes)
    return {"effective_mtu":ethernet_payload,"tcp_mss":max(0,mss),"assumed_ip_header_bytes":ip_header}

def poe_budget(port_count, watts_per_port, budget_w, reserve_percent=15):
    demand=float(port_count)*float(watts_per_port)
    available=float(budget_w)*(1-float(reserve_percent)/100)
    return {"demand_w":demand,"usable_budget_w":available,"ports_supported":int(available//float(watts_per_port)) if watts_per_port>0 else 0,"within_budget":demand<=available}

def wifi_link_capacity(link_rate_mbps, efficiency=0.65, streams=1):
    return {"estimated_throughput_mbps":float(link_rate_mbps)*float(efficiency)*int(streams),"efficiency_assumption":float(efficiency),"estimate_only":True}

def disk_capacity(drive_count, capacity_each, unit="TB", raid_overhead=0):
    factor={"TB":1e12,"TiB":2**40,"GB":1e9,"GiB":2**30}.get(unit)
    if factor is None: raise ValueError("unit must be TB, TiB, GB, or GiB")
    raw=float(drive_count)*float(capacity_each)*factor
    usable=raw*(1-float(raid_overhead))
    return {"raw_bytes":raw,"usable_bytes":usable,"raw_decimal_TB":raw/1e12,"usable_decimal_TB":usable/1e12}

def raid_redundancy(level, drive_count, drive_size):
    n=int(drive_count); s=float(drive_size)
    level=str(level).upper()
    if level in ("0","RAID0"): usable=n*s; min_drives=2; redundancy=0
    elif level in ("1","RAID1"): usable=s; min_drives=2; redundancy=n-1
    elif level in ("5","RAID5"): usable=(n-1)*s; min_drives=3; redundancy=1
    elif level in ("6","RAID6"): usable=(n-2)*s; min_drives=4; redundancy=2
    elif level in ("10","RAID10"): usable=n*s/2; min_drives=4; redundancy=n//2
    else: raise ValueError("Supported levels: 0, 1, 5, 6, 10")
    return {"usable_capacity":usable if n>=min_drives else 0,"minimum_drives":min_drives,"redundant_drive_equivalents":redundancy,"valid_configuration":n>=min_drives}

def data_copy_time(size_bytes, throughput_mbps):
    return network_bandwidth(size_bytes,throughput_mbps)

def iops_throughput(iops, block_size_bytes):
    b=float(iops)*float(block_size_bytes)
    return {"bytes_per_second":b,"MB_per_second_decimal":b/1e6,"MiB_per_second":b/2**20}

def compression_efficiency(original_bytes, compressed_bytes):
    o,c=float(original_bytes),float(compressed_bytes)
    if o<=0: raise ValueError("original_bytes must be > 0")
    return {"ratio":o/c if c else math.inf,"space_saved_percent":(1-c/o)*100,"size_reduction_bytes":o-c}

def llm_weight_size(parameters_billion, bits_per_parameter, overhead_percent=0):
    base=float(parameters_billion)*1e9*float(bits_per_parameter)/8/1e9
    return {"weight_size_gb_decimal":base,"with_overhead_gb":base*(1+float(overhead_percent)/100)}

def llm_vram_ram(weight_gb, kv_cache_gb, runtime_overhead_gb=1, reserve_percent=10):
    total=sum(map(float,[weight_gb,kv_cache_gb,runtime_overhead_gb]))
    return {"estimated_total_gb":total,"recommended_memory_gb":total*(1+float(reserve_percent)/100)}

def kv_cache(layers, tokens, kv_heads, head_dim, bytes_per_value=2, batch_size=1):
    val=2*int(layers)*int(tokens)*int(kv_heads)*int(head_dim)*int(bytes_per_value)*int(batch_size)
    return {"bytes":val,"GB_decimal":val/1e9,"GiB":val/2**30}

def context_budget(context_limit, system_tokens=0, history_tokens=0, reserved_output_tokens=0, tool_tokens=0):
    used=sum(map(int,[system_tokens,history_tokens,reserved_output_tokens,tool_tokens]))
    return {"used_tokens":used,"remaining_tokens":max(0,int(context_limit)-used),"fits":used<=int(context_limit)}

def token_api_cost(input_tokens, output_tokens, input_price_per_million, output_price_per_million):
    cost=float(input_tokens)*float(input_price_per_million)/1e6+float(output_tokens)*float(output_price_per_million)/1e6
    return {"cost":cost,"currency":"price-unit supplied by user","input_cost":float(input_tokens)*float(input_price_per_million)/1e6,"output_cost":float(output_tokens)*float(output_price_per_million)/1e6}

def quantization(parameters_billion, bits, overhead_percent=5):
    return llm_weight_size(parameters_billion,bits,overhead_percent)

def llm_fit_inference(vram_gb, weight_gb, kv_gb, overhead_gb=1, reserve_percent=10, tokens_per_second=None):
    need=float(weight_gb)+float(kv_gb)+float(overhead_gb)
    usable=float(vram_gb)*(1-float(reserve_percent)/100)
    return {"required_gb":need,"usable_vram_gb":usable,"fits":need<=usable,"estimated_tokens_per_second":tokens_per_second,"fit_assessment":"fits" if need<=usable else "does_not_fit_estimated"}

def algorithm_complexity(n, complexity, coefficient=1):
    funcs={"O(1)":1,"O(log n)":math.log2(max(1,n)),"O(n)":n,"O(n log n)":n*math.log2(max(1,n)),"O(n^2)":n*n,"O(n^3)":n**3,"O(2^n)":2**n}
    if complexity not in funcs: raise ValueError("complexity must be O(1), O(log n), O(n), O(n log n), O(n^2), O(n^3), or O(2^n)")
    return {"relative_operations":float(coefficient)*funcs[complexity],"complexity":complexity,"n":n}

def execution_time(operations, ops_per_second):
    if float(ops_per_second)<=0: raise ValueError("ops_per_second must be > 0")
    return {"seconds":float(operations)/float(ops_per_second)}

def software_memory(elements, bytes_per_element, overhead_bytes=0):
    total=int(elements)*int(bytes_per_element)+int(overhead_bytes)
    return {"bytes":total,"MB_decimal":total/1e6,"MiB":total/2**20}

def code_performance(before_seconds, after_seconds, before_ops=1, after_ops=1):
    b,a=float(before_seconds),float(after_seconds)
    return {"speedup":b/a if a else math.inf,"time_saved_percent":(1-a/b)*100 if b else 0,"normalized_before":b/float(before_ops),"normalized_after":a/float(after_ops)}

def serialization_size(item_count, avg_item_bytes, metadata_bytes=0):
    total=int(item_count)*float(avg_item_bytes)+float(metadata_bytes)
    return {"estimated_bytes":total,"MB_decimal":total/1e6}

def password_key_entropy(alphabet_size, length):
    if int(alphabet_size)<=1 or int(length)<0: raise ValueError("alphabet_size > 1 and length >= 0 required")
    bits=int(length)*math.log2(int(alphabet_size))
    return {"entropy_bits":bits,"search_space":int(alphabet_size)**int(length),"note":"Theoretical entropy assumes independent uniformly random symbols."}

def crypto_strength(key_bits, algorithm_factor=1):
    return {"nominal_bits":float(key_bits),"effective_bits_estimate":float(key_bits)*float(algorithm_factor),"caveat":"Algorithm and implementation may reduce effective security."}

def information_entropy(probabilities):
    p=list(map(float,probabilities))
    if any(x<0 for x in p) or sum(p)<=0: raise ValueError("probabilities must be nonnegative and have positive sum")
    total=sum(p); normalized=[x/total for x in p]
    h=-sum(x*math.log2(x) for x in normalized if x>0)
    return {"entropy_bits":h,"normalized_probabilities":normalized}

def risk_probability(probabilities):
    p=list(map(float,probabilities))
    if any(x<0 or x>1 for x in p): raise ValueError("each probability must be in [0,1]")
    combined=1-math.prod(1-x for x in p)
    return {"combined_probability":combined,"assuming_independent":True}

def infrastructure_cost(components):
    vals=[float(v) for v in components.values()]
    return {"total_per_period":sum(vals),"breakdown":{k:float(v) for k,v in components.items()}}

def scaling_capacity(current_capacity, utilization, target_utilization=0.7):
    u,t=float(utilization),float(target_utilization)
    if not 0<u or not 0<t<=1: raise ValueError("utilization > 0 and target in (0,1]")
    return {"scale_factor":u/t,"capacity_needed":float(current_capacity)*u/t,"current_capacity":float(current_capacity)}

def sla_availability(total_minutes, downtime_minutes):
    total,down=float(total_minutes),float(downtime_minutes)
    if total<=0: raise ValueError("total_minutes must be > 0")
    avail=(1-down/total)*100
    return {"availability_percent":avail,"downtime_percent":down/total*100,"downtime_minutes":down}

def docker_resources(cpu_cores, memory_gb, replicas=1):
    return {"total_cpu_cores":float(cpu_cores)*int(replicas),"total_memory_gb":float(memory_gb)*int(replicas),"replicas":int(replicas)}

def kubernetes_capacity(node_cpu, node_memory_gb, pod_cpu, pod_memory_gb, reserved_cpu=0, reserved_memory_gb=0):
    cpu=max(0,float(node_cpu)-float(reserved_cpu)); mem=max(0,float(node_memory_gb)-float(reserved_memory_gb))
    by_cpu=int(cpu//float(pod_cpu)) if float(pod_cpu)>0 else 0
    by_mem=int(mem//float(pod_memory_gb)) if float(pod_memory_gb)>0 else 0
    return {"pods_by_cpu":by_cpu,"pods_by_memory":by_mem,"max_pods_estimate":min(by_cpu,by_mem)}

def scientific_units(value, from_unit, to_unit):
    units={"m":1,"km":1000,"cm":0.01,"mm":0.001,"kg":1,"g":0.001,"mg":1e-6,"s":1,"min":60,"h":3600,"W":1,"kW":1000,"J":1,"kJ":1000,"Pa":1,"kPa":1000,"L":0.001,"mL":1e-6}
    if from_unit not in units or to_unit not in units: raise ValueError("Supported simple units: m, km, cm, mm, kg, g, mg, s, min, h, W, kW, J, kJ, Pa, kPa, L, mL")
    return {"converted_value":float(value)*units[from_unit]/units[to_unit],"from":from_unit,"to":to_unit}

def statistics(values):
    v=list(map(float,values))
    if not v: raise ValueError("values cannot be empty")
    return {"count":len(v),"mean":stats.mean(v),"median":stats.median(v),"min":min(v),"max":max(v),"stdev_sample":stats.stdev(v) if len(v)>1 else 0.0}

def regression_correlation(x, y):
    x,y=list(map(float,x)),list(map(float,y))
    if len(x)!=len(y) or len(x)<2: raise ValueError("x/y must be same length >= 2")
    xm,ym=stats.mean(x),stats.mean(y)
    ssx=sum((a-xm)**2 for a in x); ssy=sum((b-ym)**2 for b in y)
    slope=sum((a-xm)*(b-ym) for a,b in zip(x,y))/ssx if ssx else 0
    corr=sum((a-xm)*(b-ym) for a,b in zip(x,y))/math.sqrt(ssx*ssy) if ssx and ssy else 0
    return {"slope":slope,"intercept":ym-slope*xm,"correlation_r":corr,"r_squared":corr*corr}

def numerical_error(reference, approximation, tolerance=0):
    r,a=float(reference),float(approximation); err=abs(r-a)
    rel=err/abs(r) if r else None
    return {"absolute_error":err,"relative_error":rel,"within_absolute_tolerance":err<=float(tolerance)}

def mtbf_mttr(mtbf_hours, mttr_hours):
    b,r=float(mtbf_hours),float(mttr_hours)
    if b<0 or r<0: raise ValueError("values must be >= 0")
    return {"availability_fraction":b/(b+r) if b+r else 0,"availability_percent":b/(b+r)*100 if b+r else 0,"mtbf_hours":b,"mttr_hours":r}

def system_reliability(component_reliabilities, mission_time=1):
    vals=list(map(float,component_reliabilities))
    if any(x<0 or x>1 for x in vals): raise ValueError("reliabilities must be in [0,1]")
    return {"series_system_reliability":math.prod(vals),"mission_time":mission_time,"assumes_independent_series_components":True}

def system_utilization(used, capacity):
    if float(capacity)<=0: raise ValueError("capacity must be > 0")
    u=float(used)/float(capacity)
    return {"utilization_percent":u*100,"headroom_percent":max(0,1-u)*100,"over_capacity":u>1}

def log_anomaly_statistics(values, threshold_sigma=3):
    v=list(map(float,values))
    if len(v)<2: raise ValueError("at least two values required")
    mu=stats.mean(v); sd=stats.stdev(v)
    out=[{"index":i,"value":x,"z_score":(x-mu)/sd if sd else 0} for i,x in enumerate(v) if sd and abs((x-mu)/sd)>float(threshold_sigma)]
    return {"mean":mu,"sample_stdev":sd,"anomalies":out,"threshold_sigma":float(threshold_sigma)}

def number_systems(value, base):
    base=int(base)
    if base not in (2,8,10,16): raise ValueError("base must be 2, 8, 10, or 16")
    n=int(value,0) if isinstance(value,str) else int(value)
    return {"decimal":n,"binary":format(n,"b"),"octal":format(n,"o"),"hex":format(n,"X"),"input_base":base}

def digital_units(value, unit, target_unit="bit"):
    factors={"bit":1,"B":8,"KB":8000,"MB":8e6,"GB":8e9,"TB":8e12,"KiB":8192,"MiB":8*2**20,"GiB":8*2**30,"TiB":8*2**40}
    if unit not in factors or target_unit not in factors: raise ValueError("supported units: bit, B, KB, MB, GB, TB, KiB, MiB, GiB, TiB")
    bits=float(value)*factors[unit]
    return {"value":bits/factors[target_unit],"from":unit,"to":target_unit,"bits":bits}

def frequency_period(frequency_hz=None, period_seconds=None):
    if frequency_hz is not None:
        f=float(frequency_hz)
        if f<=0: raise ValueError("frequency must be > 0")
        return {"frequency_hz":f,"period_seconds":1/f}
    if period_seconds is not None:
        t=float(period_seconds)
        if t<=0: raise ValueError("period must be > 0")
        return {"frequency_hz":1/t,"period_seconds":t}
    raise ValueError("provide frequency_hz or period_seconds")

def ohms_law(voltage=None, current=None, resistance=None):
    if voltage is not None and current is not None:
        v,i=float(voltage),float(current); r=v/i if i else None; p=v*i
    elif voltage is not None and resistance is not None:
        v,r=float(voltage),float(resistance); i=v/r if r else None; p=v*i if i is not None else None
    elif current is not None and resistance is not None:
        i,r=float(current),float(resistance); v=i*r; p=v*i
    else: raise ValueError("provide any two of voltage, current, resistance")
    return {"voltage_v":v,"current_a":i,"resistance_ohm":r,"power_w":p}
