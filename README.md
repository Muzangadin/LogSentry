LogSentry

Authentication Log Analyzer

A Python-based cybersecurity tool designed to analyze authentication logs, monitor login activity, and identify potentially suspicious authentication patterns.

LogSentry extracts important information from authentication records, classifies login attempts, detects malformed entries, and identifies repeated failed login attempts that may require further investigation.

⸻

About The Project

Authentication logs provide valuable information about system access and user activity.

LogSentry simplifies the analysis of authentication records using Python and Regular Expressions (Regex). It processes log entries, extracts relevant details, and generates a summary of authentication activity.

This project demonstrates practical programming skills and fundamental concepts in cybersecurity monitoring and Blue Team operations.

⸻

Key Features

* Log Parsing: Reads authentication logs line by line.
* Data Extraction: Extracts timestamps, usernames, IP addresses, and login statuses.
* Login Classification: Identifies successful and failed login attempts.
* Failed Login Detection: Detects usernames with three or more failed login attempts.
* Malformed Entry Handling: Identifies and counts invalid log records.
* Analysis Summary: Generates statistics about authentication activity.
Project Structure

📁 LogSentry

* 📄 logsentry.py — Main Python script
* 📄 sample_auth.log — Synthetic authentication log dataset
* 📄 README.md — Project documentation

⸻

How It Works

1. Reads the authentication log file.
2. Processes each line individually.
3. Uses Regular Expressions to extract relevant information.
4. Stores valid records as dictionaries.
5. Counts successful and failed login attempts.
6. Tracks repeated failed login attempts.
7. Identifies malformed log entries.
8. Displays the final analysis summary.

⸻

Sample Log Format

A valid authentication record follows this format:

2026-12-30 08:00:10 username=muzan ip=192.168.1.10 status=SUCCESS

2026-12-30 08:01:15 username=ahmed ip=192.168.1.11 status=FAILED

⸻

Analysis Results

The tool was tested using a synthetic dataset containing 50 authentication log entries.
Metric

Result

Total Lines

50

Successful Logins

29

Failed Logins

19

Malformed Lines

2

Parsed Logs

48
The two malformed entries were intentionally included to test the program’s ability to identify invalid log records.

Security Alerts

LogSentry checks for repeated failed login attempts.

When a username has three or more failed login attempts, the program generates a security warning.

Repeated failed authentication attempts can be an indicator of suspicious activity and may require further investigation.

How to Run

Requirements: Python 3 installed on your system.

1. Clone or download this repository.
2. Open the project folder.
3. Run the program:
    python logsentry.py

The program will analyze sample_auth.log and display the results in the terminal.

Skills Demonstrated

* Python Programming
* Log Analysis
* Regular Expressions
* File Handling
* Authentication Monitoring
* Basic Security Event Detection
* Blue Team Fundamentals

Future Improvements

* Support additional authentication log formats.
* Add IP-based analysis.
* Generate detailed reports.
* Implement command-line arguments for custom log files.

Security & Ethical Considerations

This project uses synthetic authentication logs for educational and testing purposes.

It is intended for learning and cybersecurity awareness. Always obtain proper authorization before analyzing real authentication logs or system data.
