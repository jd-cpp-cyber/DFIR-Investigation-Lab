
# DFIR Investigation Lab

A Python-based Digital Forensics and Incident Response (DFIR)
project built in Kali Linux.

This project simulates a Windows login security investigation.
It analyzes synthetic authentication logs, identifies unusual
login patterns, reconstructs events, and generates investigation
reports.

## Project Objectives

- Calculate SHA-256 hashes for digital evidence.
- Analyze file metadata.
- Build a basic forensic timeline.
- Analyze Windows login events.
- Reconstruct incident activity.
- Correlate failed and successful login attempts.
- Generate an automated investigation report.

## Technologies Used

- Python 3
- Kali Linux
- Linux Command Line
- CSV Processing
- SHA-256 Hashing
- Git and GitHub

## Project Structure

```text
DFIR-Investigation-Lab/
├── Case-001/
│   ├── case_overview.txt
│   ├── evidence_inventory.txt
│   ├── chain_of_custody.txt
│   ├── investigation_notes.txt
│   └── findings/
├── evidence/
├── reports/
├── screenshots/
├── tools/
├── .gitignore
└── README.md
```

## Implemented Tools

| Tool | Purpose |
|---|---|
| hash_verification.py | SHA-256 evidence hashing |
| metadata_analyzer.py | File metadata analysis |
| timeline_analyzer.py | File modification timeline |
| windows_log_analyzer.py | Login event analysis |
| incident_reconstruction.py | Chronological event reconstruction |
| correlation_analyzer.py | Authentication pattern correlation |
| case_report_generator.py | Automated report generation |

## Investigation Workflow

1. Prepare simulated forensic evidence.
2. Calculate SHA-256 hashes.
3. Analyze file metadata.
4. Generate a preliminary file timeline.
5. Analyze Windows login events.
6. Reconstruct the event sequence.
7. Correlate authentication patterns.
8. Generate the final investigation report.
9. Document evidence handling and findings.

## Sample Findings

The synthetic dataset contains:

- 4 successful login events.
- 4 failed login events.
- 3 failed attempts for employee01 followed by a successful login from the same IP.
- 1 failed attempt for employee02 followed by a successful login from a different IP.

These patterns are investigation leads, not proof of unauthorized access.

## Evidence Integrity

SHA-256 hashes are recorded in the evidence inventory.
Current hashes were compared against the recorded reference
values and matched during verification.

## Limitations

- Uses synthetic training data.
- Processes CSV login events, not raw Windows EVTX files.
- Does not independently establish account compromise.
- File timeline analysis currently uses modification timestamps.
- Hash comparison depends on previously recorded reference hashes.

## Future Improvements

- Support raw Windows EVTX log parsing.
- Improve timeline correlation.
- Add automated integrity verification.
- Add structured forensic findings.
- Expand test coverage.
- Improve report generation.

## Disclaimer

This project is intended for educational and defensive
cybersecurity learning. All investigation data is simulated.
No real employee accounts or systems were investigated.
