import csv
from datetime import datetime, timedelta
from constants import AUTH

# DATA PROCESSING
# Read authentication logs
try:
    with open('sample_logs/authentication.csv', mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        header = next(reader)  # skip the header row
        logs = []
        for row in reader:
            logs.append(row)
except FileNotFoundError:
    print("Error: The file 'sample_logs/authentication.csv' was not found.")

# DATA CLEANING

# MULTI-FACTOR AUTHENTICATION
# Log sign in with at least one missing field
def log_missing_field(logs):
    missing_list = ""
    for log in logs:
        if any(not field for field in log):
            missing_item = log.index('')
            missing_log = "ID: " + log[AUTH["ID"]] + " | USER_ID: " + log[AUTH["USER_ID"]]

            # include role 
            if log[AUTH["ROLE"]] == AUTH["ADMIN"]:
                missing_log += " | ROLE: " + log[AUTH["ROLE"]]

            missing_log += " | STATUS: " + log[AUTH["STATUS"]] + " | MISSING: " + AUTH[missing_item]
            missing_list += missing_log + "\n"
    return missing_list

# Log certificates and credentials that belong to a different user
def log_mismatch_identity(logs):
    mismatch_list = ""
    for log in logs:
        # list logs with mismatch certificates
        if log[AUTH["USER_ID"]] != log[AUTH["CERTIFICATE"]] and log[AUTH["CERTIFICATE"]] != "":
            mismatch_log = "ID: " + log[AUTH["ID"]] + " | USER_ID: " + log[AUTH["USER_ID"]] + " | IDENTITY_MISMATCH: CERTIFICATE from " + log[AUTH["CERTIFICATE"]]
            mismatch_list += mismatch_log + "\n"

        # skip wrong passwords
        if log[AUTH["CREDENTIALS"]] == AUTH["WRONG_PASSWORD"]:
            continue

        # list logs with mismatch credentials
        if log[AUTH["USER_ID"]] != log[AUTH["CREDENTIALS"]] and log[AUTH["CREDENTIALS"]] != "":
            mismatch_log = "ID: " + log[AUTH["ID"]] + " | USER_ID: " + log[AUTH["USER_ID"]] + " | IDENTITY_MISMATCH: CREDENTIALS from " + log[AUTH["CREDENTIALS"]]
            mismatch_list += mismatch_log + "\n"
    return mismatch_list

# Log credentials occuring 60 seconds late after certificate validation
def log_late_timeframe(logs):
    late_lists = ""
    for log in logs:
        # skip missing fields
        if log[AUTH["CARD_TIMESTAMP"]] == "" or log[AUTH["DOMAIN_TIMESTAMP"]] == "":
            continue

        # list logs with late timeframe
        elapsed_time = datetime.fromisoformat(log[AUTH["CARD_TIMESTAMP"]]) - datetime.fromisoformat(log[AUTH["DOMAIN_TIMESTAMP"]]) 
        if elapsed_time > timedelta(seconds=60):
            late_log = "ID: " + log[AUTH["ID"]] + " | USER_ID: " + log[AUTH["USER_ID"]] + " | LATE CREDENTIALS: " + str(elapsed_time.total_seconds()) + " seconds"
            late_lists += late_log + "\n"
    return late_lists

# RESULT PROCESSING
# Write results in a log file
try:
    with open("results.log", "w") as f:
        f.write(log_missing_field(logs))
        f.write(log_mismatch_identity(logs))
        f.write(log_late_timeframe(logs))
except FileNotFoundError:
    print("Error: The file 'sample_logs/authentication.csv' was not found.")