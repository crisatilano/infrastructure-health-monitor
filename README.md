# Infrastructure Health Monitor

A modular Python-based infrastructure monitoring application that performs automated disk utilization checks, TCP network connectivity testing, diagnostic classification, and log-file analysis.

The application collects monitoring data, identifies potential infrastructure issues, generates diagnostic recommendations, and produces structured JSON reports.

## Features

- **Disk Monitoring:** Measures disk capacity, used space, free space, and utilization percentage.
- **Network Monitoring:** Tests TCP connectivity to configured hosts and ports using Python socket programming.
- **Configurable Thresholds:** Uses JSON configuration to define disk warning and critical utilization thresholds.
- **Automated Diagnostics:** Evaluates monitoring results, classifies issues by severity, and generates troubleshooting recommendations.
- **Log Analysis:** Uses regular expressions to identify and count ERROR, WARNING, CRITICAL, and FAILED events in log files.
- **JSON Reporting:** Combines monitoring results, diagnostic findings, and log analysis into structured JSON reports.
- **Application Logging:** Records monitoring activity and application errors.
- **Exception Handling:** Handles missing files, invalid JSON, configuration errors, operating system errors, and unexpected exceptions.
- **Unit Testing:** Includes 15 automated tests covering disk monitoring, network connectivity, diagnostic classification, and log analysis.

## Architecture

The application uses a modular architecture in which each Python module performs a specific responsibility.

```mermaid
flowchart TD
    A[config.json] --> B[monitor.py]
    B --> C[disk_monitor.py]
    B --> D[network_monitor.py]
    C --> E[diagnostics.py]
    D --> E
    B --> F[log_analyzer.py]
    E --> G[JSON Report]
    F --> G
    G --> H[reports/]
    B --> I[logs/]
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `monitor.py` | Main application controller; coordinates monitoring and reporting |
| `disk_monitor.py` | Collects disk utilization statistics and determines storage health |
| `network_monitor.py` | Tests TCP connectivity to configured endpoints |
| `diagnostics.py` | Evaluates monitoring results and generates diagnostic findings |
| `log_analyzer.py` | Analyzes log files and classifies severity events |
| `config.json` | Stores monitoring thresholds and network service configurations |

## Technologies

- Python 3.13
- JSON
- TCP/IP and socket programming
- Regular expressions
- Python logging
- Unit testing (`unittest`)
- PowerShell
- Git and GitHub

The application uses Python's standard library and does not require third-party Python packages.

## Project Structure
```text
infrastructure-health-monitor/
│
├── config.json
├── diagnostics.py
├── disk_monitor.py
├── log_analyzer.py
├── monitor.py
├── network_monitor.py
├── sample_infrastructure.log
├── README.md
├── .gitignore
├── monitoring-results.png
├── unit-test.png
├── test_diagnostics.py
├── test_disk.py
├── test_log_analyzer.py
└── test_network.py
```

Generated application logs and monitoring reports are excluded from the repository.

## Monitoring Configuration

Monitoring settings are defined in `config.json`.

Example disk thresholds:

| Threshold | Utilization | Classification |
|---|---:|---|
| Warning | 85% | WARNING |
| Critical | 95% | CRITICAL |
| Below warning | Below 85% | HEALTHY |

Network monitoring endpoints are also configurable through JSON, allowing the application to test different hosts and TCP ports without changing the monitoring logic.

## Diagnostic Logic

The diagnostics module evaluates disk and network monitoring results.

It assigns severity classifications and generates findings with recommended troubleshooting actions.

Example:

- A disk utilization value at or above the critical threshold produces a CRITICAL finding.
- A disk utilization value at or above the warning threshold produces a WARNING finding.
- An unavailable configured TCP endpoint produces a network WARNING finding.

These thresholds and severity classifications are configurable project policies, not universal infrastructure standards.

## Log Analysis

The log analyzer processes log files line by line and uses regular expressions to identify severity fields.

It tracks four event classifications:

- ERROR
- WARNING
- CRITICAL
- FAILED

The analyzer distinguishes actual severity fields from matching words inside log messages to prevent false-positive counts.

Overall log status is determined by the following policy:

- ERROR, CRITICAL, or FAILED events result in CRITICAL status.
- WARNING events without critical events result in WARNING status.
- No warning or critical events result in HEALTHY status.

The included `sample_infrastructure.log` contains simulated log entries for testing and demonstration purposes.

## Installation and Execution

### Requirements

- Python 3.13 or compatible Python 3 version.
- Windows development environment (currently tested on Windows).
- No external Python packages required.

### Clone the Repository

```bash
git clone https://github.com/crisatilano/infrastructure-health-monitor.git
```

Navigate into the project directory:

```bash
cd infrastructure-health-monitor
```

### Run the Application

```bash
python monitor.py
```

The application performs the following operations:

1. Loads monitoring configuration.
2. Checks local disk utilization.
3. Tests configured TCP connections.
4. Generates automated diagnostic findings.
5. Analyzes the sample infrastructure log.
6. Saves a structured JSON monitoring report.

### Run Automated Tests

Execute the complete test suite:

```bash
python -m unittest discover -v
```

The current test suite contains 15 tests covering disk monitoring, network connectivity, diagnostic classification, and log analysis.

## Example Monitoring Results

A successful application execution produced the following results:

| Monitoring Component | Result |
|---|---|
| Disk utilization | 57.94% |
| Disk health | HEALTHY |
| Google TCP port 443 | AVAILABLE |
| Google TCP port 80 | AVAILABLE |
| Localhost TCP port 9999 | UNAVAILABLE |
| Diagnostic status | WARNING |
| Diagnostic issues | 1 |
| Log lines analyzed | 8 |
| Log severity events | 4 |
| Log analysis status | CRITICAL |

The unavailable localhost endpoint is intentionally configured as a negative connectivity test.

The diagnostic status and log analysis status are evaluated independently.

## Output

The application generates the following runtime files:

- `reports/monitoring_report.json` — Structured monitoring results, diagnostic findings, timestamps, and log analysis.
- `logs/monitor.log` — Application execution events and error records.

Generated output files are excluded from version control.

## Current Limitations

The current implementation focuses on foundational infrastructure monitoring capabilities.

It currently supports:

- Local Windows disk utilization monitoring.
- Configured TCP endpoint connectivity checks.
- Automated diagnostic classification.
- File-based log severity analysis.
- JSON report generation.

The current implementation does not yet include remote server disk monitoring, CPU or RAM monitoring, continuous monitoring, automated alert delivery, or a web dashboard.

TCP connectivity checks verify whether a connection can be established; they do not independently verify application-level service health.

## Future Enhancements

Potential development improvements include:

- CPU and memory utilization monitoring.
- Remote infrastructure monitoring.
- Configurable log-file sources.
- Scheduled monitoring intervals.
- Automated email or notification alerts.
- Historical monitoring data and database integration.
- Web-based infrastructure monitoring dashboard.
- Cross-platform validation on Linux.

## Project Purpose

Developed as an independent software engineering project to demonstrate practical Python development, infrastructure monitoring, network diagnostics, automated troubleshooting, log analysis, structured reporting, exception handling, and software validation through unit testing.

## Project Screenshots

### Infrastructure Health Monitor

![Monitoring Results](monitoring-results.png)

### Automated Unit Tests

![Unit Test Results](unit-test.png)
