import os
from pathlib import Path


def write_job(cfg: dict, run: dict, template_path: str = "resources/job.slurm.template") -> Path:
    job_name = f"n{run['nodes']}_tpn{run['ntasks_per_node']}_grid{run['nx']}x{run['ny']}x{run['nz']}_rep{run['rep']}"
    
    # Χρησιμοποιούμε os.path.abspath αντί για .resolve() ώστε να κρατάει το /nfs/home/...
    run_dir = Path(os.path.abspath(Path(cfg["output_dir"]) / cfg["exp_name"] / job_name))
    run_dir.mkdir(parents=True, exist_ok=True)

    template_text = Path(template_path).read_text(encoding="utf-8")

    script_content = template_text.format(
        job_name=job_name,
        nodes=run["nodes"],
        ntasks=run["total_ntasks"],
        tpn=run["ntasks_per_node"],
        cpt=run["cpus_per_task"],
        worker_run_dir=str(run_dir),
        binary=cfg["binary"],
        nx=run["nx"],
        ny=run["ny"],
        nz=run["nz"],
    )

    slurm_file = run_dir / "job.slurm"
    slurm_file.write_text(script_content, encoding="utf-8")

    return slurm_file

