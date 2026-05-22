# log.c Research

## Purpose
Implements action logging to logfile/syslog and callback-based internal logging dispatch.

## Important Symbols And Config
- `alpm_logaction`: lazy-open logfile, timestamp+prefix write, optional syslog mirroring.
- `_alpm_log`: forwards formatted log events to registered log callback.
- Internal helper `_alpm_log_leader` writes ISO-8601 timestamp prefix.

## Dependencies
- Handle options (`logfile`, `usesyslog`, `logcb`), system log/file APIs.

## Integration Role
- Shared diagnostics path across package/database/transaction subsystems.

## Risks
- File open/flush failures map to generic system errors and can hide partial logging.
- If callback is unset, `_alpm_log` becomes no-op for internal log events.

## Study Notes
- `alpm_logaction` and `_alpm_log` serve different channels: persistent action log vs callback stream.
