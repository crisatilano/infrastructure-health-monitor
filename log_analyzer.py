import re
from collections import Counter


def analyze_logs(file_path: str) -> dict[str, int | str]:
    """
    Analyze a log file and count events by severity level.

    Identifies ERROR, WARNING, CRITICAL, and FAILED
    based on the actual log severity field.
    """

    keywords = ["ERROR", "WARNING", "CRITICAL", "FAILED"]
    counts = Counter()

    total_lines = 0

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            total_lines += 1

            match = re.search(
                r"(?:^|\s-\s)(ERROR|WARNING|CRITICAL|FAILED)(?:\s-\s|$)",
                line.upper()
            )

            if match:
                counts[match.group(1)] += 1

    critical_count = (
        counts["CRITICAL"] + counts["ERROR"] + counts["FAILED"]
    )

    warning_count = counts["WARNING"]

    if critical_count > 0:
        overall_status = "CRITICAL"
    elif warning_count > 0:
        overall_status = "WARNING"
    else:
        overall_status = "HEALTHY"

    return {
        "total_lines": total_lines,
        "error_count": counts["ERROR"],
        "warning_count": counts["WARNING"],
        "critical_count": counts["CRITICAL"],
        "failed_count": counts["FAILED"],
        "overall_status": overall_status
    }