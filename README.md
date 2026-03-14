# Ops Report Tools

Python scripts for analyzing clean log files and generating operational summaries.

## Overview

This project processes clean log files (`clean_logs_l4.txt`) to produce:

1. **JSON Summary** – machine-readable counts of logs by level and service (`summary_l4.json`) for dashboards and monitoring tools.  
2. **Human-Readable Incident Report** – text summary with counts, top services, and sample ERROR logs (`incident_report_l4.txt`) for tickets, Slack, or email.

## Features

- Counts log entries per **level** (INFO, WARN, ERROR).  
- Counts log entries per **service** (api, db, auth, etc.).  
- Extracts **sample ERROR logs** for quick troubleshooting.  
- Safe line-by-line processing; skips invalid or malformed entries.  

## Usage

1. Place your clean log file `clean_logs_l4.txt` in the same folder as `ops_report.py`.  
2. Run the main script:

```bash
python ops_report.py
Outputs will be generated:

summary_l4.json – JSON summary for dashboards or tools.

incident_report_l4.txt – human-readable incident mini-report.

Sample JSON Output
{
  "level_counts": {"INFO": 2, "WARN": 1, "ERROR": 3},
  "service_counts": {"api": 3, "db": 2}
}
Sample Incident Report
INCIDENT MINI-REPORT

INFO: 2
WARN: 1
ERROR: 3

Top services:
api: 3
db: 2

Sample ERROR logs:
2026-02-05 08:11:20 | ERROR | api | Unhandled exception
...
Requirements
Python 3.10+

Standard library only (json, os, etc.)
