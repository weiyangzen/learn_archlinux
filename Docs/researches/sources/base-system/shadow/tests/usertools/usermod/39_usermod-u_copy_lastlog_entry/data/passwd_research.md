# Research: sources/base-system/shadow/tests/usertools/usermod/39_usermod-u_copy_lastlog_entry/data/passwd

Source group: `group-008169-7f3e1ba8a1f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/39_usermod-u_copy_lastlog_entry/data/passwd`

### Purpose
Fixture `/etc/passwd` data for shadow `usermod` test case `39_usermod-u_copy_lastlog_entry`.  
It provides a controlled account set, including one target normal user (`foo`), to validate behavior when `usermod -u` changes a UID and lastlog data should be copied/migrated.

### Important Symbols / Configuration
- Standard passwd fields: `name:passwd:uid:gid:gecos:home:shell`.
- Key test subject:
  - `foo:x:4242:1000::/home/foo:/bin/sh`
  - Old UID appears to be `4242` (likely source UID for lastlog copy check).
- Baseline system/service users (`root`, `daemon`, `www-data`, `nobody`, etc.) are present to emulate realistic namespace occupancy and avoid accidental collisions.
- Uses `x` in password field, implying shadow passwords are expected elsewhere (`/etc/shadow` in broader test fixtures).

### Dependencies
- Consumed by the shadow test harness for this usermod scenario.
- Semantically coupled with related fixture files in the same test (typically lastlog/btmp/faillog or expected outputs/scripts), though those are not shown here.
- Relies on Linux passwd parsing conventions.

### Integration Role
Acts as input state for the test environment before running `usermod`.  
The harness likely mutates `foo`’s UID and then verifies that login accounting records tied to old UID are copied to the new UID entry.

### Risks / Edge Cases
- UID `4242` must remain unique in fixture; accidental duplication would invalidate assumptions.
- If companion fixtures (e.g., lastlog binary data) drift from this UID, assertions may fail for wrong reasons.
- Service-account-heavy fixture may hide minimal-case issues if tests implicitly depend on account ordering or first-match behavior.

### Study Notes
- Focus on `foo` as the only non-system-style account in this file.
- When tracing test logic, map old/new UID transitions directly against this fixture.
- Confirm whether test verifies both data copy and source cleanup semantics for lastlog.

