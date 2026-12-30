LogSentry - Authentication Log Analyzer
Project Overview
LogSentry is a Python-based authentication log analyzer designed to read, parse, and analyze authentication log files.
The tool identifies successful and failed login attempts, detects malformed log entries, and highlights repeated failed login attempts that may indicate suspicious activity.
Features
Reads authentication logs line by line.
Uses Regular Expressions (Regex) to extract log information.
Extracts timestamps, usernames, IP addresses, and login statuses.
Stores valid log entries in a list of dictionaries.
Counts successful and failed login attempts.
Detects malformed log entries.
Identifies users with three or more failed login attempts.
Displays security alerts and an analysis summary.
Technologies Used
Python
Regular Expressions (re)
pathlib
Project Structure
LogSentry/
│
├── logsentry.py
├── sample_auth.log
└── README.md
Sample Log Format
2026-12-30 08:00:10 username=muzan ip=192.168.1.10 status=SUCCESS
2026-12-30 08:01:15 username=ahmed ip=192.168.1.11 status=FAILED
How to Run
Make sure Python is installed.
Download or clone the repository.
Open the project folder.
Run the following command:
python logsentry.py
The program will analyze the sample_auth.log file and display the results.
Sample Analysis Results
Metric Result
Total Lines 50
Successful Logins 29
Failed Logins 19
Malformed Lines 2
Parsed Logs 48
Security Alerts
LogSentry checks for repeated failed login attempts.
If a username has three or more failed login attempts, the program generates a security warning.
Security Note
This project uses synthetic sample authentication logs for educational and testing purposes.
It is intended for learning and cybersecurity awareness. Always ensure you have proper authorization before analyzing real authentication logs or system data.
Author
Muzan Bashir
Information Security Graduate