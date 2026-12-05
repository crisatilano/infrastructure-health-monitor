from typing import Any
def generate_diagnostics(
    disk_results: dict[str, Any],
    network_results: list[dict[str, Any]]
) -> dict[str, Any]:

    findings = []

    # Analyze disk health
    disk_status = disk_results["status"]
    disk_usage = disk_results["usage_percent"]

    if disk_status == "CRITICAL":

        findings.append({
            "component": "DISK",
            "severity": "CRITICAL",
            "message": (
                f"Disk capacity critically high: "
                f"{disk_usage}% used."
            ),
            "recommendation": (
                "Investigate large files, remove unnecessary data, "
                "or expand storage immediately."
            )
        })

    elif disk_status == "WARNING":

        findings.append({
            "component": "DISK",
            "severity": "WARNING",
            "message": (
                f"Disk capacity approaching limit: "
                f"{disk_usage}% used."
            ),
            "recommendation": (
                "Review storage consumption and identify "
                "files that can be removed or archived."
            )
        })

    # Analyze network connectivity
    for service in network_results:

        if service["status"] == "UNAVAILABLE":

            findings.append({
                "component": "NETWORK",
                "severity": "WARNING",
                "message": (
                    f"Service unavailable: "
                    f"{service['host']}:{service['port']}"
                ),
                "recommendation": (
                    f"Check whether the service on port "
                    f"{service['port']} is running. "
                    "Verify network connectivity and firewall settings."
                )
            })

    # Count detected issues
    issue_count = len(findings)

    critical_count = sum(
        1 for finding in findings
        if finding["severity"] == "CRITICAL"
    )

    warning_count = sum(
        1 for finding in findings
        if finding["severity"] == "WARNING"
    )

    # Determine overall system health
    if critical_count > 0:
        overall_status = "CRITICAL"

    elif warning_count > 0:
        overall_status = "WARNING"

    else:
        overall_status = "HEALTHY"

    return {
        "overall_status": overall_status,
        "issue_count": issue_count,
        "critical_count": critical_count,
        "warning_count": warning_count,
        "findings": findings
    }
