# Research: sources/base-system/curl/tests/server/tftpd.c

Source group: `group-001398-9eaf779781b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/curl/tests/server/sws.c`

- **Purpose:** Main HTTP/Gopher test server for curl’s test harness, with optional proxy mode (`CONNECT` tunneling), scripted response behavior, and protocol-edge-case simulation.
- **Important symbols/config:**
  - `struct sws_httprequest`: per-request state machine (request buffer, parsed test/part, auth flags, body handling, persistence, upgrade/connect flags).
  - `RCMD_*` + `CMD_*`: behavior controls parsed from `<servercmd>` sections (`idle`, `stream`, `auth_required`, `delay`, `writedelay`, `skip`, `no-expect`, `upgrade`, `swsclose`).
  - `sws_ProcessRequest()`: core parser for request line/headers/body completeness, auth negotiation tweaks, chunked/body logic, pipelining offset.
  - `sws_send_doc()`: loads `<reply><data|connect...>` from test files and sends in small chunks; supports post-send commands (`postcmd` like `wait`).
  - `http_connect()`: bidirectional tunnel loop for proxy CONNECT (supports secondary FTP data tunnel).
  - `test_sws()`: listener lifecycle, CLI options, select loop, connection accept/service/cleanup.
- **Dependencies:**
  - Shared server utilities from `util.c` (`logmsg`, pid/port files, signal handlers, lock files, `test2fopen`).
  - Curl test helpers/wrappers: `getpart`, `curlx_*`, socket wrappers `sread/swrite`, global test constants (`DOCNUMBER_*`, `logdir`, `got_exit_signal`, etc.).
- **Integration role:** Central mock HTTP/proxy endpoint used by curl tests to deterministically replay scripted responses and intentionally stressful transport behavior.
- **Risks/quirks:**
  - Heavy global/static state (`sws_prev*`, `already_recv_zeroed_chunk`, socket list) can couple behavior across requests/connections.
  - Single shared `req` object is reused while iterating multiple live sockets; fragile if interleaving happens unexpectedly.
  - Manual HTTP parsing via `strstr/sscanf` is intentionally permissive but brittle for malformed/edge framing.
  - CONNECT tunnel state machine is complex; shutdown ordering and half-close handling are hard to reason about.
- **Study notes:** Trace runtime as `test_sws -> service_connection -> sws_get_request -> sws_ProcessRequest -> sws_send_doc`; then separately follow `CONNECT` path into `http_connect`.

## FILE: `sources/base-system/curl/tests/server/tftpd.c`

- **Purpose:** Trivial TFTP server for curl tests, supporting RRQ/WRQ, netascii/octet modes, scripted packet delay, upload capture, retransmit/timeout behavior.
- **Important symbols/config:**
  - TFTP wire definitions (`struct tftphdr`, opcodes, error codes, `SEGSIZE=512`).
  - `struct testcase`: active transfer context (test payload, pointers/counters, upload fd, `writedelay`).
  - Double-buffer pipeline (`struct bf bfs[2]`, `read_ahead/readit`, `write_behind/writeit`) for send/receive flows.
  - `validate_access()`: maps requested path to curl test number/part and loads `<reply><data...>` from test files.
  - `sendtftp()` and `recvtftp()`: transfer loops with ACK/DATA sequencing and retransmit logic.
  - `do_tftp()`: parses RRQ/WRQ packet (filename/mode/options), logs request, dispatches upload/download.
- **Dependencies:**
  - Same shared server utility layer (`logmsg`, lock/pid/port helpers, signal setup).
  - Curl test file parser (`test2fopen`, `getpart`) and platform socket wrappers.
  - Optional `alarm` + `sigsetjmp/siglongjmp` timeout path on supported platforms.
- **Integration role:** UDP-side counterpart to HTTP test servers; validates libcurl TFTP behavior including mode conversion, retransmission, and upload handling.
- **Risks/quirks:**
  - Packed header struct + in-place endian conversion is legacy-style and easy to misuse.
  - Timeout handling via signals/longjmp is platform-sensitive and hard to debug.
  - Request option parsing is minimal and trusts packet layout boundaries carefully but manually.
  - Upload output file descriptor logic assumes typical fd allocation patterns.
- **Study notes:** Follow control flow `test_tftpd -> recvfrom -> do_tftp -> validate_access -> sendtftp/recvtftp`; inspect netascii conversion paths (`newline`, `prevchar`) separately.

## FILE: `sources/base-system/curl/tests/server/util.c`

- **Purpose:** Shared infrastructure for curl test daemons: logging, pid/port files, advisory lock files, signal lifecycle, socket bind/listen helpers, Windows init/termination helpers.
- **Important symbols/config:**
  - `logmsg()`/`loghex()`: timestamped append logging to `serverlogfile`.
  - Process metadata helpers: `our_getpid()`, `write_pidfile()`, `write_portfile()`.
  - Log-read coordination: `set_advisor_read_lock()` / `clear_advisor_read_lock()`.
  - Signal framework: `install_signal_handlers()` / `restore_signal_handlers()` with `exit_signal_handler`.
  - Socket helpers: `bind_unix_socket()` (stale socket cleanup), `sockdaemon()` (bind/listen with retry and dynamic port discovery).
- **Dependencies:**
  - Curl portability wrappers (`curlx_*`, `toolx_localtime`, socket/type macros).
  - OS-specific branches for POSIX/Windows signals, WinSock, hidden-window WM_CLOSE handling.
- **Integration role:** Core runtime substrate used by multiple servers (`sws`, `tftpd`, etc.) for consistent process control and cross-platform behavior.
- **Risks/quirks:**
  - Logging opens/closes file per message; simple but not high-throughput friendly.
  - Signal code is careful, but async-signal-safe constraints are inherently delicate.
  - Global mutable process state (`got_exit_signal`, handler snapshots, lock flags) requires disciplined single-process usage.
- **Study notes:** This file is the cross-cutting contract for all test server binaries; read it first when analyzing shutdown, lock-file semantics, or platform-specific behavior.

