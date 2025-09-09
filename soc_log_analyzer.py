import re
import datetime

# Sample log data (simulated for SOC project)
logs = [
    "2025-09-08 10:05:23 LOGIN FAILED user=admin ip=192.168.1.20",
    "2025-09-08 10:06:10 LOGIN SUCCESS user=admin ip=192.168.1.20",
    "2025-09-08 10:08:42 LOGIN FAILED user=test ip=45.33.12.90",
    "2025-09-08 10:10:02 MALWARE ALERT file=invoice.pdf ip=103.25.12.45",
    "2025-09-08 10:15:47 LOGIN FAILED user=root ip=45.33.12.90"
]

# Define suspicious patterns
failed_login_pattern = re.compile(r"LOGIN FAILED")
malware_pattern = re.compile(r"MALWARE ALERT")

# Store alerts
alerts = []

for log in logs:
    if failed_login_pattern.search(log):
        alerts.append({"type": "Failed Login", "log": log, "severity": "Medium"})
    elif malware_pattern.search(log):
        alerts.append({"type": "Malware Detected", "log": log, "severity": "High"})

# Generate Incident Response Report
report_name = "incident_report.txt"
with open(report_name, "w") as report:
    report.write("SOC Incident Response Report\n")
    report.write("="*40 + "\n")
    report.write(f"Generated on: {datetime.datetime.now()}\n\n")
    for alert in alerts:
        report.write(f"[{alert['severity']}] {alert['type']} -> {alert['log']}\n")

print(f"✅ Incident Report generated: {report_name}")