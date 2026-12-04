## All Users (CSV)
```
{
    id: 8-4-4-4-12 alphanumeric characters
    displayName: string
    userPrincipalName: string with @ domain
    userType: Guest, Member
    onPremise: boolean
    identities: array of identity objects
    {
        signInType: string
        issuer: string
        issuerAssignedId: string
    }
    companyName: string
    creationType: string
}
```

## [Audit Logs](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-activity-log-schemas)
```
{
    correlationId:
    status/result: success, failure, timeout, unknownFutureValue
    date and time: UTC
    activityDisplayName: "Create User", "Add member to group", etc.
    category: UserManagement, GroupManagement, ApplicationManagement, RoleManagement
    initiatedBy: 
    targetResources: User, Device, Directory, App, Role, Group, Policy, Other
    ipAddress:
}
```

## [Sign-in Logs](ttps://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-activity-log-schemas)
```
{
    correlationId:
    status/result: success, failure, timeout, unknownFutureValue
    date and time: UTC
    ID values: resourceId, resourceTenantId, homeTenantId
    risk details: riskState, riskDetail, riskEventTypes_v2, riskLevelAggregated
    crossTenantAccessType:
    status:
}
```