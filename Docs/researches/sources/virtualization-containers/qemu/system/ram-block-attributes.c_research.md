# Research: sources/virtualization-containers/qemu/system/ram-block-attributes.c

Source group: `group-036675-2db58ecc757f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/system/physmem.c`
- **Purpose:** Core of QEMU physical memory management: address-space dispatch, RAM block lifecycle, dirty tracking, MMIO/RAM read-write paths, and host mapping helpers.
- **Important symbols/config:** `RAMList ram_list`, `AddressSpaceDispatch` + `PhysPageMap` multi-level page-section map, `flatview_do_translate()`, `address_space_map()/unmap()`, dirty APIs (`physical_memory_set_dirty_range`, `physical_memory_test_and_clear_dirty`), RAM alloc/free/resize/discard APIs, TCG IOMMU notifier path under `CONFIG_TCG`.
- **Dependencies:** Deeply tied to `memory.c`/`FlatView`, `MemoryRegion`, migration dirty logging, TCG/KVM/Xen backends, `ramblock`/`hostmem`, and optional POSIX/libdaxctl/fallocate/pmem codepaths.
- **Integration role:** This is the central backend behind `address_space_read/write/rw`, DMA mapping, CPU physical memory access, and migration dirty bitmap correctness.
- **Risks:** Very concurrency-sensitive (RCU + ramlist mutex + BQL interactions), many fail-fast `assert()/abort()/exit(1)` paths, backend-specific behavior differences (Xen/KVM/guest_memfd), and discard/remap paths that can affect backing files.
- **Study notes:** Track three planes separately: translation tree build/lookup, dirty-bitmap semantics, and RAMBlock lifecycle. Also inspect generated `memory_ldst.c.inc` callsites to understand fast-path loads/stores.

### `sources/virtualization-containers/qemu/system/qdev-monitor.c`
- **Purpose:** Monitor/QMP-facing dynamic device management (list/help/add/del/sync-config), bus lookup, and completion support.
- **Important symbols/config:** `qdev_alias_table` (arch-filtered aliases), `qdev_get_device_class()`, `qbus_find()` path resolver, `qdev_device_add_from_qdict()`, `qmp_device_add()/qmp_device_del()/qmp_device_sync_config()`, `qemu_device_opts`, `qemu_global_opts`.
- **Dependencies:** QOM/qdev/sysbus, monitor HMP/QMP registry, migration/runstate gates, option parsing, board/machine dynamic-sysbus policy.
- **Integration role:** Main control-plane bridge from CLI/HMP/QMP to runtime device graph mutation.
- **Risks:** Bus names are not unique; alias resolution can be surprising; hotplug blocked by migration/state/board policy; failed add may rely on deferred RCU cleanup (`drain_call_rcu()`).
- **Study notes:** Follow the add flow in order: validate driver -> resolve bus -> hide/hotplug checks -> set ID -> set properties -> realize.

### `sources/virtualization-containers/qemu/system/qemu-seccomp.c`
- **Purpose:** Builds and installs seccomp mode-2 policy from `-sandbox` options using libseccomp.
- **Important symbols/config:** `denylist[]` grouped by bitmask sets (`DEFAULT`, `OBSOLETE`, `PRIVILEGED`, `SPAWN`, `RESOURCECTL`), clone-flag argument filters, `seccomp_start()`, `parse_sandbox()`, `opts_init(seccomp_register)`.
- **Dependencies:** `libseccomp`, `prctl(PR_SET_NO_NEW_PRIVS)`, Linux seccomp APIs, QEMU opts framework.
- **Integration role:** Startup hardening feature; registers sandbox option only when host TSYNC capability is detected.
- **Risks:** Policy install failures abort sandbox setup; behavior depends on host/libseccomp/kernel features; clone filtering is architecture-sensitive (`CLONE_FLAGS_ARG` differs on s390).
- **Study notes:** The policy is allow-by-default with targeted deny rules; action may be upgraded from `TRAP` to `KILL_PROCESS` when kernel supports it.

