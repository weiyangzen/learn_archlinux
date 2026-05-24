# Research: sources/virtualization-containers/qemu/stubs/blockdev-close-all-bdrv-states.c

Source group: `group-036649-7be15815dfc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/stubs/async-run-on-cpu.c`
- **Purpose:** Stub for CPU async dispatch API when CPU-thread execution support is absent.
- **Important symbols/config:** `async_run_on_cpu(...)` unconditionally `abort()`.
- **Dependencies:** `hw/core/cpu.h` (`CPUState`, `run_on_cpu_func`, `run_on_cpu_data`).
- **Integration role:** Satisfies linker for builds that compile callers but should never execute this path.
- **Risks:** Any runtime call is fatal; indicates config mismatch or unguarded call-site.
- **Study notes:** Track call-sites for `CONFIG_*` guards around CPU thread helpers.

### `sources/virtualization-containers/qemu/stubs/bdrv-next-monitor-owned.c`
- **Purpose:** Stub iterator for monitor-owned block nodes.
- **Important symbols/config:** `bdrv_next_monitor_owned(...)` returns `NULL`.
- **Dependencies:** `block/block.h`.
- **Integration role:** Makes monitor block traversal a no-op in reduced builds.
- **Risks:** Features expecting node enumeration silently see empty set.
- **Study notes:** Compare with real block graph iteration implementation for behavior differences.

### `sources/virtualization-containers/qemu/stubs/blk-commit-all.c`
- **Purpose:** Stub for committing all block backends.
- **Important symbols/config:** `blk_commit_all()` returns success (`0`).
- **Dependencies:** `system/block-backend.h`.
- **Integration role:** Keeps shutdown/checkpoint paths linkable without real backend commit logic.
- **Risks:** False success can mask missing persistence operations.
- **Study notes:** Verify callers tolerate no-op commits in non-block-enabled targets.

### `sources/virtualization-containers/qemu/stubs/blk-exp-close-all.c`
- **Purpose:** Stub to close all block exports.
- **Important symbols/config:** `blk_exp_close_all()` empty body; comment ties usage to export-capable programs.
- **Dependencies:** `block/export.h`.
- **Integration role:** Allows common shutdown flow without block export subsystem.
- **Risks:** None in disabled-export configs; would leak behavior if wrongly linked in export builds.
- **Study notes:** Confirm real export close path is selected when `libblockdev.a` functionality is enabled.

### `sources/virtualization-containers/qemu/stubs/blockdev-close-all-bdrv-states.c`
- **Purpose:** Stub for global BDS state teardown.
- **Important symbols/config:** `blockdev_close_all_bdrv_states()` no-op.
- **Dependencies:** `block/block_int.h`.
- **Integration role:** Lets global cleanup call path exist in minimal binaries.
- **Risks:** Potential resource lifetime assumptions by callers.
- **Study notes:** Review whether callers rely on side effects beyond “best effort cleanup”.

### `sources/virtualization-containers/qemu/stubs/change-state-handler.c`
- **Purpose:** Stub VM state-change handler registration API.
- **Important symbols/config:** add returns `NULL`; delete is no-op.
- **Dependencies:** `system/runstate.h`.
- **Integration role:** Disables observer pattern for runstate changes while preserving ABI.
- **Risks:** Components expecting callbacks never get notifications.
- **Study notes:** Audit nullable `VMChangeStateEntry*` handling in callers.

### `sources/virtualization-containers/qemu/stubs/cmos.c`
- **Purpose:** Stub floppy CMOS type mapping.
- **Important symbols/config:** `cmos_get_fd_drive_type(...)` returns `0`.
- **Dependencies:** `hw/block/fdc.h`.
- **Integration role:** Placeholder for platforms/builds lacking full CMOS/FDC support.
- **Risks:** Default type may misrepresent device if accidentally used.
- **Study notes:** Check whether `0` corresponds to “none/unknown” in consumer logic.

