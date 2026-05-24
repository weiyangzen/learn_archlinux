# Research: sources/virtualization-containers/qemu/system/tpm-hmp-cmds.c

Source group: `group-036676-fb7c9891af2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/qemu/system/runstate.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/system/runstate.c)
- Purpose: Owns VM run-state lifecycle, legal transition validation, stop/reset/shutdown/suspend/wakeup request handling, and the main emulation loop exit decisions.
- Important symbols/configuration: `current_run_state`, `runstate_valid_transitions[][]`, `runstate_transitions_def`, replay-only transition extension, `vmstop_requested` + `vmstop_lock`, `VMChangeStateEntry` priority queue, shutdown/reset/suspend/powerdown/wakeup request globals, notifier lists (`powerdown/suspend/wakeup/shutdown/exit`).
- Dependencies: CPU control (`pause_all_vcpus`, `resume_all_vcpus`, sync helpers), migration/replay checkpoints, QAPI run-state events, machine reset hooks, accelerator hooks (`rebuild_guest`), subsystem init/cleanup entrypoints.
- Integration role: Called by QMP/HMP/device paths to request state changes; polled by `qemu_main_loop()` via `main_loop_should_exit()`; coordinates event emission and subsystem sequencing during reset/shutdown/cleanup.
- Risks: Transition table is strict and `runstate_set()` aborts on invalid edges; mixed synchronization model (atomic exchange for shutdown, mutex for vmstop, plain globals elsewhere) depends on event-loop discipline; callback ordering differs on start vs stop (forward vs reverse), so handler assumptions can break cleanup/startup.
- Study notes: Track three layers separately: `runstate_set()` legality, async request latches (`*_requested`), and loop-time execution (`main_loop_should_exit`). Also note confidential guest/reset handling path and `tdx_parse_panic_message()` sanitization behavior.

## [sources/virtualization-containers/qemu/system/tpm-hmp-cmds.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/system/tpm-hmp-cmds.c)
- Purpose: Implements HMP `info tpm` presentation layer.
- Important symbols/configuration: `hmp_info_tpm()`, compile-time `#ifdef CONFIG_TPM`, per-type formatting for `TPM_TYPE_PASSTHROUGH` and `TPM_TYPE_EMULATOR`.
- Dependencies: QMP query API (`qmp_query_tpm`), monitor output API (`monitor_printf`), QAPI-generated TPM structs/enums.
- Integration role: CLI/monitor bridge that converts QMP TPM inventory into human-readable monitor output.
- Risks: Any QMP error is presented as “not supported,” which may hide runtime misconfiguration details; output depends on backend-populated option fields.
- Study notes: Compare with `qmp_query_tpm()` in `tpm.c` to understand why only backends with active `tpmif` appear.

## [sources/virtualization-containers/qemu/system/tpm.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/system/tpm.c)
- Purpose: TPM backend discovery, CLI parsing (`-tpmdev`), lifecycle management, and TPM-related QMP queries.
- Important symbols/configuration: global backend list `tpm_backends`; `tpm_be_find_by_type()` (QOM class name `tpm-<type>`); `tpm_init_tpmdev()` (enforces single TPM, validates opts via backend schema); `tpm_init()`, `tpm_cleanup()`, `qmp_query_tpm*()`.
- Dependencies: QOM/object class system, `TPMBackendClass` create/opts contract, qemu opts parser, QAPI enum parsing and list helpers.
- Integration role: Backend manager used during system init (`qemu_create_late_backends()` in `vl.c`) and during shutdown cleanup (`qemu_cleanup()` in `runstate.c`).
- Risks: Hard single-TPM limit; dynamic class-name mapping means enum/type naming mismatches break discovery; parse path uses `error_report()` + return codes rather than structured propagation.
- Study notes: Follow flow: `-tpmdev` parse -> backend class resolution -> backend-specific validation -> backend creation -> query exposure via `qmp_query_tpm()`.

## [sources/virtualization-containers/qemu/system/trace-events](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/system/trace-events)
- Purpose: Declares tracepoints for the `system` module used by generated tracing backends.
- Important symbols/configuration: run-state and lifecycle events (`vm_state_notify`, `runstate_set`, `system_wakeup_request`, `qemu_system_shutdown_request`, `qemu_system_powerdown_request`) plus memory/IO/dma/dirtylimit tracepoints.
- Dependencies: QEMU trace codegen pipeline (`trace/trace-system.h`) and backend initialization (`trace_init_backends`).
- Integration role: Provides observability hooks across core emulator control paths without changing runtime logic.
- Risks: Trace volume can be high in memory/IO hot paths; format strings must stay aligned with callsites/signatures.
- Study notes: For run-state debugging, these events are the first place to instrument alongside `runstate.c` decision points.

## [sources/virtualization-containers/qemu/system/trace.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/system/trace.h)
- Purpose: Local include shim for generated system trace header.
- Important symbols/configuration: single include of `trace/trace-system.h`.
- Dependencies: build-generated trace headers from `trace-events`.
- Integration role: Allows system C files (for example `runstate.c`, `vl.c`) to call typed trace functions.
- Risks: Build/config breakage if trace generation step is missing or out of sync.
- Study notes: Minimal file; behavior lives in generated headers and backend runtime.

## [sources/virtualization-containers/qemu/system/vl.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/system/vl.c)
- Purpose: Central system-emulator bootstrap/option-processing pipeline (`qemu_init`) and early orchestration of machine, devices, backends, accelerators, display, and preconfig flow.
- Important symbols/configuration: many global option holders (`machine_opts_dict`, `incoming*`, `default_*` flags), `QemuOptsList` registries (`memory`, `accel`, `tpmdev`, `action`, etc.), phased creators (`qemu_create_machine`, `qemu_create_early_backends`, `qemu_create_late_backends`), runstate/preconfig boundary (`qmp_x_exit_preconfig`).
- Dependencies: Nearly all major subsystems (QOM, block/net/chardev/display/audio, migration/replay, accelerators, monitor/QMP, tracing, TPM, semihosting).
- Integration role: Top-level glue translating CLI/config into instantiated QOM graph and runtime state; defines ordering guarantees before entering main loop.
- Risks: Highly order-sensitive initialization (many comments indicate hard sequencing constraints); extensive mutable global state and default toggles increase regression surface; many fatal exits on parse/compat errors.
- Study notes: Read as a phased pipeline, not linearly: option registration -> two-pass parse -> early options/help/daemonize/trace -> machine creation -> early backends -> machine props -> accel -> late backends -> board/device creation -> preconfig exit/autostart.

## [sources/virtualization-containers/qemu/system/watchpoint.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/system/watchpoint.c)
- Purpose: Implements CPU watchpoint add/remove APIs and TLB invalidation behavior.
- Important symbols/configuration: `cpu_watchpoint_insert/remove/remove_by_ref/remove_all`; validation for zero-length/overflow ranges; `BP_GDB` ordering rule; `BP_WATCHPOINT_HIT` masking on match.
- Dependencies: `CPUState` watchpoint queue, target page math (`TARGET_PAGE_MASK`), TLB flush APIs (`tlb_flush_page`, `tlb_flush`).
- Integration role: Core debug/watchpoint primitive used by gdbstub and internal breakpoint/watchpoint mechanisms.
- Risks: Range overflow checks are critical for correctness; broad `tlb_flush()` on cross-page ranges can be expensive; matching logic ignores transient hit bit, which is intentional but easy to misread.
- Study notes: Key behavior is insertion order (GDB first) plus selective page flush vs full flush based on watch range crossing page boundary.

