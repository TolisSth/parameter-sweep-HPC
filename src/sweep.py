from tools.parser import parse_config
from tools.configGenerator import generate_combinations
from tools.jobWriter import write_job


def main():
    cfg = parse_config("resources/testConfig.yaml")
    runs = generate_combinations(cfg, cubic_only=True)

    for r in runs:
        slurm_path = write_job(cfg, r)
        print(f"Created: {slurm_path}")


if __name__ == "__main__":
    main()

