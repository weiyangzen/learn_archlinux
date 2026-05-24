# Research: sources/virtualization-containers/qemu/include/gdbstub/commands.h

Source group: `group-036369-72446c7e5e40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/gdbstub/commands.h`
- **Purpose:** Declares the gdbstub command parsing contract: command handler signature, parsed-parameter representation, parser entry metadata, and extension hooks for command tables/features.
- **Important symbols/configuration:** `GdbCmdHandler`; `GDBThreadIdKind`; `GdbCmdVariant` union (string/opcode/integers/thread-id tuple); `gdb_get_cmd_param`; `GdbCmdParseEntry` fields (`cmd`, `schema`, `cmd_startswith`, `allow_stop_reply`, `need_cpu_context`); APIs `gdb_put_packet`, `gdb_extend_query_table`, `gdb_extend_set_table`, `gdb_extend_qsupported_features`, `gdb_hextomem`.
- **Dependencies:** GLib containers/types (`GArray`, `GPtrArray`, `GByteArray`), fixed-width ints, QEMU gdbstub implementation files that own parsing and dispatch.
- **Integration role:** Central ABI between command parser and command handlers; extension points allow subsystems to register extra `q`/`Q` commands and append `qSupported` capabilities.
- **Risks:** Schema strings are compact but easy to misuse; delimiter semantics are subtle; wrong `allow_stop_reply` can violate remote protocol behavior; `gdb_hextomem` treating invalid hex as zero may hide malformed input.
- **Study notes:** Track where parse tables are built and extended; map each schema code usage to concrete packets; verify handler expectations for `user_ctx` when `need_cpu_context` is set.

### `sources/virtualization-containers/qemu/include/gdbstub/enums.h`
- **Purpose:** Defines gdbstub-wide constants for default server port and breakpoint/watchpoint type IDs.
- **Important symbols/configuration:** `DEFAULT_GDBSTUB_PORT` (`"1234"`); breakpoint/watchpoint constants `GDB_BREAKPOINT_SW/HW`, `GDB_WATCHPOINT_WRITE/READ/ACCESS`.
- **Dependencies:** None beyond preprocessor usage by gdbstub/frontends.
- **Integration role:** Shared numeric contract between packet parsing/dispatch and target breakpoint/watchpoint handling.
- **Risks:** Constant drift versus GDB remote protocol expectations would cause misinterpreted breakpoint operations.
- **Study notes:** Confirm these IDs line up with `Z/z` packet handling implementation and target backends.

### `sources/virtualization-containers/qemu/include/gdbstub/helpers.h`
- **Purpose:** Inline helpers to serialize register values into GDB packet buffers in **target** byte order.
- **Important symbols/configuration:** `gdb_get_reg8/16/32/64/128`, `gdb_get_zeroes`, deprecated `gdb_get_regl`, `gdb_get_reg_ptr`; uses `target_big_endian()` and `target_long_bits()`.
- **Dependencies:** `qemu/bswap.h`, `qemu/target-info.h`, GLib `GByteArray`; optional `cpu-param.h` under `COMPILING_PER_TARGET`.
- **Integration role:** Low-level utility layer used by architecture/front-end register exporters to produce protocol-correct byte streams.
- **Risks:** Endianness/word-size mistakes corrupt debugger-visible register state; `gdb_get_reg_ptr` assumes caller passes correct `len`; legacy `gdb_get_regl` can encourage ambiguous width handling.
- **Study notes:** Audit call sites for explicit-width helpers over `gdb_get_regl`; check any post-processing done via `gdb_get_reg_ptr` for bounds and state-dependent swapping.

### `sources/virtualization-containers/qemu/include/gdbstub/syscalls.h`
- **Purpose:** Declares gdbstub support for GDB remote File-I/O/syscall mediation, errno mapping, and debugger-driven exit paths.
- **Important symbols/configuration:** File flags (`GDB_O_*`), errno constants (`GDB_E*`), seek constants (`GDB_SEEK_*`), packed wire structs `gdb_stat`/`gdb_timeval`, callback `gdb_syscall_complete_cb`, APIs `gdb_do_syscall`, `use_gdb_syscalls`, `host_to_gdb_errno`, `gdb_exit`, `gdb_qemu_exit`.
- **Dependencies:** CPU types (`CPUState`), `QEMU_PACKED`, varargs formatting, semihosting/GDB connection state in implementation.
- **Integration role:** Bridge between target syscalls/semihosting and remote debugger-provided host services via `F` packets.
- **Risks:** ABI mismatch in packed struct layout breaks protocol interoperability; incomplete errno mapping degrades diagnostics (`GDB_EUNKNOWN` fallback); async callback flow can create ordering/lifetime bugs.
- **Study notes:** Verify format-string parser coverage for `%x/%lx/%s`; inspect where `use_gdb_syscalls()` is gated by semihosting mode and connection status; trace exit-path differences (`gdb_exit` vs `gdb_qemu_exit`).

### `sources/virtualization-containers/qemu/include/gdbstub/user.h`
- **Purpose:** User-mode-only gdbstub control APIs for signal stops, fork notifications, and syscall stop notifications.
- **Important symbols/configuration:** `MAX_SIGINFO_LENGTH`; `gdb_handlesig`; `gdb_signalled`; `gdbserver_fork_start`/`gdbserver_fork_end`; `gdb_syscall_entry`/`gdb_syscall_return`.
- **Dependencies:** `CPUState`, `CPUArchState`, `pid_t`, target-specific siginfo payload conventions.
- **Integration role:** Defines how user-mode emulation yields to GDB and reports lifecycle events (signals/fork/syscalls) for debugger-visible control flow.
- **Risks:** Blocking behavior in `gdb_handlesig` affects execution scheduling; incorrect signal or siginfo forwarding changes debug semantics; fork event ordering mistakes can desync multi-process debugging.
- **Study notes:** Follow call paths around signal delivery and syscall tracing to confirm when control is yielded and resumed; check limits/validation for siginfo payload size against `MAX_SIGINFO_LENGTH`.

