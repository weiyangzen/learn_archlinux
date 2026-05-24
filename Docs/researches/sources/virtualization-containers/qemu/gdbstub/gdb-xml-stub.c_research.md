# Research: sources/virtualization-containers/qemu/gdbstub/gdb-xml-stub.c

Source group: `group-036193-ef7997c66e0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/gdbstub/gdb-xml-stub.c`
- **Purpose**: Fallback definition of `gdb_static_features[]` when no target XML features are generated at build time.
- **Important symbols/config**:
  - `gdb_static_features` is a sentinel-only array (`{ NULL }`).
- **Dependencies**:
  - `exec/gdbstub.h` for `GDBFeature` type declaration.
- **Integration role**:
  - Used by `gdb_find_static_feature()` in `gdbstub.c`; if real XML feature C is not generated, this provides a linkable symbol.
- **Risks**:
  - Any runtime path that expects actual XML feature names will fail/assert (`g_assert_not_reached` in lookup).
- **Study notes**:
  - This file is selected by `meson.build` only when `TARGET_XML_FILES` is empty.

## FILE: `sources/virtualization-containers/qemu/gdbstub/gdbstub.c`
- **Purpose**: Core implementation of QEMU’s GDB remote protocol server logic (packet parsing, command dispatch, register/memory ops, thread/process selection, feature XML transfer).
- **Important symbols/config**:
  - Global state: `GDBState gdbserver_state`.
  - Packet encode/decode: `gdb_memtohex`, `gdb_hextomem`, `gdb_memtox`, `gdb_put_packet_binary`.
  - CPU/process routing: `gdb_get_process`, `gdb_get_cpu`, `gdb_first_attached_cpu`.
  - XML feature plumbing: `get_feature_xml`, `gdb_feature_builder_*`, `gdb_find_static_feature`.
  - Command parser framework: `GdbCmdParseEntry`, `cmd_parse_params`, `process_string_cmd`.
  - Main packet FSM entry: `gdb_read_byte()` + `gdb_handle_packet()`.
- **Dependencies**:
  - Shared internals API in `internals.h`.
  - Mode-specific behavior delegated to `system.c`/`user.c` via common interfaces (`gdb_continue`, `gdb_put_buffer`, memory/breakpoint helpers, signal mapping).
  - Optional user-only syscall/host-IO handlers.
- **Integration role**:
  - Central protocol engine reused by both system and user emulation builds.
  - Coordinates register feature registration from CPU classes/coprocessors.
  - Extensible query/set command tables via `gdb_extend_query_table` / `gdb_extend_set_table`.
- **Risks**:
  - Heavy reliance on global mutable state; concurrency/reentrancy assumptions are strict.
  - Some unsupported/unknown commands intentionally return empty packets, which can hide integration mistakes.
  - `gdb_find_static_feature` asserts if XML name missing, so build/runtime XML mismatch is fatal.
  - Packet-size constraints are critical for large register transfers.
- **Study notes**:
  - Focus first on packet lifecycle: `gdb_read_byte` FSM -> `gdb_handle_packet` -> handlers.
  - Then map mode-specific hooks to `system.c`/`user.c` to understand behavior differences.

## FILE: `sources/virtualization-containers/qemu/gdbstub/internals.h`
- **Purpose**: Internal contract for gdbstub shared state/types/constants and cross-file helper interfaces.
- **Important symbols/config**:
  - `MAX_PACKET_LENGTH = 131104` (sized for worst-case register payload + overhead).
  - `GDBState`, `GDBProcess`, parser state enum `RSState`.
  - Inline hex helpers: `fromhex`, `tohex`.
  - Function prototypes for mode-specific and shared handlers.
- **Dependencies**:
  - `exec/cpu-common.h` and glib container/string types referenced by declarations.
- **Integration role**:
  - Binds `gdbstub.c`, `system.c`, `user.c`, and `syscalls.c` behind one ABI-like internal header.
