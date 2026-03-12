import json
from detectors import is_suspicious_event
from utils import extract_fields

def analyze_logs(file_path):
    with open(file_path, "r") as f:
        logs = json.load(f)

    results = []

    for entry in logs:
        parsed = extract_fields(entry)
        parsed["suspicious"] = is_suspicious_event(parsed)
        results.append(parsed)

    return results

if __name__ == "__main__":
    output = analyze_logs("sample_logs.json")
    for event in output:
        print(event)