### `sources/virtualization-containers/qemu/stubs/cpu-destroy-address-spaces.c`
- **Purpose:** User-mode stub for CPU address space teardown.
- **Important symbols/config:** `cpu_destroy_address_spaces(...)` no-op; comment explains `cpu-common.c` built-once constraint and system-only real impl in `physmem.c`.
- **Dependencies:** `exec/cpu-common.h`.
- **Integration role:** Bridges shared object code across user/system builds.
- **Risks:** Minimal for user mode (no address spaces created), dangerous only if assumption breaks.
- **Study notes:** Good example of build-architecture-driven stub necessity.

### `sources/virtualization-containers/qemu/stubs/cpu-get-clock.c`
- **Purpose:** Clock source fallback.
- **Important symbols/config:** `cpu_get_clock()` delegates to `get_clock_realtime()`.
- **Dependencies:** `system/cpu-timers.h`, `qemu/main-loop.h`.
- **Integration role:** Provides usable wall-clock in environments without specialized CPU timing backend.
- **Risks:** Semantics differ from virtual/ICount clocks.
- **Study notes:** Distinguish real-time vs virtual-time behavior in timing-sensitive code.

### `sources/virtualization-containers/qemu/stubs/cpu-synchronize-state.c`
- **Purpose:** Stubs CPU state synchronization hooks.
- **Important symbols/config:** `cpu_synchronize_state` / `cpu_synchronize_post_init` are no-ops.
- **Dependencies:** `system/hw_accel.h`.
- **Integration role:** Keeps accel-independent code linkable (notably user mode).
- **Risks:** Stale CPU state if used in wrong accel/runtime combination.
- **Study notes:** Validate that call-sites gate synchronization on accel availability.

### `sources/virtualization-containers/qemu/stubs/cpus-queue.c`
- **Purpose:** Defines global CPU queue symbol.
- **Important symbols/config:** `CPUTailQ cpus_queue = QTAILQ_HEAD_INITIALIZER(cpus_queue)`.
- **Dependencies:** `hw/core/cpu.h`.
- **Integration role:** Provides storage for global CPU list in builds without full CPU core management.
- **Risks:** Empty queue assumptions could alter iteration behavior.
- **Study notes:** Find producers/consumers of `cpus_queue` in non-system tools.

### `sources/virtualization-containers/qemu/stubs/cpus-virtual-clock.c`
- **Purpose:** Virtual clock stub API.
- **Important symbols/config:** getter returns `cpu_get_clock()`, setter no-op.
- **Dependencies:** `system/cpu-timers.h`, `qemu/main-loop.h`.
- **Integration role:** Allows replay/main-loop hooks to compile without virtual clock engine.
- **Risks:** Time cannot actually be rewound/set; impacts deterministic replay semantics.
- **Study notes:** Pair with `replay-tools.c` stubs to understand reduced determinism mode.

### `sources/virtualization-containers/qemu/stubs/dump.c`
- **Purpose:** Stub architecture dump metadata generation.
- **Important symbols/config:** `cpu_get_dump_info` and `cpu_get_note_size` return `-1`.
- **Dependencies:** `system/dump-arch.h`.
- **Integration role:** Disables dump generation paths when target/arch dump backend missing.
- **Risks:** Caller must treat `-1` as unsupported; otherwise broken dump workflows.
- **Study notes:** Check error propagation in monitor/QMP dump commands.

### `sources/virtualization-containers/qemu/stubs/fdset.c`
- **Purpose:** Stub monitor fdset APIs.
- **Important symbols/config:** add sets `errno=ENOSYS` and returns `-1`; remove/cleanup no-op.
- **Dependencies:** monitor internals + `qapi/error.h`.
- **Integration role:** Explicitly signals unsupported fd passing.
- **Risks:** Mixed error channels (`errno` vs `Error**`) can confuse callers.
- **Study notes:** Verify callers inspect return/errno rather than expecting `errp`.

