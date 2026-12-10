from math import floor

import src.utils.math_models as m

from src.config import CONFIG_DICT


def get_raw_status_number(
    cpu: float | int,
    ram: float | int,
    disk: float | int
) -> float | int:

    def normalize_cpu() -> float | int:
        return m.exponential(cpu, a=350, k=3) / 100

    def normalize_ram() -> float | int:
        return m.exponential(ram, a=400, k=3) / 100

    def normalize_disk() -> float | int:
        return m.exponential(disk, a=500, k=3.5) / 100

    cpu_gain = normalize_cpu()
    ram_gain = normalize_ram()
    disk_gain = normalize_disk()

    return cpu_gain + ram_gain + disk_gain


def classify(raw_status_number: float | int) -> str:
    raw_status_sum = floor(raw_status_number)
    levels = CONFIG_DICT["resource_usage_levels"]

    return (
        levels["critical"]
        if raw_status_sum >= 6
        else levels["warning"]
        if raw_status_sum >= 3
        else levels["normal"]
    )