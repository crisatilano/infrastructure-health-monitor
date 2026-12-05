import shutil


def check_disk_usage(
    path: str = "C:\\",
    warning_threshold: float = 85,
    critical_threshold: float = 95
) -> dict[str, str | float]:

    total, used, free = shutil.disk_usage(path)

    usage_percent = (used / total) * 100

    if usage_percent >= critical_threshold:
        status = "CRITICAL"
    elif usage_percent >= warning_threshold:
        status = "WARNING"
    else:
        status = "HEALTHY"

    return {
        "path": path,
        "total_gb": round(total / (1024 ** 3), 2),
        "used_gb": round(used / (1024 ** 3), 2),
        "free_gb": round(free / (1024 ** 3), 2),
        "usage_percent": round(usage_percent, 2),
        "status": status
    }


if __name__ == "__main__":
    result = check_disk_usage()

    print("\n--- DISK MONITORING RESULTS ---")

    for key, value in result.items():
        print(f"{key}: {value}")