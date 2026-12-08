
import os
from datetime import datetime


def read_report(file_path):

    if not os.path.exists(file_path):
        return "Report not available."

    with open(file_path, "r") as file:
        return file.read()


def generate_case_report():

    output_path = "reports/final_investigation_report.txt"

    log_report = read_report(
        "reports/windows_log_report.txt"
    )

    timeline_report = read_report(
        "reports/incident_reconstruction.txt"
    )

    correlation_report = read_report(
        "reports/correlation_report.txt"
    )

    evidence_hashes = read_report(
        "evidence/evidence_hashes.txt"
    )

    with open(output_path, "w") as report:

        report.write("=" * 60 + "\n")
        report.write("DIGITAL FORENSICS INVESTIGATION REPORT\n")
        report.write("CASE ID: CASE-001\n")
        report.write("=" * 60 + "\n\n")

        report.write("1. CASE INFORMATION\n")
        report.write("Investigation Type: Windows Login Activity Analysis\n")
        report.write("Environment: Simulated Training Environment\n")
        report.write(
            f"Report Generated: {datetime.now().astimezone().isoformat()}\n\n"
        )

        report.write("2. EVIDENCE HASH INVENTORY\n")
        report.write(evidence_hashes + "\n")

        report.write("3. WINDOWS SECURITY LOG ANALYSIS\n")
        report.write(log_report + "\n")

        report.write("4. INCIDENT RECONSTRUCTION\n")
        report.write(timeline_report + "\n")

        report.write("5. CORRELATION ANALYSIS\n")
        report.write(correlation_report + "\n")

        report.write("6. INVESTIGATION CONCLUSION\n")
        report.write(
            "Multiple failed login attempts followed by successful "
            "logins were identified in the simulated dataset.\n"
        )

        report.write(
            "These patterns require further investigation. "
            "The available evidence does not independently establish "
            "unauthorized access or account compromise.\n"
        )

        report.write("\n" + "=" * 60 + "\n")
        report.write("END OF INVESTIGATION REPORT\n")
        report.write("=" * 60 + "\n")

    print("\nFinal investigation report generated successfully!")
    print("Saved at:", output_path)


if __name__ == "__main__":
    generate_case_report()
