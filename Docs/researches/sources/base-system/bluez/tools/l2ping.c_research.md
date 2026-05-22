# Research: sources/base-system/bluez/tools/l2ping.c

## Purpose
`l2ping.c` is a small CLI utility that sends L2CAP Echo Request/Response packets to measure reachability and round-trip timing, similar to ICMP ping but over Bluetooth L2CAP.

## Important symbols and configuration
- Global defaults:
  - `size=44`, `ident=200`, `delay=1`, `count=-1`, `timeout=10`, `reverse=0`, `verify=0`.
- Statistics globals: `sent_pkt`, `recv_pkt` with SIGINT handler `stat()`.
- Main worker: `ping(char *svr)`:
  - creates raw L2CAP socket (`SOCK_RAW`, `BTPROTO_L2CAP`), binds local bdaddr, connects target, loops echo traffic.
  - builds `l2cap_cmd_hdr` with `L2CAP_ECHO_REQ` or reverse `L2CAP_ECHO_RSP`.
  - waits via `poll()` then `recv()`, checks identifier and optionally payload (`-v`).
- CLI options in `main()`:
  - `-i` source adapter/address, `-s` size, `-c` count, `-t` timeout, `-d` delay, `-f` flood (`delay=0`), `-r` reverse, `-v` verify.

## Dependencies
- BlueZ protocol headers: `bluetooth/bluetooth.h`, `bluetooth/hci.h`, `bluetooth/hci_lib.h`, `bluetooth/l2cap.h`.
- POSIX networking/timing/poll/signal APIs.

## Integration role in repository
- Standalone operational tool for quick L2CAP connectivity checks and latency sampling.
- Complements larger automated testers with an interactive, low-overhead diagnostic path.

## Risks and maintenance concerns
- Uses raw sockets and simple synchronous loop; not designed for robust daemon-like operation.
- Minimal validation/sanitization of user-provided numeric parameters.
- Error handling is immediate exit, so scripted use should account for hard-fail behavior.

## Study notes
- Code is compact (~300 LOC) and linear; read `main()` then `ping()`.
- `reverse` mode is useful for peers expecting/responding to echo differently; `verify` helps catch payload corruption.
