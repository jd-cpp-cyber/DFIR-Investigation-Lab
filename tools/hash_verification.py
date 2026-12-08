
import hashlib
import os


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        while True:
            data = file.read(4096)

            if not data:
                break

            sha256.update(data)

    return sha256.hexdigest()


def main():
    file_path = input("Enter evidence file path: ")

    if os.path.isfile(file_path):
        file_hash = calculate_hash(file_path)

        print("\n========== EVIDENCE REPORT ==========")
        print("Evidence File:", file_path)
        print("SHA-256 Hash:", file_hash)
        print("Integrity Status: Hash generated successfully")

        report_path = "evidence/evidence_hashes.txt"

        with open(report_path, "a") as report:
            report.write(
                f"{file_path} | SHA-256: {file_hash}\n"
            )

        print("Hash saved to:", report_path)
        print("=====================================")

    else:
        print("Error: Evidence file not found!")


if __name__ == "__main__":
    main()
