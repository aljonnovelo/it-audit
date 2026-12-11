CONTROL_OBJECTIVE = {
    "HEADERS": ["Control ID", "Control Activity", "Tests", "Results"],
    "LOGICAL_ACCESS" : {
        "title": "Logical Access<br/>",
        "desc": "Control Objective: Controls provide reasonable assurance that logical access to production infrastructure is restricted to authorized personnel.<br/>",
        "CONTROL_1": {
            "id": "OA-1",
            "activity": "Administrative access to the Service environment is controlled through defined interfaces that require authentication using appropriate credentials. Privileges (i.e., read, write) are restricted to authorized personnel through designated channels based on job responsibilities.",
            "tests": "- Inquired of management to understand the procedures in place for accessing the production environment, including data backups and datacenters.<br/>- For a sample of services, obtained and inspected authentication machanisms and associated security groups to ascertain taht privileged access to the Management Portal and other administrative tools required authentication and was restricted to authorized entities based on job responsiblities.<br/>- Obtained and inspected a list of users with privileged access and ascertained that for a sample of users, the user access to the relevant domains was restricted to defined secutiry user groups and membership.<br/>- Obtained and inspected the current listing of user accounts, including their respective user IDs within the domains, and ascetained that each user was assigned a unique user ID which clearly identifies the user.<br/>"
        }
    }
}