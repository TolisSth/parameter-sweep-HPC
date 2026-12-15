from pathlib import Path


def write_job(cfg: dict, run: dict, template_path: str = "resources/job.slurm.template") -> Path:
    # 1. Δημιουργία φακέλου για το συγκεκριμένο run (με resolve() για absolute path στο Slurm)
    job_name = f"n{run['nodes']}_tpn{run['ntasks_per_node']}_grid{run['nx']}x{run['ny']}x{run['nz']}_rep{run['rep']}"
    run_dir = (Path(cfg["output_dir"]) / cfg["exp_name"] / job_name).resolve()
    run_dir.mkdir(parents=True, exist_ok=True)

    # 2. Διάβασμα του template
    template_text = Path(template_path).read_text(encoding="utf-8")

    # 3. Αντικατάσταση των placeholders του template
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

    # 4. Αποθήκευση του τελικού slurm script
    slurm_file = run_dir / "job.slurm"
    slurm_file.write_text(script_content, encoding="utf-8")

    return slurm_file

