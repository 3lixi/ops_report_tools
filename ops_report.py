from pathlib import Path
from log_processing import process_logs

LOG_PATH = Path("clean_logs_l4.txt")
JSON_OUT = Path("summary_l4.json")
REPORT_OUT = Path("incident_report_l4.txt")

if not LOG_PATH.exists():
    print("ERROR: clean_logs_l4.txt not found.")
    exit(1)

# Process logs: returns counts and sample ERRORs
level_counts, service_counts, error_samples = process_logs(LOG_PATH)

# Write JSON summary
import json
summary = {"level_counts": level_counts, "service_counts": service_counts}
with JSON_OUT.open("w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2)
print(f"Wrote JSON summary to {JSON_OUT}")

# Write human-readable report
sorted_services = sorted(service_counts.items(), key=lambda x: x[1], reverse=True)
report_lines = ["INCIDENT MINI-REPORT\n"]
for lvl in ["INFO", "WARN", "ERROR"]:
    report_lines.append(f"{lvl}: {level_counts.get(lvl,0)}")
report_lines.append("\nTop services:")
for svc, count in sorted_services:
    report_lines.append(f"{svc}: {count}")
report_lines.append("\nSample ERROR logs:")
report_lines.extend(error_samples)

with REPORT_OUT.open("w", encoding="utf-8") as f:
    f.write("\n".join(report_lines))
print(f"Wrote human-readable report to {REPORT_OUT}")
