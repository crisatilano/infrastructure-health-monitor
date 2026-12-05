\# Infrastructure Health Monitor



A Python-based infrastructure monitoring utility that performs automated disk-capacity monitoring, TCP service availability checks, and system diagnostics.



\## Features



\- \*\*Disk Monitoring:\*\* Tracks disk usage and identifies healthy, warning, and critical storage conditions.

\- \*\*Network Monitoring:\*\* Tests TCP connectivity to configured hosts and ports.

\- \*\*Configurable Thresholds:\*\* Uses JSON configuration to define disk warning and critical thresholds.

\- \*\*Automated Diagnostics:\*\* Identifies infrastructure issues and provides recommended troubleshooting actions.

\- \*\*JSON Reporting:\*\* Generates structured monitoring reports.

\- \*\*Logging:\*\* Records monitoring activity, system status, and errors.

\- \*\*Exception Handling:\*\* Handles missing files, invalid JSON, configuration errors, and unexpected failures.

\- \*\*Unit Testing:\*\* Includes automated tests covering disk monitoring, network connectivity, and diagnostic behavior.



\## Technologies



\- Python 3

\- JSON

\- TCP Networking

\- Python Logging

\- Unit Testing (`unittest`)

\- Git



\## Project Structure



```text

infrastructure-monitor/

├── monitor.py

├── disk\_monitor.py

├── network\_monitor.py

├── diagnostics.py

├── config.json

├── logs/

├── reports/

└── tests/

&#x20;   ├── test\_disk.py

&#x20;   ├── test\_network.py

&#x20;   └── test\_diagnostics.py

```



\## How to Run



1\. Install Python 3.

2\. Clone the repository.

3\. Open a terminal in the project directory.

4\. Run:



```powershell

python monitor.py

```



The application reads monitoring settings from `config.json`, performs disk and network checks, generates diagnostic findings, and saves a JSON report to `reports/monitoring\_report.json`.



\## Running Tests



Run the complete automated test suite:



```powershell

python -m unittest discover -s tests -v

```



The test suite covers disk health conditions, TCP connectivity, and automated diagnostic results.



\## Output



\- `reports/monitoring\_report.json` — Structured infrastructure monitoring results.

\- `logs/monitor.log` — Monitoring activity and error records.



\## Project Purpose



Developed to demonstrate practical Python programming, infrastructure monitoring, network diagnostics, automated testing, structured reporting, and error handling.



