# Research: sources/base-system/bash/tests/misc/dev-tcp.tests

## Purpose
Validates Bash special redirection paths `/dev/tcp/host/port` for bidirectional socket I/O and simple service interaction.

## Important symbols and config
- `exec 9<>/dev/tcp/129.22.8.162/25`: opens fd `9` to TCP port 25 (SMTP-like banner flow).
- `read banner <&9`, `echo quit >&9`, `read msg <&9`: checks read/write behavior on the socket.
- `exec 9<&-`: explicit fd close.
- `cat < /dev/tcp/129.22.8.102/13`: one-shot read from daytime service.

## Dependencies
- Bash built with net redirections (`/dev/tcp`) support.
- Network reachability to hard-coded external IPs and ports (25, 13).

## Integration role
Acts as a misc regression/feature test for Bash network redirection semantics and fd lifecycle handling.

## Risks
- High flakiness in isolated/offline CI due to external network dependency.
- Hard-coded legacy services may be unavailable or filtered.
- Potentially long/blocking reads if remote peer behavior changes.

## Study notes
Test is intentionally minimal and historical; expected output depends on remote server banners/messages, not fixed local fixtures.
