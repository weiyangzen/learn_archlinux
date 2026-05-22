# Research: sources/base-system/bluez/doc/org.bluez.AdminPolicyStatus.rst

## Purpose
Documents read-only admin policy status interface (`org.bluez.AdminPolicyStatus1`) on adapter and device objects.

## Important symbols/config
- Adapter property: `ServiceAllowList`.
- Device property: `IsAffectedByPolicy`.
- Experimental interface; available on both adapter and device paths.

## Dependencies and relations
- Reflects policy set via `AdminPolicySet1`.
- Used by admin tooling to inspect effective restrictions.

## Integration role
Observability layer for policy enforcement impact and troubleshooting.

## Risks and edge cases
- Device-level interpretation depends on auto-connect profile set; impact may appear indirect.

## Study notes
- Read adapter + device status together when debugging blocked profile behavior.
