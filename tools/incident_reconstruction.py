
import csv
from datetime import datetime


def reconstruct_incident(file_path):

    events = []

    with open(file_path, "r", newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:

            timestamp = datetime.strptime(
                row["timestamp"],
                "%Y-%m-%d %H:%M:%S"
            )

            events.append({
                "timestamp": timestamp,
                "event_id": row["event_id"],
                "account": row["account"],
                "source_ip": row["source_ip"],
                "result": row["result"]
            })

    events.sort(key=lambda event: event["timestamp"])

    report_path = "reports/incident_reconstruction.txt"

    print("\n========== INCIDENT RECONSTRUCTION ==========")

    with open(report_path, "w") as report:

        report.write("CASE 001 - INCIDENT RECONSTRUCTION\n\n")

        for event in events:

            line = (
                f'{event["timestamp"]} | '
                f'{event["account"]} | '
                f'{event["source_ip"]} | '
                f'{event["result"]} | '
                f'Event ID: {event["event_id"]}'
            )

            print(line)
            report.write(line + "\n")

    print("\nReport saved:", report_path)
    print("=============================================")


reconstruct_incident("evidence/windows_security_events.csv")