### `sources/virtualization-containers/qemu/stubs/fw_cfg.c`
- **Purpose:** Stub architecture-specific `fw_cfg` key name lookup.
- **Important symbols/config:** `fw_cfg_arch_key_name(...)` returns `NULL`.
- **Dependencies:** `hw/nvram/fw_cfg.h`.
- **Integration role:** Keeps generic firmware interfaces buildable without arch table.
- **Risks:** Null handling required in diagnostics/UI code.
- **Study notes:** Inspect formatting paths that print key names.

### `sources/virtualization-containers/qemu/stubs/get-vm-name.c`
- **Purpose:** Stub VM name accessor.
- **Important symbols/config:** `qemu_get_vm_name()` returns `NULL`.
- **Dependencies:** `system/system.h`.
- **Integration role:** Allows management code to compile without machine identity subsystem.
- **Risks:** Null dereference in consumers expecting non-empty name.
- **Study notes:** Check uses in migration/snapshot metadata.

### `sources/virtualization-containers/qemu/stubs/graph-lock.c`
- **Purpose:** Stub block graph lock context registration.
- **Important symbols/config:** `register_aiocontext` / `unregister_aiocontext` no-op.
- **Dependencies:** `block/graph-lock.h`.
- **Integration role:** Satisfies block graph APIs in builds lacking locking implementation.
- **Risks:** Concurrency protections absent if mistakenly active in multithreaded block path.
- **Study notes:** Confirm these stubs are only used where graph lock is irrelevant.

### `sources/virtualization-containers/qemu/stubs/hmp-cmd-info_mem.c`
- **Purpose:** HMP `info mem` stub command.
- **Important symbols/config:** `HMP_STUB(info_mem)` macro-generated placeholder.
- **Dependencies:** `monitor/hmp.h`.
- **Integration role:** Exposes command symbol with unsupported response path.
- **Risks:** User-facing command exists but is non-functional.
- **Study notes:** Inspect `HMP_STUB` macro output for exact UX/error text.

### `sources/virtualization-containers/qemu/stubs/hmp-cmd-info_sev.c`
- **Purpose:** HMP `info sev` explicit unsupported message.
- **Important symbols/config:** `hmp_info_sev(...)` prints “SEV is not available in this QEMU”.
- **Dependencies:** monitor interfaces.
- **Integration role:** Provides clear runtime messaging when `CONFIG_SEV` absent.
- **Risks:** None beyond feature absence.
- **Study notes:** Compare with QMP SEV stubs for consistency.

### `sources/virtualization-containers/qemu/stubs/hmp-cmd-info_tlb.c`
- **Purpose:** HMP `info tlb` stub.
- **Important symbols/config:** `HMP_STUB(info_tlb)`.
- **Dependencies:** `monitor/hmp.h`.
- **Integration role:** Keeps command table/linking complete.
- **Risks:** Unsupported command path only.
- **Study notes:** Verify command discoverability vs availability in monitor help.

### `sources/virtualization-containers/qemu/stubs/hmp-cmds-hw-s390x.c`
- **Purpose:** s390x-specific HMP command stubs.
- **Important symbols/config:** `HMP_STUB` for `dump_skeys`, `info_cmma`, `info_skeys`, `migrationmode`.
- **Dependencies:** `monitor/hmp.h`.
- **Integration role:** Cross-target command interface compatibility.
- **Risks:** Command presence without capability.
- **Study notes:** Map to corresponding real implementations under s390x target dirs.

### `sources/virtualization-containers/qemu/stubs/hmp-cmds-target-i386.c`
- **Purpose:** x86-specific HMP command stubs.
- **Important symbols/config:** `HMP_STUB(info_local_apic)` and `HMP_STUB(mce)`.
- **Dependencies:** `monitor/hmp.h`.
- **Integration role:** Maintains monitor command symbol set across target variants.
- **Risks:** Non-functional diagnostics in reduced builds.
- **Study notes:** Ensure monitor help communicates unsupported status.