### `sources/virtualization-containers/qemu/system/qtest.c`
- **Purpose:** Implements QTest server/protocol for functional testing via chardev, including I/O, memory, clock control, IRQ interception, and module loading commands.
- **Important symbols/config:** `QTest` object (`TYPE_QTEST`), `qtest_process_command()` parser, `qtest_process_inbuf()` line framing, `qtest_server_init()/start()`, command callback extension (`qtest_set_command_cb`), IRQ intercept globals.
- **Dependencies:** Chardev frontend, address-space APIs, qdev GPIO/IRQ, virtual clock/timers, module loader.
- **Integration role:** Test harness endpoint used by libqtest/in-process tests to drive and observe VM/device behavior deterministically.
- **Risks:** Many `g_assert` checks on client input (malformed protocol can terminate process), global singleton state (`qtest`, intercept device), and command handlers can affect real VM state directly.
- **Study notes:** Separate synchronous replies (`OK/FAIL`) from async IRQ events; clock commands only work when qtest virtual-time control is enabled.

### `sources/virtualization-containers/qemu/system/ram-block-attributes.c`
- **Purpose:** Implements `RamBlockAttributes` object as a `RamDiscardManager`, tracking per-host-page populated/discarded state via bitmap and notifying listeners.
- **Important symbols/config:** `OBJECT_DEFINE_SIMPLE_TYPE_WITH_INTERFACES(... TYPE_RAM_DISCARD_MANAGER)`, bitmap-based state, `ram_block_attributes_state_change()`, listener register/unregister/replay APIs.
- **Dependencies:** `RAMBlock`/`MemoryRegion`, discard-manager interface, bitmap utilities, trace/error reporting.
- **Integration role:** Supports guest memory attribute transitions (notably private/shared/discard workflows) and synchronizes interested listeners.
- **Risks:** Alignment/range validation is strict; partial state transitions in mixed ranges may stop on callback error; correctness depends on listener implementations.
- **Study notes:** Bitmap semantics are key: populated paths use set bits and discarded paths use cleared bits; granularity is host page size.

### `sources/virtualization-containers/qemu/system/rtc.c`
- **Purpose:** Configures guest RTC base/clock behavior and exposes time conversion helpers.
- **Important symbols/config:** `rtc_base_type` (`utc`/`localtime`/explicit datetime), `rtc_clock` (`host`/`rt`/`vm`), offsets (`rtc_ref_start_datetime`, `rtc_realtime_clock_offset`, `rtc_host_datetime_offset`), `configure_rtc()`.
- **Dependencies:** QEMU clock/timer APIs, option parsing, replay blocker, mc146818 compat property plumbing.
- **Integration role:** Provides canonical RTC reference time used by RTC devices and date-diff logic.
- **Risks:** Invalid option/date parsing exits process; `localtime` mode is replay-incompatible (explicit blocker); timezone/DST behavior depends on libc/local settings.
- **Study notes:** `qemu_ref_timedate()` is the core normalization point; all public helpers derive from it.

### `sources/virtualization-containers/qemu/system/runstate-action.c`
- **Purpose:** Stores and updates configured actions for reboot/shutdown/panic/watchdog events.
- **Important symbols/config:** Global action variables (`reboot_action`, `shutdown_action`, `panic_action`) and `qmp_set_action()`.
- **Dependencies:** QAPI enums and watchdog action setter (`qmp_watchdog_set_action`).
- **Integration role:** QMP control surface for runtime policy of guest-triggered terminal events.
- **Risks:** Global mutable state with minimal guarding here; ordering is intentional (`shutdown` applied last) and should be preserved.
- **Study notes:** Thin API layer; most behavior lives in consumers of these globals and watchdog subsystem.

### `sources/virtualization-containers/qemu/system/runstate-hmp-cmds.c`
- **Purpose:** HMP command handlers for run-state/status and watchdog/action controls.
- **Important symbols/config:** `hmp_info_status()`, `hmp_one_insn_per_tb()`, `hmp_watchdog_action()`, `watchdog_action_completion()`.
- **Dependencies:** QMP run-state/watchdog commands, accelerator object properties, monitor readline completion.
- **Integration role:** Human-monitor CLI veneer over QMP/object property operations.
- **Risks:** Feature availability depends on accelerator property presence; some paths use `error_abort` after parsing assumptions.
- **Study notes:** Useful as a mapping reference from HMP text commands to underlying QMP/property calls.

