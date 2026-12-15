import subprocess
import time
from pathlib import Path
from tools.parser import parse_config
from tools.configGenerator import generate_combinations
from tools.jobWriter import write_job


def get_active_jobs_count() -> int:
    """Επιστρέφει πόσα δικά σου jobs τρέχουν ή περιμένουν στο Slurm."""
    res = subprocess.run(
        ["squeue", "-u", "$USER", "-h"],
        shell=True,
        capture_output=True,
        text=True,
    )
    lines = [line for line in res.stdout.strip().splitlines() if line]
    return len(lines)


def submit_job(slurm_path: Path) -> str:
    """Κάνει submit ένα job.slurm και επιστρέφει το Job ID."""
    res = subprocess.run(
        ["sbatch", str(slurm_path)],
        capture_output=True,
        text=True,
        check=True,
    )
    return res.stdout.strip().split()[-1]


def main():
    cfg = parse_config("resources/testConfig.yaml")
    runs = generate_combinations(cfg, cubic_only=True)
    max_in_queue = 20  # Μέγιστα ταυτόχρονα jobs στην ουρά του Slurm

    print(f"Ξεκινάει το sweep για {len(runs)} πειράματα...")

    for i, run in enumerate(runs, start=1):
        # 1. Δημιουργία φακέλου & job.slurm
        slurm_path = write_job(cfg, run)

        # 2. Έλεγχος ουράς: αν έχεις ήδη >= 20 jobs, περίμενε 10 δευτερόλεπτα
        while get_active_jobs_count() >= max_in_queue:
            time.sleep(10)

        # 3. Υποβολή στο Slurm
        job_id = submit_job(slurm_path)
        print(f"[{i}/{len(runs)}] Submitted {slurm_path.parent.name} -> Job ID: {job_id}")


if __name__ == "__main__":
    main()