### `sources/virtualization-containers/qemu/stubs/hotplug-stubs.c`
- **Purpose:** Stub hotplug handler lookup/invocation.
- **Important symbols/config:** lookup returns `NULL`; `pre_plug`/`plug` call `g_assert_not_reached()`.
- **Dependencies:** `hw/core/qdev.h`.
- **Integration role:** Allows shared qdev code in configs without hotplug engine.
- **Risks:** Fatal assertion if hotplug path invoked unexpectedly.
- **Study notes:** Good sentinel for ensuring hotplug is gated by system build features.

### `sources/virtualization-containers/qemu/stubs/icount.c`
- **Purpose:** Instruction counting/replay timing stubs when TCG icount unavailable.
- **Important symbols/config:** global `use_icount = ICOUNT_DISABLED`; `icount_configure` sets explicit error; several APIs `abort()`.
- **Dependencies:** `exec/icount.h`, `qapi/error.h`.
- **Integration role:** Disables icount cleanly at configuration time; hard-fails runtime-only paths.
- **Risks:** Fatal aborts if callers bypass `icount_configure` result checks.
- **Study notes:** Distinguish safe API (`configure`) vs hard-fail APIs.

### `sources/virtualization-containers/qemu/stubs/igvm.c`
- **Purpose:** Stub IGVM interfaces (x86 confidential guest metadata/context).
- **Important symbols/config:** all functions return `-1`.
- **Dependencies:** `system/igvm.h`.
- **Integration role:** Placeholder when IGVM support isn’t built/usable.
- **Risks:** Missing error detail (`errp` unused) may reduce diagnosability.
- **Study notes:** New copyright year indicates recently introduced feature surface.

### `sources/virtualization-containers/qemu/stubs/iothread-lock-block.c`
- **Purpose:** Stub main-thread check helper.
- **Important symbols/config:** `qemu_in_main_thread()` compares current vs main `AioContext`.
- **Dependencies:** `qemu/main-loop.h`.
- **Integration role:** Offers practical thread identity test without full iothread lock machinery.
- **Risks:** Semantics may differ from true BQL/main-thread checks.
- **Study notes:** Compare with non-stub implementations for lock ownership assumptions.

### `sources/virtualization-containers/qemu/stubs/iothread-lock.c`
- **Purpose:** Stub BQL (Big QEMU Lock) state API.
- **Important symbols/config:** local flags `bql_is_locked`, `bql_unlock_blocked`; lock/unlock mostly no-op; unlock asserts block count; helper `rust_bql_mock_lock`.
- **Dependencies:** `qemu/main-loop.h`.
- **Integration role:** Supports code/tests needing symbol presence and minimal invariants.
- **Risks:** Does not provide real mutual exclusion; race-prone if used as real lock.
- **Study notes:** `rust_bql_mock_lock` suggests test/FFI hooks relying on simulated lock state.

### `sources/virtualization-containers/qemu/stubs/is-daemonized.c`
- **Purpose:** Non-Windows daemonization status stub.
- **Important symbols/config:** returns `false`; excluded on `_WIN32` (inline stub elsewhere).
- **Dependencies:** base os headers.
- **Integration role:** Keeps daemon-dependent code compilable on minimal targets.
- **Risks:** Code may assume foreground mode always.
- **Study notes:** Check logging/monitor behavior differences when daemonized flag is false.

### `sources/virtualization-containers/qemu/stubs/kvm.c`
- **Purpose:** Stub KVM arch hooks for VMFD change.
- **Important symbols/config:** `kvm_arch_on_vmfd_change` aborts; `kvm_arch_supports_vmfd_change` false.
- **Dependencies:** `system/kvm.h`.
- **Integration role:** Announces unsupported capability while preserving hook ABI.
- **Risks:** Fatal if caller ignores support probe.
- **Study notes:** Validate ordering: capability check should gate invocation.

### `sources/virtualization-containers/qemu/stubs/linux-aio.c`
- **Purpose:** Stub Linux native AIO backend lifecycle/context attach APIs.
- **Important symbols/config:** all major functions `abort()`.
- **Dependencies:** `qemu/aio.h`, `block/raw-aio.h`.
- **Integration role:** Link-time placeholders even when `libaio` conditionally present in build graph.
- **Risks:** Hard crash if runtime reaches LAIO path.
- **Study notes:** In `meson.build`, this file is added only when `libaio.found()` in certain stub contexts.

