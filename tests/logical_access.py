import csv
from datetime import datetime, timedelta
from constants import AUTH, EMP

# DATA PROCESSING
# Read authentication logs
def open_file(filename):
    try:
        with open(filename, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.reader(file)
            header = next(reader)  # skip the header row
            logs = []
            for row in reader:
                logs.append(row)
        return logs
    except FileNotFoundError:
        print(f"Error: The file {filename} was not found.")

# DATA CLEANING

# MULTI-FACTOR AUTHENTICATION
# List sign in with at least one missing field
def list_missing_field(logs):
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

# List certificates and credentials that belong to a different user
def list_mismatch_identity(logs):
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

# List credentials occuring 60 seconds late after certificate validation
def list_late_timeframe(logs):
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

# List terminated accounts with access to tools
def list_terminated_access(terminated, states):
    terminated_list = ""
    terminated_id = []
    # get all terminated employees
    for employee in terminated:
        terminated_id.append(employee[EMP["USER_ID"]])

    # check if employee has access
    for account in states:
        if account[EMP["STATE"]] == EMP["ENABLED"] and account[EMP["USER_ID"]] in terminated_id:
            account_info = "USER_ID: " + account[EMP["USER_ID"]] + " | NAME: " + account[EMP["NAME"]] + " | ACCESS: TERMINATED_AUTHORIZED\n"
            terminated_list += account_info
    return terminated_list

# RESULT PROCESSING
# Write results in a log file
try:
    auth_logs = open_file("sample_logs/authentication.csv")
    terminated_users = open_file("sample_logs/hr_termination.csv")
    accounts_states = open_file("sample_logs/users.csv")

    with open("results.log", "w") as f:
        # f.write(list_missing_field(auth_logs))
        # f.write(list_mismatch_identity(auth_logs))
        # f.write(list_late_timeframe(auth_logs))
        f.write(list_terminated_access(terminated_users, accounts_states))
except FileNotFoundError:
    print("Error: The file 'sample_logs/results.log' was not found.")