- **Risks**:
  - If packet size assumptions drift from protocol or target register growth, silent truncation/overrun risk appears in callers.
  - Shared structure layout changes have wide blast radius.
- **Study notes**:
  - Treat this as the authoritative map of responsibilities split between shared core and mode-specific backends.

## FILE: `sources/virtualization-containers/qemu/gdbstub/meson.build`
- **Purpose**: Build wiring for gdbstub sources and generated XML feature C file.
- **Important symbols/config**:
  - Collects `TARGET_XML_FILES` from all targets.
  - Runs `../scripts/feature_to_c.py` to produce `gdbstub-xml.c` when XML exists.
  - Fallbacks to `gdb-xml-stub.c` otherwise.
  - Builds both variants: user (`gdbstub.c`, `syscalls.c`, `user.c`) and system (`gdbstub.c`, `syscalls.c`, `system.c`).
- **Dependencies**:
  - Target config map `config_target_mak`, `target_dirs`, and Meson custom target support.
- **Integration role**:
  - Controls whether static XML feature lookup in runtime has real entries or sentinel-only stub.
- **Risks**:
  - Misconfigured target XML list leads to runtime asserts in feature lookup.
- **Study notes**:
  - Build-time feature generation is directly tied to runtime `qXfer:features:read` behavior.

## FILE: `sources/virtualization-containers/qemu/gdbstub/syscalls.c`
- **Purpose**: Handles GDB File-I/O syscall proxy path used by semihosting and `F` packet responses.
- **Important symbols/config**:
  - `GDBSyscallState` with pending callback and outbound syscall buffer.
  - `use_gdb_syscalls()` decides between native vs GDB syscall path (`SEMIHOSTING_TARGET_*` policy).
  - `gdb_do_syscall()` formats and dispatches syscall requests.
  - `host_to_gdb_errno()` mapping table.
  - `gdb_handle_file_io()` consumes GDB `F` replies and resumes execution.
- **Dependencies**:
  - Semihosting policy APIs, shared `gdbserver_state`, command-param helpers.
- **Integration role**:
  - Bridges semihosting requests and GDB remote file-io protocol.
  - Mode-specific send/resume behavior delegated through `gdb_syscall_handling()`.
- **Risks**:
  - Fixed `syscall_buf[256]` can be stressed by long formatted requests.
  - Format-string parser supports only a restricted mini-language.
  - Incorrect errno conversion can change guest-visible behavior.
- **Study notes**:
  - Track state machine: request issued (`current_syscall_cb` set) -> GDB `F` packet -> callback -> continue.

## FILE: `sources/virtualization-containers/qemu/gdbstub/system.c`
- **Purpose**: System-emulation backend for gdbstub I/O, VM stop/resume integration, physical memory mode, accelerator breakpoint hooks.
- **Important symbols/config**:
  - `GDBSystemState` with `CharFrontend` and monitor chardev.
  - `gdbserver_start()` sets up chardev transport and process list from CPU clusters.
  - `gdb_vm_state_change()` builds stop replies on VM state transitions.
  - `phy_memory_mode` toggled by `qemu.PhyMemMode` query/set handlers.
  - `gdb_continue_partial()` per-CPU resume/step path.
- **Dependencies**:
  - Chardev frontend/backend, runstate/replay, accelerator ops, machine topology.
- **Integration role**:
  - Supplies system-specific implementations required by `internals.h` contract.
  - Connects GDB protocol actions to VM lifecycle and multi-cluster process model.
- **Risks**:
  - `gdb_put_buffer` uses blocking write-all; comment notes thread blocking risk.
  - Process/PID mapping depends on cluster IDs; bad assumptions can confuse multiprocess debugging.
  - Stop-reply gating (`allow_stop_reply`) is subtle and easy to regress.
- **Study notes**:
  - Understand process creation flow: cluster discovery -> PID sort -> default process append.
  - Review VM-state-to-signal mapping for debugger UX correctness.

