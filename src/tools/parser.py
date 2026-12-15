import yaml 
from pathlib import Path

def parse_config(filepath: str = "testConfig.yaml") -> dict:
    path = Path(filepath)
    if not path.is_file():
        raise FileNotFoundError(f"Δεν βρέθηκε το αρχείο: {filepath}")

    with path.open("r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    return {
        # Experiment
        "exp_name": data["experiment"]["name"],
        "output_dir": data["experiment"]["outputDir"],
        "repetitions": data["experiment"]["repetitions"],
        
        # Cluster
        "max_nodes": data["cluster"]["maxNodes"],
        "cores_per_node": data["cluster"]["coresPerNode"],
        
        # Benchmark
        "binary": data["benchmark"]["binary"],
        
        # Sweep -> Resources
        "max_ntasks": data["sweep"]["resources"]["maxNtasks"],
        "max_ntasks_per_node": data["sweep"]["resources"]["maxNtasksPerNode"],
        "max_cpus_per_task": data["sweep"]["resources"]["maxCPUsPerTask"],
        
        # Sweep -> Problem Parameters
        "max_nx": data["sweep"]["problemParameters"]["maxNx"],
        "max_ny": data["sweep"]["problemParameters"]["maxNy"],
        "max_nz": data["sweep"]["problemParameters"]["maxNz"],
        "step": data["sweep"]["problemParameters"]["step"],
    }
