# 🔍 LogSentry: Authentication Log Analyzer

A Python tool that parses authentication logs with regular expressions, summarizes login activity and flags usernames with repeated failed logins.

## ⚠️ Legal and Ethical Note
Scanning or attacking systems you do not own, or do not have written permission to test, is illegal.
This project uses **only generated sample logs** with made-up users and private IP addresses.

## Features
- Reads the log file line by line
- Extracts timestamp, username, IP address and status
- Stores each valid line as a dictionary
- Counts successful, failed and malformed lines
- Warns about usernames with 3 or more failed attempts

## Log Format
```
2026-12-30 08:00:10 username=muzan ip=192.168.1.10 status=SUCCESS
2026-12-30 08:01:15 username=ahmed ip=192.168.1.11 status=FAILED
```

## How to Run
Requires Python 3.
```bash
git clone https://github.com/Muzangadin/LogSentry.git
cd LogSentry
python logsentry.py
```

## Sample Results
| Metric | Result |
|---|---|
| Total lines | 50 |
| Parsed logs | 48 |
| Successful logins | 29 |
| Failed logins | 19 |
| Malformed lines | 2 |

## Project Structure
| File | Description |
|---|---|
| `logsentry.py` | Main script |
| `sample_auth.log` | Synthetic log data |
| `README.md` | Documentation |

## Skills Demonstrated
Python · Regular Expressions · File Handling · Log Analysis · Blue Team Fundamentals

## Future Improvements
- Accept the log file path as a command-line argument
- Add IP-based analysis
- Export reports
