from tools.parser import parse_config
from tools.configGenerator import generate_combinations

cfg = parse_config("resources/testConfig.yaml")
generate_combinations = generate_combinations(cfg)

print(generate_combinations)
