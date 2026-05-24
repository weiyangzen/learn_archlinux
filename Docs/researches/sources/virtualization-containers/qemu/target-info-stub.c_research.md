# Research: sources/virtualization-containers/qemu/target-info-stub.c

Source group: `group-036051-13fd854262f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/qemu-io-cmds.c`
- Purpose: Core command implementation layer for `qemu-io`; defines command registry, argument parsing, buffer helpers, sync/async I/O operations, reporting, and many subcommands (`read`, `write`, `discard`, `zone_*`, `reopen`, debug controls, etc.).
- Important symbols/configuration: `cmdinfo_t` table (`qemuio_add_command`, `find_command`), permission escalation via `.perm` and `blk_set_perm`, parse helpers (`cvtnum`, `parse_pattern`), buffer helpers (`qemu_io_alloc`, `qemu_io_alloc_from_file`), async callbacks (`aio_*_done`), accounting (`block_acct_*`), `qemuio_misalign`.
- Dependencies: Block backend APIs (`blk_pread/pwrite`, `blk_aio_*`, `blk_zone_*`, `blk_truncate`, `blk_flush`), block graph/info APIs (`bdrv_*`), QAPI enum parsing, main loop/timer, GLib allocators/containers.
- Integration role: Provides almost all runtime command behaviors used by the `qemu-io` frontend (`qemu-io.c`), including help metadata and constructor-based command registration.
- Risks: Very broad file with mixed concerns increases maintenance risk; async commands report submission success before completion (expected but easy to misread); option-interaction logic is dense and regression-prone; `qemu_io_alloc_from_file()` error path combined with misalignment logic is delicate and worth extra scrutiny.
- Study notes: Start from `qemuio_command()` → `command()` dispatch path, then study command families in order: sync I/O, vectored I/O, async I/O, zone ops, metadata/debug ops.

## `sources/virtualization-containers/qemu/qemu-io.c`
- Purpose: CLI frontend for `qemu-io`; parses process options, opens initial image/backend, registers top-level commands (`open/close/quit`), and runs command loop (batch `-c` or interactive readline mode).
- Important symbols/configuration: Global `qemuio_blk`, `cmdline` queue, `imageOpts`, `open_f()` option handling, `command_loop()`, tty EOF handling, readline completion via `qemuio_complete_command`.
- Dependencies: Block open/reopen plumbing (`blk_new_open`, option parsers), main loop FD handlers, readline subsystem, tracing init, crypto/QOM/module init.
- Integration role: Entry point binary driver that wires process lifecycle to the command implementations in `qemu-io-cmds.c`.
- Risks: Global mutable state and interactive/event-loop coupling can complicate tests; option mutual-exclusion handling (`--image-opts` vs `-f`/`-o`) is critical for correctness.
- Study notes: Read `main()` first for startup sequence, then `open_f()` for option-to-block-layer mapping, then `command_loop()` for execution model.

## `sources/virtualization-containers/qemu/qemu-keymap.c`
- Purpose: Utility that generates QEMU reverse keymap files from libxkbcommon keymaps.
- Important symbols/configuration: `struct xkb_rule_names names` defaults (`pc105/us`), modifier masks (`shift`, `altgr`, `numlock`), `walk_map()` key iteration, `print_sym()` output format, quirks section for ambiguous mappings.
- Dependencies: `xkbcommon`, QEMU input mapping (`qemu_input_linux_to_qcode`, `qemu_input_key_value_to_number`, `QKeyCode_str`).
- Integration role: Produces keymap artifacts consumable by QEMU keyboard mapping (`-k` usage).
- Risks: Relies on availability/behavior of host xkb data; generated mappings may vary with rules/layout data; `ctrl` mask is computed but unused.
- Study notes: Focus on `walk_map()` state-mask permutations and the final quirks append block to understand completeness strategy.

## `sources/virtualization-containers/qemu/qemu-nbd.c`
- Purpose: Full `qemu-nbd` utility implementing NBD server mode, export-list client mode, and Linux kernel `/dev/nbd*` connect/disconnect flows.
- Important symbols/configuration: Global server state (`state`, `shared`, `persistent`, `nb_fds`), TLS knobs (`--tls-creds`, `--tls-authz`, `--tls-hostname`), socket activation validation, export config (`BlockExportOptions`), handshake limit.
- Dependencies: Block layer/open/export APIs, NBD protocol APIs, QIO sockets/listener, TLS credential objects, tracing, systemd socket activation, optional SELinux, pthreads for kernel-client helper thread.
- Integration role: Bridges QEMU block graph to external NBD consumers with extensive runtime modes and policy checks.
- Risks: High option-surface complexity and many incompatible combinations; daemon/fork/error-pipe path is subtle; cleanup and state transitions (`RUNNING/TERMINATE/TERMINATED`) are correctness-critical.
- Study notes: Trace mode split first (`--list`, kernel connect/disconnect, server export). Then map startup order: parse → socket setup → block open/snapshot/offset layer → export add → accept loop/shutdown.

## `sources/virtualization-containers/qemu/qemu.nsi`
- Purpose: NSIS installer script for Windows QEMU packaging and uninstallation.
- Important symbols/configuration: Defines install dirs (`PROGRAMFILES` vs `PROGRAMFILES64`), sections (`required`, `Tools`, `System Emulations`, optional DLL/docs/menu), registry uninstall keys, multilingual UI pages.
- Dependencies: NSIS + `MUI2.nsh`; build-time injected files (`${BINDIR}`, `${SRCDIR}`, generated `system-emulations.nsh`, optional docs/DLL dirs).
- Integration role: Release/packaging layer for Windows distribution, including Start Menu entries and uninstaller behavior.
- Risks: Install/uninstall file lists must stay synchronized manually; generated include files are packaging-time dependencies that can break builds if missing.
- Study notes: Compare install `Section`s with uninstall `Section` to verify parity and avoid orphaned artifacts.

