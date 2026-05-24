# Research: sources/base-system/systemd/units/user@.service.d/10-login-barrier.conf

Source group: `group-009185-f12589727823`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/units/user@.service.d/10-login-barrier.conf`

### Purpose
Adds a unit-level ordering barrier so `user@.service` instances start only after `systemd-user-sessions.service`, aligning per-user service startup with the point when logins are enabled.

### Important Symbols / Configuration
- `[Unit]`
- `After=systemd-user-sessions.service`
  - Pure ordering dependency (does not pull the target in by itself).
- Commented intent:
  - Root’s instance (`user@0.service`) should be able to start earlier during boot for recovery scenarios.

### Dependencies
- Depends on systemd unit graph semantics for `After=`.
- References `systemd-user-sessions.service` as the login-availability gate.

### Integration Role
- This is a drop-in for the `user@.service` template (`.../user@.service.d/...`), so it modifies behavior repository-wide for template instances unless overridden elsewhere.
- Helps prevent user manager startup before user sessions are officially opened.

### Risks / Caveats
- Potential comment/behavior mismatch: the file comments mention an exception for `user@0.service`, but this snippet alone applies generally to the template. Exception handling must exist elsewhere (or not at all).
- Ordering-only dependency can still be bypassed if `systemd-user-sessions.service` is absent/masked in atypical environments.

### Study Notes
- Verify where (if anywhere) `user@0.service` is exempted (instance-specific drop-in, condition, or different startup path).
- Confirm boot-chain impact by checking `systemd-user-sessions.service` ordering relative to `multi-user.target` and PAM/login stack activation.

