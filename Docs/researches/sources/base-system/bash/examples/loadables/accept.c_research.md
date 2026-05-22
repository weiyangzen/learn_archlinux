# Research: sources/base-system/bash/examples/loadables/accept.c

## Purpose
Implements `accept` builtin to open a listening TCP socket, accept one client, and return connected FD via shell variable.

## Important Symbols/Config
- Options: `-b bind_addr`, `-t timeout`, `-v fdvar`, `-r rhostvar`.
- `accept_builtin` handles socket lifecycle (`socket`/`bind`/`listen`/`accept`), optional `select` timeout, and variable binding.
- `accept_bind_variable` stores integer FD via `builtin_bind_variable`.

## Dependencies
- BSD sockets API (`sys/socket.h`, `arpa/inet.h`, `netinet/in.h`).
- Bash helpers: `internal_getopt`, `valid_number`, `uconvert`, variable binding/unbinding.

## Integration Role
Enables pure-shell TCP server scripts without external `nc`/`socat` process startup.

## Risks
- Uses `inet_addr`/IPv4 only; no hostname/IPv6 support.
- Error path after invalid bind address does not close server socket immediately.
- Exposes raw FD management burden to script author (must close appropriately).

## Study Notes
Good reference for builtin option parsing plus system-call integration and shell-variable result plumbing.
