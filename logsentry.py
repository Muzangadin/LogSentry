import re
from pathlib import Path
print("=" * 50)
print("LOGSENTRY - AUTHENTICATION LOG ANALYZER")
print("=" * 50)
#Locate the log file
folder = Path(__file__).resolve().parent
log_file = folder / "sample_auth.log"
#Regular expression
pattern = re.compile(
    r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
    r"username=(?P<user>\w+) "
    r"ip=(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) "
    r"status=(?P<status>SUCCESS|FAILED)"
)
parsed_logs = []
total_lines = 0
successful = 0
failed = 0
malformed = 0
#Read log file
with open(log_file, "r", encoding="utf-8") as file:
 for line in file:
    total_lines += 1

    match = pattern.fullmatch(line.strip())

    if match:
        log_data = match.groupdict()
        parsed_logs.append(log_data)

        if log_data["status"] == "SUCCESS":
            successful += 1
        else:
            failed += 1

        print("\n--------------------------")
        print("Timestamp:", log_data["timestamp"])
        print("Username:", log_data["user"])
        print("IP Address:", log_data["ip"])
        print("Status:", log_data["status"])

    else:
        malformed += 1
#Detect repeated failed failed login attempts
failed_users = {}
for log in parsed_logs:
    if log["status"] == "FAILED":
     username = log["user"]
     failed_users[username] = failed_users.get(username, 0) + 1
#Security alerts
print("\n========== SECURITY ALERTS ==========")
alerts_found = False
for username, count in failed_users.items():
    if count >= 3:
       print(f"WARNING: {username} has {count} failed attempts!")
alerts_found = True
if not alerts_found:
   print("No repeated failed login attempts detected.")
#Summary
print("\n========== ANALYSIS SUMMARY ==========")
print("Total Lines:", total_lines)
print("Successful Logins:", successful)
print("Failed Logins:", failed)
print("Malformed Lines:", malformed)
print("Parsed Logs:", len(parsed_logs))
print("\n========== ANALYSIS COMPLETE ==========")