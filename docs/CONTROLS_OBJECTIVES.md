# LOGICAL ACCESS 
## Sign In Logs
```
{
    id: "1",
    user_id: "UOO1",
    user_name: "alice",
    action: "sign_in",
    timestamp_card: "2024-06-01T10:00:00Z",
    certificate: "U001",
    timestamp_domain: "2024-06-01T10:00:05Z",
    credentials: "U001",
    status: "success",
    role: "admin",
    ip_address: "192.168.1.1"
}
```

## Access to the environment is controlled through interfaces that require authentication. Privileges are restricted to authorized personnel
1. Inspect authentication mechanisms and security groups to ascertain that privileged accesss to administrative tools required authentication and was restricted to authorized entities.
- Multi-factor authentication enforcement of smart card with domain credentials
  - Both factors are found
  - Both factors belong to the same user
  - Both factors occur within a reasonable time frame
  - Both factors are found for privileged accounts
  - Both factors are not bypassed 
- Authorization
  - User is in the authorized group
  - Terminated users are not authorized
  - Access to domains is restricted to secuity group memberships
- Credential validity
  - Revoked or expired certificates are not given access
  - Certificates are not shared across hosts
  - Users are assigned to unique ID
- Anomalies
  - Failures then a success on a privileged account
  - Privileged access from outside the approved admin workstation
  - Interactive use of non-personal accounts
  - Password reset by someone authorized

2. Request for new access or modification to existing access are submitted and approved for specific applications or resources
- Access is obtained after appropriate approval

3. Procedures are in place to disable account on a timely bassis
- Accounts are disabled in the Active Directory 5 days after termination

4. User credentials adhere to standards
- Passwords are within expiration, length, complexity, and history standards
- Temporary passwords are changed on first use
- Multi-factor authentication with security PIN and certificate are used in production domains

5. Access privileges are reviewed regularly
- Access is modified based on the results of the reviews

6. Inactive accounts are disabled
- Inactive account for a certain amount of time are disalbled

7. Temporary access have appriopriate approval
- Temporary logs and associated tickets are created
- Access are gained only after approval