# 🔍 Log Analyzer — Security Event Detection Tool

A Python-based log analysis tool that parses structured JSON log files, extracts key security fields, and automatically flags suspicious activity including failed logins and unauthorized privilege changes.

Built as a portfolio project demonstrating SOC analyst fundamentals: log ingestion, field extraction, detection logic, and modular code structure.

---

## 🎯 What This Tool Does

Real SOC analysts spend a significant portion of their time parsing logs and identifying events that matter. This tool automates that triage process by:

- Ingesting JSON-formatted log files (structured like AWS CloudTrail or Windows Event Logs)
- Extracting key fields: timestamp, event name, user, source IP, and status
- Running each event through detection rules to flag suspicious behavior
- Outputting a structured summary for analyst review

---

## 🚨 Detection Rules

| Rule | Event | Condition |
|---|---|---|
| Failed Login | `ConsoleLogin` | Status = `Failed` |
| Privilege Escalation | `AddUserToGroup` | Any occurrence |
| Policy Attachment | `AttachRolePolicy` | Any occurrence |

These patterns map directly to real-world attack techniques documented in the MITRE ATT&CK framework under Initial Access and Privilege Escalation.

---

## 🗂️ Project Structure

```
log-analyzer/
├── analyzer.py          # Main entry point — loads logs and runs analysis
├── detectors.py         # Detection logic — flags suspicious events
├── utils.py             # Field extraction — parses raw log entries
├── sample_logs.json     # Sample log data for testing
└── Test/
    └── test_analyzer.py # Unit tests using pytest
```

---

## ⚙️ How to Run

**Requirements:** Python 3.8+

```bash
# Clone the repository
git clone https://github.com/TheCaptainCJ/log-analyzer.git
cd log-analyzer/Log-Analyzer

# Run the analyzer against the sample logs
python analyzer.py
```

**Expected output:**
```
{'timestamp': '2024-01-01T12:00:00Z', 'eventName': 'ConsoleLogin', 'user': 'alice', 'ip': '10.0.0.1', 'status': 'Failed', 'suspicious': True}
{'timestamp': '2024-01-01T12:05:00Z', 'eventName': 'AddUserToGroup', 'user': 'bob', 'ip': '10.0.0.2', 'status': 'Unknown', 'suspicious': True}
```

---

## 🧪 Running Tests

```bash
pip install pytest
pytest
```

---

## 📋 Sample Log Format

The tool expects JSON logs in the following structure:

```json
[
  {
    "eventTime": "2024-01-01T12:00:00Z",
    "eventName": "ConsoleLogin",
    "userIdentity": {"userName": "alice"},
    "sourceIPAddress": "10.0.0.1",
    "responseElements": {"ConsoleLogin": "Failed"}
  }
]
```

This format is compatible with AWS CloudTrail exported logs.

---

## 🛠️ Skills Demonstrated

- Python scripting and modular code design
- JSON log parsing and field extraction
- Security detection logic aligned with MITRE ATT&CK
- Unit testing with pytest
- SOC analyst workflow: ingest → parse → detect → report

---

## 🔮 Planned Enhancements

- [ ] Output results to CSV for reporting
- [ ] Add threshold-based brute force detection (5+ failed logins from same IP)
- [ ] Integrate with Splunk via HTTP Event Collector
- [ ] Add support for Windows Event Log format

---

## 👨‍💻 Author

**Christopher O'Keefe**
IT Professional | Cybersecurity BAS | CompTIA A+ | ISC2 CC
[LinkedIn](https://linkedin.com/in/christopherokeefe93) | [GitHub](https://github.com/TheCaptainCJ)

> ⚠️ This tool is for educational and authorized use only. Only analyze logs from systems you own or have explicit permission to monitor.