## FILE: `sources/virtualization-containers/qemu/gdbstub/trace-events`
- **Purpose**: Tracepoint definitions for gdbstub protocol flow, errors, register/XML operations, and system watchpoints.
- **Important symbols/config**:
  - IO traces: sent/received packets, ACK/NACK, malformed packet diagnostics.
  - Execution traces: continue/step, runstate hit reasons.
  - XML traces: feature registration/build/listing.
- **Dependencies**:
  - QEMU tracing subsystem generates `trace/trace-gdbstub.h`.
- **Integration role**:
  - Operational observability for debugging protocol and state-machine issues.
- **Risks**:
  - Verbose packet traces can expose sensitive memory/register payloads in debug logs.
- **Study notes**:
  - These events are key for diagnosing packet parser and stop-reply timing bugs.

## FILE: `sources/virtualization-containers/qemu/gdbstub/trace.h`
- **Purpose**: Local include shim for generated gdbstub trace API.
- **Important symbols/config**:
  - Includes `trace/trace-gdbstub.h`.
- **Dependencies**:
  - Generated trace headers from QEMU build.
- **Integration role**:
  - Keeps call sites in gdbstub sources independent from generated path details.
- **Risks**:
  - Build break if trace generation step is misconfigured.
- **Study notes**:
  - Minimal file; functional meaning comes from `trace-events`.

## FILE: `sources/virtualization-containers/qemu/gdbstub/user-target.c`
- **Purpose**: User-mode target-specific helpers: signal number translation and user-only query/host-io handlers that depend on target ABI/process info.
- **Important symbols/config**:
  - `gdb_signal_table[]` maps GDB signal IDs to target signal constants.
  - `gdb_signal_to_target`, `gdb_target_signal_to_gdb`.
  - User query handlers: offsets, auxv, exec-file, sigtrap mapping.
  - Host I/O `vFile:*` handlers (`open/close/pread/readlink`).
- **Dependencies**:
  - User-mode task structures (`TaskState`), optional Linux helpers (`do_guest_openat`, `do_guest_readlink`, loader metadata).
- **Integration role**:
  - Supplies target/process-specific data requested through generic query dispatch in `gdbstub.c`.
- **Risks**:
  - Signal table completeness varies by platform macros; unknowns return `-1`.
  - Host I/O surfaces host filesystem behavior through debugger interface.
- **Study notes**:
  - For Linux-user, `auxv` and exec-file handlers are central to richer debugger introspection.

## FILE: `sources/virtualization-containers/qemu/gdbstub/user.c`
- **Purpose**: User-emulation backend for transport, run control, fork-event coordination, syscall catchpoints, and signal-stop loop.
- **Important symbols/config**:
  - `GDBUserState` (socket FD/path, running flag, syscall catch mask, fork protocol state, siginfo buffer).
  - Socket lifecycle: `gdbserver_start`, TCP/UNIX accept paths, optional `suspend={y|n}`.
  - Main stop loop: `gdb_handlesig()` sends stop packet and processes incoming packets until resumed.
  - Fork-follow protocol: `GDBForkState`, `gdbserver_fork_start/end`, `$Hg`/detach coordination.
  - Syscall catch support: `gdb_handle_set_catch_syscalls`, `gdb_syscall_entry/return`.
- **Dependencies**:
  - User-mode CPU/thread signaling, socket APIs, command parser callbacks, shared gdb core APIs.
- **Integration role**:
  - Implements all user-mode callbacks declared in `internals.h`; shared parser/handlers in `gdbstub.c` call into these.
- **Risks**:
  - Complex fork socket handoff state machine is fragile; protocol desync can disable debugging.
  - Socket disconnect paths can silently drop into no-debug mode (`fd < 0` checks).
  - Syscall catch mask has fixed upper bound (`GDB_NR_SYSCALLS=1024`), with fallback behavior for larger syscall IDs.
- **Study notes**:
  - Highest-complexity area is fork-event ownership transfer; read state transition comment and `gdb_handle_set_thread_user` / `gdb_handle_detach_user` together.


