
import json
import logging
import os
from datetime import datetime

from disk_monitor import check_disk_usage
from network_monitor import check_tcp_connection
from diagnostics import generate_diagnostics
from log_analyzer import analyze_logs

def main() -> None:
    # Set up logging
    os.makedirs("logs", exist_ok=True)
    os.makedirs("reports", exist_ok=True)

    logging.basicConfig(
        filename="logs/monitor.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    logging.info("Monitoring run started.")

    try:
        print("\n================================")
        print("   INFRASTRUCTURE HEALTH MONITOR")
        print("================================")

        print("\nRunning diagnostics...")

        # Load configuration
        with open("config.json", "r") as file:
            config = json.load(file)

        logging.info("Configuration loaded successfully.")

        # Disk monitoring
        disk_config = config["disk_monitoring"]

        disk_results = check_disk_usage(
            warning_threshold=disk_config["warning_threshold"],
            critical_threshold=disk_config["critical_threshold"]
        )

        logging.info(
            "Disk monitoring completed. Status: %s",
            disk_results["status"]
        )

        # Network monitoring
        services = config["network_monitoring"]["services"]

        network_results = []

        for service in services:
            host = service["host"]
            port = service["port"]

            result = check_tcp_connection(host, port)
            network_results.append(result)

            logging.info(
                "Network check completed for %s:%s. Status: %s",
                host,
                port,
                result["status"]
            )

        # Automated diagnostics
        diagnostic_results = generate_diagnostics(
            disk_results,
            network_results
        )

        logging.info(
            "Diagnostics completed. Overall status: %s",
            diagnostic_results["overall_status"]
        )
        # Log analysis
        log_results = analyze_logs("sample_infrastructure.log")

        logging.info(
            "Log analysis completed. Overall status: %s",
            log_results["overall_status"]
        )
        # Build monitoring report
        report = {
            "timestamp": datetime.now().isoformat(),
            "disk": disk_results,
            "network": network_results,
            "diagnostics": diagnostic_results,
            "log_analysis": log_results
        }

        # Display results
        print("\n--- DISK RESULTS ---")
        print(json.dumps(disk_results, indent=4))

        print("\n--- NETWORK RESULTS ---")
        print(json.dumps(network_results, indent=4))

        print("\n--- AUTOMATED DIAGNOSTICS ---")
        print(json.dumps(diagnostic_results, indent=4))

        print("\n--- LOG ANALYSIS RESULTS ---")
        print(json.dumps(log_results, indent=4))

        # Save JSON report
        with open("reports/monitoring_report.json", "w") as file:
            json.dump(report, file, indent=4)

        logging.info("Monitoring report saved successfully.")
        logging.info("Monitoring run completed.")

        print("\nMonitoring report saved successfully.")

    except FileNotFoundError:
        logging.exception("Required file was not found.")
        print("\nERROR: A required file could not be found. Check config.json.")

    except json.JSONDecodeError:
        logging.exception("Configuration file contains invalid JSON.")
        print("\nERROR: config.json contains invalid JSON.")

    except KeyError:
        logging.exception("A required configuration setting is missing.")
        print("\nERROR: A required setting is missing from config.json.")

    except OSError:
        logging.exception("A file or operating system error occurred.")
        print("\nERROR: A file or system operation failed. Check the log.")

    except Exception:
        logging.exception("An unexpected error occurred.")
        print("\nERROR: An unexpected problem occurred. Check logs/monitor.log.")


if __name__ == "__main__":
    main()
