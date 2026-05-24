# Research: sources/base-system/iwd/monitor/display.h

Source group: `group-003455-04dd5e2eb620`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/monitor/display.c`
- **Purpose**: Terminal UX helpers for `iwmon`: color enablement, terminal width detection, and pager lifecycle.
- **Important symbols/config**:
  - `use_color()` caches TTY/pager detection.
  - `num_columns()` caches width via `TIOCGWINSZ`, fallback `80`.
  - `open_pager()` honors `PAGER`, skips empty/`cat`, forks pager, pipes `stdout`, sets `LESS=FRSX`.
  - `close_pager()` closes stdout, resumes pager (`SIGCONT`), waits for child.
- **Dependencies**: POSIX process/TTY APIs (`fork`, `pipe`, `dup2`, `waitid`, `prctl`, `ioctl`, `isatty`).
- **Integration role**: Used by `main.c` when rendering PCAP reads to improve interactive viewing.
- **Risks**:
  - Static cached values (`use_color`, `num_columns`) do not adapt if terminal state changes mid-run.
  - If `dup2(fd[1], STDOUT_FILENO)` fails, child process may remain until later cleanup path.
- **Study notes**: Pager child sets `PR_SET_PDEATHSIG` and verifies parent PID to avoid orphaned pager behavior.

### `sources/base-system/iwd/monitor/display.h`
- **Purpose**: Public display/pager API and ANSI color constants.
- **Important symbols/config**:
  - `COLOR_*` escape macros, `COLOR_ERROR`.
  - API: `use_color()`, `num_columns()`, `open_pager()`, `close_pager()`.
- **Dependencies**: `<stdbool.h>` only.
- **Integration role**: Shared by monitor output code (`main.c`, `nlmon.c`) for colorized, width-aware printing.
- **Risks**: Raw ANSI constants assume ANSI-capable output; guarded in practice by `use_color()`.
- **Study notes**: Header is intentionally minimal and stable, mostly constants + thin function surface.

### `sources/base-system/iwd/monitor/iwmon.rst`
- **Purpose**: Man page source for `iwmon` CLI.
- **Important symbols/config**: Declares synopsis and basic options (`--version`, `--help`), describes netlink monitoring intent.
- **Dependencies**: Documentation toolchain (reStructuredText/manpage generation).
- **Integration role**: User-facing contract; should stay aligned with `main.c` options.
- **Risks**: Documented options are incomplete vs actual parser (`-r/-w/-a/-i/-n/-y/-s/-e/-t/-W/-C` exist in code).
- **Study notes**: Treat as lagging doc; verify against `usage()`/`getopt_long()` for operational truth.

### `sources/base-system/iwd/monitor/main.c`
- **Purpose**: `iwmon` executable entrypoint; handles CLI modes: live monitor, PCAP read/render, PCAP analyze.
- **Important symbols/config**:
  - `struct nlmon_config config`: toggles (`nortnl`, `nowiphy`, `noscan`, `noies`, time format, PCAP rotation limits).
  - Live capture path: creates/uses `nlmon` netdev via RTNL, opens PF_PACKET socket with BPF (`mon_filter`), dispatches to `nlmon_print_*`.
  - Offline paths:
    - `process_pcap()` decodes and prints packets.
    - `analyze_pcap()` produces packet/message statistics and GENL family list.
  - Signal handling: on `SIGINT/SIGTERM`, attempts interface teardown then delayed quit.
- **Dependencies**: Linux netlink headers, PF_PACKET sockets, `ell` event loop/netlink wrappers, local `monitor/{nlmon,pcap,display}`.
- **Integration role**: Coordinator between kernel packet sources, `nlmon` parser/renderer, and CLI UX.
- **Risks**:
  - Netlink parsing in lookup callbacks assumes valid lengths/attrs; malformed input handling is limited.
  - Option/documentation drift (`iwmon.rst` vs implemented flags).
  - Some cleanup paths rely on event-loop progression after signal.
- **Study notes**: Good map for control flow; start here before deep `nlmon.c` analysis.

### `sources/base-system/iwd/monitor/nlmon.c`
- **Purpose**: Core decoder/formatter/store engine for wireless monitor traffic:
  - NL80211/GENL messages
  - RTNL messages
  - EAPOL/PAE frames
  - Management frame IEs (RSN/WPA/WSC/P2P/WFD/ANQP/etc.)
- **Important symbols/config**:
  - `struct nlmon`: runtime state (request tracking queue, filters, output config, pcap rotation state).
  - `struct nlmon_req`: correlates request/response by `(seq,pid)` for message typing.
  - Printing pipeline:
    - `print_packet()` header line with optional timestamps/colors.
    - Massive attribute/IE dispatch tables (`attr_entry`) + `print_attributes()` recursive decoder.
  - Storage pipeline:
    - `store_packet()/store_netlink()/store_message()`.
    - `check_pcap()` + `next_pcap_name()` for size-based rolling files.
  - Capture inputs:
    - `nlmon_print_genl()`, `nlmon_print_rtnl()`, `nlmon_print_pae()`.
    - `open_pae()` packet socket with BPF for EAPOL/preauth.
- **Dependencies**:
  - Heavy Linux wireless/netlink ABI (`nl80211`, RTNL, PF_PACKET, BPF filters).
  - ELL containers/utilities (`l_queue`, `l_hashmap`, parsers/helpers).
  - Internal iwd parsing utilities (`ie`, `mpdu`, `eapol`, `p2putil`, `anqputil`, etc.).
- **Integration role**: Functional heart of `iwmon`; `main.c` mainly routes traffic into this module.
- **Risks**:
  - Very large monolithic parser surface; high maintenance burden as kernel/Wi-Fi specs evolve.
  - Multiple globals (`cur_nlmon`, `time_offset/time_format`, `wlan_iface_list`) reduce reentrancy/thread safety.
  - Parser robustness varies; many malformed paths only print and continue.
  - Likely correctness bugs in specific handlers (examples):
    - `print_ft_request()`: branch adjusts `body += 13` but subtracts `body_len -= 15` (inconsistent).
    - `print_ie_ht_capabilities()`: `PCO` support print uses `bits` variable instead of `pco`.
    - `print_p2p_public_action_frame()` / `print_p2p_action_frame()`: subtype table bounds check uses `body[1]` but lookup uses `body[0]`.
- **Study notes**:
  - Best read in layers: capture/storage, netlink core decode, IE/WSC/P2P/WFD decode, RTNL decode.
  - Attribute-table driven design is key: extending support is usually adding table entries + small formatter.

### `sources/base-system/iwd/monitor/nlmon.h`
- **Purpose**: Public interface/config for `nlmon` engine.
- **Important symbols/config**:
  - `enum time_format { TIME_FORMAT_DELTA, TIME_FORMAT_UTC }`.
  - `struct nlmon_config`: output filters + PCAP rotation (`pcap_file_size` MB, `pcap_file_count`).
  - Lifecycle/API: `nlmon_open/close`, `nlmon_create/destroy`, `nlmon_print_rtnl/genl/pae`.
- **Dependencies**: `<stdint.h>`, `<sys/time.h>`, `bool` usage (expects indirect availability from includers/build setup).
- **Integration role**: Contract between CLI/runtime (`main.c`) and decoder subsystem (`nlmon.c`).
- **Risks**: Header relies on external inclusion context for `bool`; usually fine in this project, but less self-contained.
- **Study notes**: Distinguishes “live open/close with sockets+pcap” from “create/destroy pure parser state” for offline processing.

