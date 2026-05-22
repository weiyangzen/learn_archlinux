# Research: sources/base-system/bluez/doc/errors.txt

## Purpose
Maps context-specific D-Bus-facing connection failures to errno values for BR/EDR and LE workflows to improve client metrics and recovery logic.

## Important symbols/config
- BR/EDR and LE error families: already connected, timeout, refused, busy, not powered, not supported, memory/resource limits, protocol errors, unknown.
- Representative errno mappings: `EALREADY/EISCONN`, `EHOSTUNREACH`, `ECONNREFUSED`, `ETIMEDOUT`, `EPROTO`, `ENOSYS`.
- Explicit categories where errno is `none` (e.g., SDP search failure, cancellation context).

## Dependencies
- BlueZ method-return error propagation.
- Kernel/user-space socket and protocol error translation behavior.

## Integration role
Acts as semantic contract between stack internals and D-Bus clients that need actionable failure classification.

## Risks
- Context-based mapping can be interpreted as strict one-to-one, but real causes may be broader.
- Typos/wording artifacts (e.g., "orincoming") indicate maintenance risk in external-facing docs.

## Study notes
- Valuable for telemetry taxonomy and retry policy design.
- Distinguishes remote-abort vs local-abort paths for root-cause analytics.
