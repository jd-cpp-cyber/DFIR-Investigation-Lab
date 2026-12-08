
import os
from datetime import datetime


def analyze_file(file_path):

    if not os.path.isfile(file_path):
        print("Error: File not found!")
        return

    file_info = os.stat(file_path)

    metadata = {
        "File Name": os.path.basename(file_path),
        "File Extension": os.path.splitext(file_path)[1],
        "File Size": f"{file_info.st_size} bytes",
        "Last Modified": datetime.fromtimestamp(
            file_info.st_mtime
        ).astimezone().isoformat(),
        "Last Accessed": datetime.fromtimestamp(
            file_info.st_atime
        ).astimezone().isoformat()
    }

    print("\n========== FILE METADATA ==========")

    for key, value in metadata.items():
        print(f"{key}: {value}")

    print("===================================")

    report_path = "reports/metadata_report.txt"

    with open(report_path, "a") as report:
        report.write("\n========== FILE METADATA ==========\n")

        for key, value in metadata.items():
            report.write(f"{key}: {value}\n")

        report.write("===================================\n")

    print("Metadata report saved to:", report_path)


file_path = input("Enter evidence file path: ")
analyze_file(file_path)
