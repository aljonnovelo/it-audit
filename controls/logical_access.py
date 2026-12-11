from datetime import datetime, timedelta
from controls.constants import AUTH, EMP

# DATA CLEANING

# MULTI-FACTOR AUTHENTICATION
# List sign in with at least one missing field
def list_missing_field(logs):
    missing_list = ""
    missing_count = 0
    for log in logs:
        if any(not field for field in log) and log[AUTH["STATUS"]] == AUTH["SUCCESS"]:
            missing_item = log.index('')
            missing_log = "ID: " + log[AUTH["ID"]] + " | USER_ID: " + log[AUTH["USER_ID"]]

            # include role 
            if log[AUTH["ROLE"]] == AUTH["ADMIN"]:
                missing_log += " | ROLE: " + log[AUTH["ROLE"]]

            missing_log += " | STATUS: " + log[AUTH["STATUS"]] + " | MISSING: " + AUTH[missing_item]
            missing_list += missing_log + "<br/>"
            missing_count += 1

    if missing_count > 0:
        count_message = f"Exception Noted:<br/>There are {missing_count} successful sign ins with at least one missing field."
    else:
        count_message = "No exceptions noted."
    return {"count": count_message, "list": missing_list}

# List certificates and credentials that belong to a different user
def list_mismatch_identity(logs):
    mismatch_list = ""
    for log in logs:
        # list logs with mismatch certificates
        if log[AUTH["USER_ID"]] != log[AUTH["CERTIFICATE"]] and log[AUTH["CERTIFICATE"]] != "":
            mismatch_log = "ID: " + log[AUTH["ID"]] + " | USER_ID: " + log[AUTH["USER_ID"]] + " | IDENTITY_MISMATCH: CERTIFICATE from " + log[AUTH["CERTIFICATE"]]
            mismatch_list += mismatch_log + "<br/>"

        # skip wrong passwords
        if log[AUTH["CREDENTIALS"]] == AUTH["WRONG_PASSWORD"]:
            continue

        # list logs with mismatch credentials
        if log[AUTH["USER_ID"]] != log[AUTH["CREDENTIALS"]] and log[AUTH["CREDENTIALS"]] != "":
            mismatch_log = "ID: " + log[AUTH["ID"]] + " | USER_ID: " + log[AUTH["USER_ID"]] + " | IDENTITY_MISMATCH: CREDENTIALS from " + log[AUTH["CREDENTIALS"]]
            mismatch_list += mismatch_log + "<br/>"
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
            late_lists += late_log + "<br/>"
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
            account_info = "USER_ID: " + account[EMP["USER_ID"]] + " | NAME: " + account[EMP["NAME"]] + " | ACCESS: TERMINATED_AUTHORIZED<br/>"
            terminated_list += account_info
    return terminated_list