### `sources/virtualization-containers/qemu/stubs/meson.build`
- **Purpose:** Central registration of stub sources conditioned by build features.
- **Important symbols/config:** key gates `have_block`, `have_ga`, `have_user`, `have_system`, `igvm.found()`, `libaio.found()`.
- **Dependencies:** Meson target `stub_ss`.
- **Integration role:** Documents which subsystems are intentionally stubbed per configuration.
- **Risks:** Mis-gating can pull in wrong stubs or hide real implementations.
- **Study notes:** This file is the map for understanding why any stub is active in a given build.

### `sources/virtualization-containers/qemu/stubs/migr-blocker.c`
- **Purpose:** Stub migration blocker registry.
- **Important symbols/config:** `migrate_add_blocker*` return success (`0`); delete no-op.
- **Dependencies:** `migration/blocker.h`.
- **Integration role:** Disables blocker enforcement in builds without migration subsystem detail.
- **Risks:** Incorrectly permits migrations that real build would block.
- **Study notes:** Check where migration mode itself is stubbed (`vmstate.c`).

### `sources/virtualization-containers/qemu/stubs/monitor-core.c`
- **Purpose:** Stub core monitor context/event emission/output.
- **Important symbols/config:** current monitor APIs return null/false; `qapi_event_emit` no-op; `monitor_vprintf` routes to `g_test_message` under test env (`QTEST_SILENT_ERRORS`) else `-1`.
- **Dependencies:** monitor API + QAPI event emit.
- **Integration role:** Enables tests/tools without full monitor while suppressing noisy stderr in qtest.
- **Risks:** Lost events/output; return `-1` can propagate as output failure.
- **Study notes:** Test-specific behavior is a subtle but important integration detail.

### `sources/virtualization-containers/qemu/stubs/monitor-internal.c`
- **Purpose:** Stub monitor fd passing and HMP init.
- **Important symbols/config:** `monitor_get_fd` sets explicit error and returns `-1`; `monitor_init_hmp` no-op.
- **Dependencies:** monitor API, `qapi/error.h`.
- **Integration role:** Clearly disables fd passing outside full QEMU.
- **Risks:** HMP initialization silently skipped; caller must tolerate absent console.
- **Study notes:** Good example of “fail loud for unsupported API, no-op for setup hook”.

### `sources/virtualization-containers/qemu/stubs/physmem.c`
- **Purpose:** Stub RAMBlock lookup/fd helpers.
- **Important symbols/config:** host pointer lookup returns `NULL`; fd query returns `-1`.
- **Dependencies:** `system/ramblock.h`.
- **Integration role:** Avoids pulling full physmem backend into lightweight builds.
- **Risks:** Memory-backend-dependent features unavailable.
- **Study notes:** Coordinate with `cpu-destroy-address-spaces` comment about system-only physmem ownership.

### `sources/virtualization-containers/qemu/stubs/qdev.c`
- **Purpose:** User-emulation stub for qdev deletion event.
- **Important symbols/config:** `qapi_event_send_device_deleted(...)` no-op.
- **Dependencies:** `qapi/qapi-events-qdev.h`.
- **Integration role:** Allows QAPI schema references without system device model.
- **Risks:** No lifecycle event emission for management listeners.
- **Study notes:** Added under `if not have_system` in Meson.

### `sources/virtualization-containers/qemu/stubs/qemu-timer-notify-cb.c`
- **Purpose:** Stub timer notify callback.
- **Important symbols/config:** ignores params and calls `qemu_notify_event()`.
- **Dependencies:** CPU timer + main loop headers.
- **Integration role:** Minimal wakeup integration for timer events.
- **Risks:** Lacks clock-type-specific behavior.
- **Study notes:** Useful to preserve event-loop liveness even with reduced timer stack.