## `sources/virtualization-containers/qemu/qemu.sasl`
- Purpose: Sample/default SASL config guidance for QEMU VNC auth/encryption mechanism selection.
- Important symbols/configuration: `mech_list: gssapi` default, `keytab: /etc/qemu/krb5.tab`, commented alternatives for `scram-sha-256` and `sasldb_path`.
- Dependencies: Cyrus SASL mech plugins, Kerberos setup for GSSAPI, optional passwd DB for SCRAM.
- Integration role: Operational security config reference used when enabling SASL-backed authentication.
- Risks: Security-sensitive defaults and comments; misconfiguration can downgrade auth/encryption posture.
- Study notes: Treat as policy template; verify mechanism choice against transport (TLS vs non-TLS vs Unix socket) before deployment.

## `sources/virtualization-containers/qemu/replication.c`
- Purpose: Minimal registry/orchestration layer for replication participants via callback ops.
- Important symbols/configuration: Global `replication_states` list, lifecycle APIs `replication_new/remove`, fan-out operations `replication_start_all/checkpoint/get_error/stop_all`.
- Dependencies: `ReplicationOps` interface, QLIST container macros, QAPI `Error` propagation.
- Integration role: Central dispatcher that sequences replication hooks across registered components.
- Risks: Requires caller-side guarantees (comment notes VM must be stopped before start-all); first error short-circuits later participants.
- Study notes: Small but important control point; inspect all `ReplicationOps` implementations elsewhere to understand real behavior.

## `sources/virtualization-containers/qemu/run.in`
- Purpose: Developer helper wrapper to enter Meson `devenv` from build tree.
- Important symbols/configuration: `exec @build_dir@/pyvenv/bin/meson devenv -C @build_dir@ -w "$PWD" "$@"`.
- Dependencies: Meson virtualenv in build dir; configure-time substitution of `@build_dir@`.
- Integration role: Convenience launcher for running tools/tests with build environment variables applied.
- Risks: Hard dependency on generated build layout (`pyvenv/bin/meson`).
- Study notes: Tiny template script; behavior is entirely in Meson `devenv`.

## `sources/virtualization-containers/qemu/target-info-qom.c`
- Purpose: QOM-backed registration and selection of target metadata (`TargetInfo`) objects.
- Important symbols/configuration: `TYPE_TARGET_INFO` abstract parent type, ARM/AArch64 marker interfaces, class-base init (`target_info_qom_class_init`), singleton selection in `target_info_qom_set_target()`.
- Dependencies: QOM type system, target-info init macros, ARM machine QOM type headers, QAPI error handling.
- Integration role: Runtime mechanism that binds compiled binary to exactly one target-info provider.
- Risks: Hard-fails if zero or multiple target-info classes are found.
- Study notes: Understand with `target-info-stub.c`; that stub supplies the concrete per-target data used here.

## `sources/virtualization-containers/qemu/target-info-stub.c`
- Purpose: Per-target compile-time `TargetInfo` definition and structural sanity checks.
- Important symbols/configuration: `target_info_stub` fields (`TARGET_NAME`, arch enum, long bits, cpu type, machine typename, endianness, page bits), `target_info_init(...)` registration macro, `QEMU_BUILD_BUG_ON` layout/page-size guards.
- Dependencies: Target-specific compile macros/headers (`cpu.h`, boards, page-vary defs), target-info init framework.
- Integration role: Concrete provider that feeds target metadata into the QOM target-info machinery.
- Risks: Compile-time assertions intentionally break build on ABI/layout mismatch.
- Study notes: Key file for understanding how QEMU bakes architecture identity into each system emulator binary.

## `sources/virtualization-containers/qemu/target-info.c`
- Purpose: Thin helper API exposing target metadata and convenience predicates.
- Important symbols/configuration: Accessors (`target_name`, `target_arch`, `target_cpu_type`, etc.) and architecture-family checks (`target_base_arm`, `target_ppc64`, `target_s390x`, etc.).
- Dependencies: `target_info()` provider, QAPI enum types for `SysEmuTarget` and `EndianMode`.
- Integration role: Centralized call surface used across code to avoid direct macro checks.
- Risks: Must stay aligned with enum expansion/new targets; otherwise predicates become stale.
- Study notes: Simple adapter layer; correctness depends on initialization path in target-info QOM/stub files.

## `sources/virtualization-containers/qemu/trace-events`
- Purpose: Declarative tracepoint definitions consumed by `tracetool` during build.
- Important symbols/configuration: Event schema (`name(args) "fmt"`), optional `disable` keyword, sample events for `cpu.c`, `job.c`, `job-qmp.c`.
- Dependencies: Build-time trace generator, runtime trace backend initialized by binaries.
- Integration role: Source of generated `trace_*` call bindings and backend-specific instrumentation hooks.
- Risks: Argument/type/format mismatches can break build or produce misleading traces.
- Study notes: Keep event names stable and grep-able; changes here ripple into generated headers/sources.

## `sources/virtualization-containers/qemu/version.rc`
- Purpose: Windows resource script embedding version/product metadata and icon.
- Important symbols/configuration: `VS_VERSION_INFO` fields derived from `QEMU_VERSION_*`/`QEMU_VERSION`, company/product/legal strings, translation block, `IDI_ICON1`.
- Dependencies: Windows resource compiler, `config-host.h` version defines, icon asset path.
- Integration role: Supplies executable version info shown in Windows file properties and installer ecosystem.
- Risks: Resource values can drift from actual build/version branding if not kept synchronized.
- Study notes: Packaging metadata only; no runtime logic.

