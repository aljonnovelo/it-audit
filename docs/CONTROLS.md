# Control Objective: Logical Access Security

## A. Access and Privilege Management
### A.1. Access Approval
#### There are access control requirements for requesting and provisioning user access for accounts and services. 
1. What are the access control requirements?
- access be denied by default
- follow least privilege principle
- be granted only upon business need

2. What accounts are requested and provisioned?
- Corporate / Azure-Managed Active Directory (AD) User Accounts
  - Account request
    - Identity proofing steps (biometric/liveness verification)
    - Request is routed to the assigned reviewer
    - Reviewer validates the request during a live video call prior to approval
    - Temporary and time restricted credentials must be used within the validity period to complete account creation process and set up a permanent password

  - Provisioning logs
    ```
    {
        HR record:
        biometric/liveness verification:
        assigned reviewer:
        live video call validation:
        temporary and time restricted credentials:
    }
    ```

  - User account
    ```
    {
        id:
        authentication: {
            credentials:
            multi-factor:
        }
        authorization: {
            shared assets: {
              asset owner:
              production applications:
              information resources:
            }
            security groups: {
              security group owner:
              permissions:
            }
            temporary access:
            physical access: {
              user request:
              approval:
              limited number of hours:
              system generated log:
            }
        }
    }
    ```

3. What services are requested and provisioned?
- Internal supporting services
  - OneIdentity
  - Just-In-Time Access
  - Geneva Actions
  - Customer Lockbox for Microsoft Azure
  - Access Monitoring
  - Datacenter Security Token Service
  - Datacenter Secrets Management Service

#### Automated mechanisms and manual periodic reviews have been implemented to manage the appropriateness of access granted to information systems. Remediation action is taken, as necessary, based on the review.
1. How do automated mechanisms work?
- If an account is inactive for 90 days, it is suspended.
- If no action is taken after 15 days, it is deleted.

2. How are manual periodic reviews conducted?
- Individual accounts are reviewed
- Security groups are reviewed

### A.2. Privileges
- Administrative access requires authentication and appropriate credentials.
- Read and write privileges are based on job responsibilities.

### A.3. Periodic Review
- Access privileges are reviewed quarterly.
- Procedures are in place on a timely basis upon employee termination. Access to the following is revoked:
  - production machines
  - support tools
  - network devices
  - corporate assets
- Inactive accounts are disabled after 90 days.
- Critical access groups are reviewed, and inappropriate access is removed.

## B. Authentication and Authorization
### B.1. Authentication
- Organizations have password policies. These include:
  - expiration
  - length
  - complexity
  - history
- Two-factor authentication is required for remote access.
- Workstations require a password to unlock after 15 minutes of inactivity.
- Access to internal systems requires a password with a security key and/or certificate.
- External users are identified via Google Accounts or BYOID authentication.

### B.2. Authorization
- Only users with a valid user certificate, private key, and authorization can access production systems via SSH.
- There are mechanisms that detect and prevent connections from unauthorized devices.

## C. Logs, Records, and Lists
### C.1. Active Records
- Access to the internal network is not provisioned unless an active record is created by the HR department.

### C.2. Access Control Lists
- Security logs are protected through encryption and access control lists.

## D. Security Measures
### D.1. Internal Investigation Team
- The organization has a team for monitoring, maintaining, managing, and securing the internal systems.

### D.2. Physical Device Security
- There are perimeter devices to protect the network from external network attacks.
- Users are required to lock their workstations when leaving their desks.

### D.3. Encryption
- User authentication and administrator sessions are encrypted.
- Transit between production environments is encrypted.