### `sources/virtualization-containers/qemu/stubs/qmp-arm-gic.c`
- **Purpose:** QMP stub for ARM GIC capability query.
- **Important symbols/config:** sets `errp` message and returns `NULL`.
- **Dependencies:** `qapi-commands-misc-arm.h`.
- **Integration role:** Provides explicit unsupported response for non-ARM/non-GIC builds.
- **Risks:** None if clients handle QMP errors.
- **Study notes:** Error string is user-visible contract.

### `sources/virtualization-containers/qemu/stubs/qmp-command-available.c`
- **Purpose:** Stub QMP command availability predicate.
- **Important symbols/config:** always returns `true`.
- **Dependencies:** `qapi/qmp-registry.h`.
- **Integration role:** Simplifies command registry behavior in limited environments.
- **Risks:** Over-advertises availability; actual command may still be stubbed/fail later.
- **Study notes:** Potentially surprising with feature discovery tooling.

### `sources/virtualization-containers/qemu/stubs/qmp-cpu-s390x-kvm.c`
- **Purpose:** s390x KVM QMP stubs.
- **Important symbols/config:** setters/queries set `errp`, unsupported, return `NULL` where needed.
- **Dependencies:** `qapi-commands-machine-s390x.h`.
- **Integration role:** Keeps schema-level APIs present across targets.
- **Risks:** Runtime incompatibility if orchestration assumes cross-target parity.
- **Study notes:** Error messages are specific and actionable.

### `sources/virtualization-containers/qemu/stubs/qmp-cpu-s390x.c`
- **Purpose:** s390x CPU model compare/baseline stubs.
- **Important symbols/config:** both APIs set unsupported error and return `NULL`.
- **Dependencies:** `qapi-commands-machine.h`.
- **Integration role:** Placeholder for machine CPU model introspection features.
- **Risks:** Management layers need graceful downgrade paths.
- **Study notes:** Similar pattern to generic CPU stubs below.

### `sources/virtualization-containers/qemu/stubs/qmp-cpu.c`
- **Purpose:** Generic CPU model QMP stubs.
- **Important symbols/config:** expansion and definitions queries unsupported via `errp` + `NULL`.
- **Dependencies:** `qapi-commands-machine.h`.
- **Integration role:** Preserves QMP API symbols in stripped target builds.
- **Risks:** Clients that treat missing definitions as fatal may break.
- **Study notes:** Useful contrast between “compiled but unsupported” vs “command absent”.

### `sources/virtualization-containers/qemu/stubs/qmp-i386-rtc.c`
- **Purpose:** x86 RTC reinjection reset stub.
- **Important symbols/config:** returns void, sets descriptive `errp`.
- **Dependencies:** `qapi-commands-misc-i386.h`.
- **Integration role:** Graceful unsupported message for machine-specific capability.
- **Risks:** Operational scripts need error handling.
- **Study notes:** Message split across literals; content still clear.

### `sources/virtualization-containers/qemu/stubs/qmp-i386-sev.c`
- **Purpose:** SEV QMP API stubs.
- **Important symbols/config:** all functions report “SEV is not available in this QEMU”; query functions return `NULL`.
- **Dependencies:** i386 misc QAPI command/types.
- **Integration role:** Uniform unsupported behavior across full SEV API surface.
- **Risks:** Feature detection should rely on QMP errors, not command existence.
- **Study notes:** Cross-check with HMP `info sev` stub for consistency.

### `sources/virtualization-containers/qemu/stubs/qmp-i386-sgx.c`
- **Purpose:** SGX query stubs.
- **Important symbols/config:** both functions set “SGX support is not compiled in”, return `NULL`.
- **Dependencies:** i386 misc QAPI.
- **Integration role:** Explicitly disables SGX reporting.
- **Risks:** None beyond unsupported feature.
- **Study notes:** Distinct wording (“not compiled in”) vs runtime unavailability.

### `sources/virtualization-containers/qemu/stubs/qmp-i386-xen.c`
- **Purpose:** Xen event channel QMP stubs.
- **Important symbols/config:** query returns `NULL` + error; inject sets error.
- **Dependencies:** i386 misc QAPI.
- **Integration role:** Keeps Xen-specific command symbols linkable on non-Xen builds.
- **Risks:** Automation must treat as unsupported capability.
- **Study notes:** Message emphasizes emulation not enabled.

