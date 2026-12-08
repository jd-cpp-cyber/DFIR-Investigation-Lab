
import csv
from datetime import datetime, timedelta


def analyze_correlation(file_path):

    events = []

    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            events.append({
                "timestamp": datetime.strptime(
                    row["timestamp"],
                    "%Y-%m-%d %H:%M:%S"
                ),
                "account": row["account"],
                "source_ip": row["source_ip"],
                "result": row["result"].upper()
            })

    events.sort(key=lambda event: event["timestamp"])

    report_path = "reports/correlation_report.txt"

    findings = []

    for success in events:

        if success["result"] != "SUCCESS":
            continue

        window_start = success["timestamp"] - timedelta(minutes=10)

        previous_failures = [
            event for event in events
            if event["account"] == success["account"]
            and event["result"] == "FAILED"
            and window_start <= event["timestamp"] < success["timestamp"]
        ]

        if previous_failures:

            same_ip = any(
                event["source_ip"] == success["source_ip"]
                for event in previous_failures
            )

            findings.append({
                "account": success["account"],
                "success_time": success["timestamp"],
                "success_ip": success["source_ip"],
                "failed_count": len(previous_failures),
                "same_ip": same_ip
            })

    with open(report_path, "w") as report:

        report.write("CASE 001 - CORRELATION ANALYSIS\n\n")

        if not findings:
            report.write("No matching patterns found.\n")

        for item in findings:

            ip_status = (
                "Matching source IP observed"
                if item["same_ip"]
                else "Different source IP observed"
            )

            result = (
                f'Account: {item["account"]}\n'
                f'Previous failed attempts: {item["failed_count"]}\n'
                f'Success time: {item["success_time"]}\n'
                f'Success source IP: {item["success_ip"]}\n'
                f'IP comparison: {ip_status}\n'
                f'Assessment: Requires further investigation\n'
                f'----------------------------------------\n'
            )

            print(result)
            report.write(result)

    print("Correlation report saved:", report_path)


analyze_correlation("evidence/windows_security_events.csv")
