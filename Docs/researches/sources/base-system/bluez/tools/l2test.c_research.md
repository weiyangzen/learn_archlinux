# Research: `sources/base-system/bluez/tools/l2test.c`

## Purpose
`l2test` is a low-level BlueZ L2CAP test tool for BR/EDR and LE sockets. It supports active and passive traffic tests, reconnect loops, duplex send/receive, packet dump mode, L2CAP info requests, and pairing triggers.

## Important symbols and configuration
- Mode enum: `SEND`, `RECV`, `RECONNECT`, `MULTY`, `DUMP`, `CONNECT`, `CRECV`, `LSEND`, `SENDDUMP`, `LSENDDUMP`, `LSENDRECV`, `CSENDRECV`, `INFOREQ`, `PAIRING`.
- Core runtime globals: `imtu`, `omtu`, `fcs`, `txwin_size`, `max_transmit`, `data_size`, `num_frames`, `count`, `send_delay`, `recv_delay`, `disc_delay`, `bdaddr`, `psm`, `cid`, `bdaddr_type`.
- Key flows:
  - Connection/listen setup: `do_connect()`, `do_listen()`.
  - Traffic handling: `do_send()`, `send_mode()`, `recv_mode()`, `dump_mode()`, `send_and_recv_mode()`.
  - Control/diagnostics: `print_info()`, `info_request()`, `do_pairing()`.

## Dependencies
- Linux Bluetooth stack headers: `bluetooth/hci.h`, `hci_lib.h`, `l2cap.h`.
- BlueZ shared helpers: `src/shared/util.h` (endian helpers, etc.), `monitor/display.h` (bitfield display).
- Syscalls and socket options for `SOL_L2CAP`, `SOL_BLUETOOTH`, `SO_RCVBUF`, `SO_LINGER`, `BT_MODE`, `BT_CHANNEL_POLICY`, `BT_DEFER_SETUP`.

## Integration role
This file is a diagnostic/validation tool around kernel + controller L2CAP behavior. It is used to exercise option negotiation, reliability, throughput, sequencing, and link security flags from user space.

## Risks and notable issues
- High global state usage; behavior depends on option ordering and mode combinations.
- Deferred setup path appears suspicious: in `do_listen()` child path reads from `sk` (listening socket) instead of accepted `nsk`.
- Very permissive input (`atoi`/`strtoul`) can produce extreme sizes/timings and stress memory/network.
- `fork()`-based concurrency and long-running loops complicate deterministic automation.

## Study notes
- Start from `main()` option parsing to understand defaults (`BREDR_DEFAULT_PSM` vs `LE_DEFAULT_PSM`).
- Compare `getopts()/setopts()` BR/EDR path vs LE path; they differ in socket option API.
- For protocol debugging, `recv_mode()` includes sequence, length, and payload validation logic worth reusing.