### `sources/virtualization-containers/qemu/stubs/qmp-quit.c`
- **Purpose:** Stub for QMP quit command.
- **Important symbols/config:** `qmp_quit` calls `g_assert_not_reached()`.
- **Dependencies:** control QAPI + QMP registry.
- **Integration role:** Strong guard that this command should not execute in this binary flavor.
- **Risks:** Fatal assertion if exposed/invoked.
- **Study notes:** Pair with command-availability stub (always true) as a potential mismatch risk.

### `sources/virtualization-containers/qemu/stubs/qom-compat-properties.c`
- **Purpose:** User emulation stub for compat property application.
- **Important symbols/config:** `object_apply_compat_props` no-op.
- **Dependencies:** `qom/compat-properties.h`.
- **Integration role:** Lets object model code compile without system compat matrix.
- **Risks:** Missing legacy compatibility tweaks.
- **Study notes:** Relevant for device/version compatibility only in system emulation.

### `sources/virtualization-containers/qemu/stubs/qtest.c`
- **Purpose:** Stub variable backing qtest gating.
- **Important symbols/config:** defines global `bool qtest_allowed`.
- **Dependencies:** `system/qtest.h`.
- **Integration role:** Provides required symbol even when full qtest infra absent.
- **Risks:** Default initialization (`false`) can disable test-only code paths unless set elsewhere.
- **Study notes:** Pure data stub, no behavior.

### `sources/virtualization-containers/qemu/stubs/ram-block.c`
- **Purpose:** Stub RAMBlock accessor/iteration/notifier APIs.
- **Important symbols/config:** accessors return `0`/`NULL`; notifier ops no-op; foreach/discard APIs return success.
- **Dependencies:** `ramlist.h`, `ramblock.h`, `memory.h`.
- **Integration role:** Enables code sharing without real RAM block bookkeeping.
- **Risks:** False-success and zero-valued addresses can hide missing memory plumbing.
- **Study notes:** High-risk area if mistakenly used for actual memory operations.

### `sources/virtualization-containers/qemu/stubs/replay-mode.c`
- **Purpose:** Defines global replay mode symbol.
- **Important symbols/config:** `ReplayMode replay_mode;` (zero-init by default).
- **Dependencies:** `system/replay.h`.
- **Integration role:** Satisfies linker for replay references.
- **Risks:** Implicit default mode may be interpreted as disabled/normal depending enum.
- **Study notes:** Validate enum zero value in header.

### `sources/virtualization-containers/qemu/stubs/replay-tools.c`
- **Purpose:** Stubs for replay utility hooks used by main loop/async/char paths.
- **Important symbols/config:** `replay_events_enabled=false`; checkpoint returns true; several APIs `abort()`; BH scheduling delegates to normal async helpers.
- **Dependencies:** replay headers + `qemu/aio.h`.
- **Integration role:** Allows non-replay builds to reuse shared code while bypassing deterministic record/replay.
- **Risks:** Fatal abort on accidental replay data paths; partial passthrough may obscure that replay is disabled.
- **Study notes:** Mix of no-op, passthrough, and abort is intentional but subtle.

### `sources/virtualization-containers/qemu/stubs/replay.c`
- **Purpose:** Core replay stubs.
- **Important symbols/config:** finish/save no-op; read returns 0; reverse ops false.
- **Dependencies:** `exec/replay-core.h`.
- **Integration role:** Disables replay while keeping API surface stable.
- **Risks:** Callers may interpret default reads as valid deterministic input.
- **Study notes:** Compare with `replay-tools.c` for full disabled-mode behavior.

### `sources/virtualization-containers/qemu/stubs/runstate-check.c`
- **Purpose:** Minimal runstate predicate stub.
- **Important symbols/config:** `runstate_check(state)` true only for `RUN_STATE_PRELAUNCH`.
- **Dependencies:** `system/runstate.h`.
- **Integration role:** Gives deterministic default in reduced builds.
- **Risks:** Any state-dependent logic beyond prelaunch is effectively disabled.
- **Study notes:** Useful sentinel for flows that should not advance VM lifecycle here.

