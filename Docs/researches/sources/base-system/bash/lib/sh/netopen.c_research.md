# Research: sources/base-system/bash/lib/sh/netopen.c

## Purpose
Implements `/dev/tcp/host/port` and `/dev/udp/host/port` style network open behavior for Bash.

## Important symbols/config
- `netopen(char *path)` parses network pseudo-path and dispatches by protocol char (`path[5]`, `t`/`u`).
- Connection backends:
  - `_netopen6` using `getaddrinfo` (IPv4/IPv6 capable).
  - `_netopen4` legacy BSD path using `gethostbyname` + `inet_aton` + `getservbyname`.
- Emits user-facing errors via `internal_error`/`sys_error`.
- When `!HAVE_NETWORK`, stub returns error “network operations not supported”.

## Dependencies
- Networking stack headers/APIs; Bash error/report helpers; numeric parser `valid_number`.

## Integration role
Enables Bash pseudo-device networking feature used in redirection expressions.

## Risks
- Blocking `connect` behavior; no timeout logic here.
- Parsing assumes strict `/dev/{tcp,udp}/host/serv` layout.
- Legacy resolver path lacks modern DNS/IPv6 features.

## Study notes
Runtime behavior is highly feature-macro-dependent; same source yields different networking stack paths.
