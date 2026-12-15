import itertools

def generate_combinations(cfg: dict, cubic_only: bool = True):
    nodes = range(1, cfg["max_nodes"] + 1)
    ntasks_per_node = range(1, cfg["max_ntasks_per_node"] + 1)
    cpus_per_task = range(1, cfg["max_cpus_per_task"] + 1)
    
    nx = range(cfg["step"], cfg["max_nx"] + 1, cfg["step"])
    ny = range(cfg["step"], cfg["max_ny"] + 1, cfg["step"])
    nz = range(cfg["step"], cfg["max_nz"] + 1, cfg["step"])
    reps = range(1, cfg["repetitions"] + 1)

    runs = []

    for n, tpn, cpt, x, y, z, rep in itertools.product(
        nodes, ntasks_per_node, cpus_per_task, nx, ny, nz, reps
    ):
        if tpn * cpt > cfg["cores_per_node"]:
            continue
        if n * tpn > cfg["max_ntasks"]:
            continue
        if cubic_only and not (x == y == z):
            continue

        runs.append({
            "nodes": n,
            "ntasks_per_node": tpn,
            "total_ntasks": n * tpn,
            "cpus_per_task": cpt,
            "nx": x, "ny": y, "nz": z,
            "rep": rep,
        })

    return runs