### `sources/virtualization-containers/qemu/stubs/sysbus.c`
- **Purpose:** Stub default sysbus getter.
- **Important symbols/config:** `sysbus_get_default()` returns `NULL`.
- **Dependencies:** `hw/core/qdev.h`.
- **Integration role:** Lets device code compile without instantiated system bus.
- **Risks:** Null checks mandatory; system device attach paths unavailable.
- **Study notes:** Often paired with user-mode/test builds.

### `sources/virtualization-containers/qemu/stubs/trace-control.c`
- **Purpose:** Functional trace dynamic state toggling for stub builds.
- **Important symbols/config:** `trace_event_set_state_dynamic_init` forwards; dynamic setter validates static-enabled, updates `ev->dstate` and `trace_events_enabled_count`.
- **Dependencies:** `trace/control.h` and trace globals/macros.
- **Integration role:** Unlike many stubs, this preserves meaningful runtime behavior for tracing control.
- **Risks:** Ignores vCPU property by design (commented), so semantics differ from full target-aware tracing.
- **Study notes:** Important non-noop stub; supports tracing workflows in target-less tools.

### `sources/virtualization-containers/qemu/stubs/uuid.c`
- **Purpose:** UUID query fallback.
- **Important symbols/config:** allocates `UuidInfo`, sets `UUID` to `UUID_NONE`.
- **Dependencies:** machine QAPI + `qemu/uuid.h`.
- **Integration role:** Provides stable placeholder UUID when machine-specific UUID unavailable.
- **Risks:** Consumers may treat placeholder as real identity.
- **Study notes:** Memory ownership follows QAPI object return conventions.

### `sources/virtualization-containers/qemu/stubs/vm-stop.c`
- **Purpose:** VM stop request stubs.
- **Important symbols/config:** both prepare/request functions `abort()`.
- **Dependencies:** `system/runstate.h`.
- **Integration role:** Guards against invoking VM lifecycle stop in unsupported binaries.
- **Risks:** Fatal on accidental shutdown/control path calls.
- **Study notes:** Pair with `runstate-check.c` for lifecycle constraints.

### `sources/virtualization-containers/qemu/stubs/vmstate.c`
- **Purpose:** Migration/vmstate registration and mode stubs.
- **Important symbols/config:** register returns success; unregister no-op; migratable check true; `migrate_mode()` returns `MIG_MODE_NORMAL`.
- **Dependencies:** `migration/vmstate.h`, migration QAPI types/options.
- **Integration role:** Keeps device/vmstate code linkable without active migration engine.
- **Risks:** False-success registration may hide missing migration serialization.
- **Study notes:** Combined with blocker stubs can make migration appear enabled superficially.

### `sources/virtualization-containers/qemu/stubs/win32-kbd-hook.c`
- **Purpose:** Win32 keyboard hook stubs.
- **Important symbols/config:** set-window/grab are no-ops.
- **Dependencies:** `ui/win32-kbd-hook.h`.
- **Integration role:** Avoids platform hook dependency when feature not present.
- **Risks:** Host keyboard grab behavior absent.
- **Study notes:** Platform-specific optional UX functionality.

### `sources/virtualization-containers/qemu/stubs/xen-hw-stub.c`
- **Purpose:** Xen hardware integration stubs (IRQ routing, interrupt controller, framebuffer, PC init).
- **Important symbols/config:** many returns `-1`/`NULL`/`0`; side-effect functions no-op.
- **Dependencies:** Xen headers plus PCI/x86 machine types via included interfaces.
- **Integration role:** Supplies Xen symbol set in non-Xen builds.
- **Risks:** Extensive capability surface; accidental runtime usage yields partial failures.
- **Study notes:** Error-return conventions vary by API (`-1` vs `0`), so caller checks matter.

