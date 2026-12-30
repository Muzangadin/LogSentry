LogSentry – Authentication Log Analyzer
A Python-based cybersecurity tool designed to analyze authentication logs, monitor login activity, and identify potentially suspicious authentication patterns.
LogSentry processes authentication records, extracts relevant information, classifies login attempts, and generates a summary of login activity. It also identifies repeated failed login attempts that may indicate possible security concerns.
Project Overview
Authentication logs are important sources of information for monitoring system access and identifying suspicious activities.
LogSentry provides a simple way to analyze authentication log files using Python and Regular Expressions (Regex). It processes each log entry, extracts key details, and generates an analysis summary.
This project demonstrates fundamental concepts used in cybersecurity monitoring and introductory Blue Team operations.
Key Features
Log Parsing: Reads authentication logs line by line.
Data Extraction: Extracts timestamps, usernames, IP addresses, and login statuses using Regex.
Login Classification: Identifies successful and failed login attempts.
Failed Login Detection: Identifies usernames with three or more failed login attempts.
Malformed Entry Handling: Detects and counts log entries that do not match the expected format.
Analysis Summary: Displays total records, successful logins, failed logins, and malformed entries.
Technologies Used
Technology Purpose
Python Core programming language
Regular Expressions (re) Extracting information from log entries
pathlib Handling file paths
Project Structure
LogSentry/
├── logsentry.py
├── sample_auth.log
└── README.md
How It Works
Reads the authentication log file.
Processes each line individually.
Uses Regular Expressions to extract log information.
Stores valid records as dictionaries.
Counts successful and failed login attempts.
Tracks repeated failed login attempts.
Identifies malformed log entries.
Displays the final analysis summary.
Sample Log Format
2026-12-30 08:00:10 username=muzan ip=192.168.1.10 status=SUCCESS
2026-12-30 08:01:15 username=ahmed ip=192.168.1.11 status=FAILED
Sample Analysis Results
The project was tested using a synthetic dataset containing 50 log entries.
Metric Result
Total Lines 50
Successful Logins 29
Failed Logins 19
Malformed Lines 2
Parsed Logs 48
The two malformed entries were intentionally included to test the program's ability to identify invalid log records.
Security Alerts
LogSentry checks for repeated failed login attempts.
When a username has three or more failed login attempts, the program generates a security warning.
Repeated failed authentication attempts can be an indicator of suspicious activity and may require further investigation.
How to Run
Requirements: Python 3 installed on your system.
Clone or download this repository.
Open the project folder.
Run the program:
python logsentry.py
The program will analyze sample_auth.log and display the results in the terminal.
Skills Demonstrated
Python Programming
Log Analysis
Regular Expressions
File Handling
Authentication Monitoring
Basic Security Event Detection
Blue Team Fundamentals
Future Improvements
Support additional authentication log formats.
Add IP-based analysis.
Generate detailed reports.
Implement command-line arguments for custom log files.
Security & Ethical Considerations
This project uses synthetic authentication logs for educational and testing purposes.
It is intended for learning and cybersecurity awareness. Always obtain proper authorization before analyzing real authentication logs or system data.