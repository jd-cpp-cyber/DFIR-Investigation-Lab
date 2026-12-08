
import os
from datetime import datetime


def create_timeline(folder_path):

    if not os.path.isdir(folder_path):
        print("Error: Evidence folder not found!")
        return

    events = []

    for root, dirs, files in os.walk(folder_path):

        for filename in files:

            file_path = os.path.join(root, filename)
            file_info = os.stat(file_path)

            modified_time = datetime.fromtimestamp(
                file_info.st_mtime
            ).astimezone()

            events.append({
                "File": filename,
                "Modified": modified_time.isoformat(),
                "Path": file_path
            })

    events.sort(key=lambda event: event["Modified"])

    print("\n========== FORENSIC TIMELINE ==========")

    for event in events:
        print(
            event["Modified"],
            "|",
            event["File"],
            "|",
            event["Path"]
        )

    print("=======================================")

    report_path = "reports/timeline_report.txt"

    with open(report_path, "w") as report:

        report.write("FORENSIC INVESTIGATION TIMELINE\n\n")

        for event in events:
            report.write(
                f'{event["Modified"]} | '
                f'{event["File"]} | '
                f'{event["Path"]}\n'
            )

    print("Timeline saved to:", report_path)


folder_path = input("Enter evidence folder path: ")
create_timeline(folder_path)
