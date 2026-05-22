# Research: sources/base-system/bluez/lib/bluetooth/sco.h

## Purpose
Defines SCO socket address and option ABI used for synchronous audio links.

## Important Symbols and Config
- Defaults/timeouts: `SCO_DEFAULT_MTU`, `SCO_DEFAULT_FLUSH_TO`, `SCO_CONN_TIMEOUT`, `SCO_DISCONN_TIMEOUT`, `SCO_CONN_IDLE_TIMEOUT`.
- Address type: `sockaddr_sco`.
- Sockopts: `SCO_OPTIONS` with `sco_options`, and `SCO_CONNINFO` with `sco_conninfo`.

## Dependencies
- Uses `sa_family_t`, `bdaddr_t`, and `HZ` macro expectations from broader kernel/user headers.

## Integration Role
- Legacy synchronous voice transport interface for classic headset/handsfree paths.
- Provides userspace visibility/control over SCO connection parameters.

## Risks
- Timeout macros depend on `HZ`; portability assumptions can be fragile outside expected build context.
- Narrow API surface leaves little guardrail around codec/path negotiation mistakes elsewhere.

## Study Notes
- ABI-only file; critical mostly for classic voice stack integration and diagnostics.
