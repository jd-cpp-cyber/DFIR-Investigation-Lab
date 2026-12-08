
import csv
from collections import Counter, defaultdict


def analyze_logs(file_path):

    successful = 0
    failed = 0

    failed_accounts = Counter()
    failed_ips = Counter()

    with open(file_path, "r", newline="") as file:

        reader = csv.DictReader(file)

        for event in reader:

            account = event["account"]
            source_ip = event["source_ip"]
            result = event["result"].upper()

            if result == "SUCCESS":
                successful += 1

            elif result == "FAILED":
                failed += 1
                failed_accounts[account] += 1
                failed_ips[source_ip] += 1

    print("\n========== WINDOWS LOG ANALYSIS ==========")

    print("Successful Logins:", successful)
    print("Failed Logins:", failed)

    print("\nFailed Login Attempts by Account:")

    for account, count in failed_accounts.items():
        print(account, ":", count)

    print("\nFailed Login Attempts by Source IP:")

    for ip, count in failed_ips.items():
        print(ip, ":", count)

    report_path = "reports/windows_log_report.txt"

    with open(report_path, "w") as report:

        report.write("WINDOWS SECURITY LOG ANALYSIS\n\n")
        report.write(f"Successful Logins: {successful}\n")
        report.write(f"Failed Logins: {failed}\n\n")

        report.write("Failed Attempts by Account:\n")

        for account, count in failed_accounts.items():
            report.write(f"{account}: {count}\n")

        report.write("\nFailed Attempts by Source IP:\n")

        for ip, count in failed_ips.items():
            report.write(f"{ip}: {count}\n")

    print("\nReport saved to:", report_path)
    print("===========================================")


analyze_logs("evidence/windows_security_events.csv")
