# SOC Incident Response Simulation

This project simulates a **Security Operations Center (SOC)** workflow using Python.  

## Features
- Analyzes simulated security logs  
- Detects suspicious activities (failed logins, malware alerts)  
- Categorizes incidents by severity (High/Medium)  
- Generates an **Incident Response Report**  

## Files
- `soc_log_analyzer.py` → Main script  
- `incident_report.txt` → Sample report output  

## How to Run
```bash
python soc_log_analyzer.py
```

## Example Output
```
[Medium] Failed Login -> 2025-09-08 10:05:23 LOGIN FAILED user=admin ip=192.168.1.20
[High] Malware Detected -> 2025-09-08 10:10:02 MALWARE ALERT file=invoice.pdf ip=103.25.12.45
```

---
👩‍💻 Created by **Nency Shah**  
