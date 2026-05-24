# Research: sources/virtualization-containers/qemu/plugins/win32_linker.c

Source group: `group-036554-81b5b25009e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/plugins/api-system.c`
- **Purpose:** System-mode implementations of plugin APIs that are mode-specific (hardware address queries, virtual time control). Also returns `NULL/0` for binary-path/code-range queries in system mode.
- **Important symbols/config:**
  - `qemu_plugin_get_hwaddr(...)` uses `current_cpu`, `get_mmuidx(info)`, `tlb_plugin_lookup(...)`.
  - `static __thread struct qemu_plugin_hwaddr hwaddr_info` stores per-thread lookup result.
  - Time control gate: `static bool has_control`, `static Error *migration_blocker`.
- **Dependencies:** TLB/plugin memory helpers, `CPUState`, migration blocker API (`migrate_add_blocker`), async CPU execution (`async_run_on_cpu`), virtual clock API.
- **Integration role:** Bridges plugin memory callbacks to system MMU/TLB state; offers optional plugin-driven virtual-time advancement via a capability handle.
- **Risks:**
  - Returned hwaddr pointer is thread-local shared state; caller must not persist assumptions across calls.
  - Invalid call path logs `error_report("invalid use...")` and returns `NULL`.
  - Enabling time control permanently adds a migration blocker for this process lifetime.
- **Study notes:** Check how plugin authors are expected to validate handle ownership (`handle == &has_control`) and how this interacts with multi-plugin scenarios.

## `sources/virtualization-containers/qemu/plugins/api-user.c`
- **Purpose:** User-mode-only plugin API implementations; most system-memory/time APIs are explicit no-ops.
- **Important symbols/config:**
  - HW address APIs return inert values (`NULL`, `false`, `0`, `"Invalid"`).
  - `qemu_plugin_request_time_control()` always `NULL`.
  - `qemu_plugin_update_ns(...)` logs `LOG_UNIMP`.
- **Dependencies:** Plugin API header and QEMU logging.
- **Integration role:** Keeps ABI surface consistent while clearly disabling unsupported semantics in user mode.
- **Risks:** Plugins assuming system-mode capabilities may silently get no data unless they check return values.
- **Study notes:** Useful contrast file for mode capability detection/guarding in plugin code.

## `sources/virtualization-containers/qemu/plugins/api.c`
- **Purpose:** Main exported plugin API implementation (registration, instruction/TB queries, memory/register access, scoreboards, output helpers).
- **Important symbols/config:**
  - Registration wrappers funnel into internal helpers (`plugin_register_cb`, `plugin_register_dyn_cb__udata`, `plugin_register_vcpu_mem_cb`, etc.).
  - `tb_is_mem_only()` suppresses TB/insn execution callbacks for `CF_MEMI_ONLY` translations.
  - Instruction/TB query functions: `qemu_plugin_tb_*`, `qemu_plugin_insn_*`.
  - Memory metadata/value decode: `qemu_plugin_mem_*`, `qemu_plugin_mem_get_value`.
  - Register handle encoding: `desc.handle = (gdb_reg << 1) | readonly_bit`.
  - HW-address read/write APIs map `MemTxResult` to plugin-specific result enums under `CONFIG_SOFTMMU`.
  - Scoreboard/per-vCPU counters via `qemu_plugin_scoreboard_*` and `qemu_plugin_u64_*`.
- **Dependencies:** TCG context (`tcg_ctx`), translator/disassembler, symbol lookup, gdbstub register APIs, debug memory access APIs, address-space APIs, plugin core internals.
- **Integration role:** Public API boundary between external plugins and internal execution/translation machinery.
- **Risks:**
  - Heavy reliance on `current_cpu`/`tcg_ctx` context with `g_assert` in many paths.
  - Register handle bit-packing is opaque and easy to misuse outside API contracts.
  - Scoreboard updates are plain writes (no atomicity guarantees shown here).
  - `qemu_plugin_tb_vaddr()` uses global disas context, not fields from `tb` directly.
- **Study notes:** Read alongside `plugin.h` and `core.c` to understand callback flag permissions (`QEMU_PLUGIN_CB_*`) and safe call contexts.

## `sources/virtualization-containers/qemu/plugins/core.c`
- **Purpose:** Core runtime for plugin callback lifecycle, event dispatch, vCPU hook integration, dynamic callback arrays, and scoreboard management.
- **Important symbols/config:**
  - Global state: `struct qemu_plugin_state plugin`.
  - Callback records: `struct qemu_plugin_cb` + per-event RCU lists.
  - Event-mask propagation per CPU via `plugin_cpu_update__async` and `cpu->plugin_state->event_mask`.
  - Callback dispatchers (`plugin_vcpu_cb__simple`, `plugin_vcpu_cb__discon`, syscall callbacks) run with CFI disabled due to external function pointers.
  - Scoreboard growth path `plugin_grow_scoreboards__locked` may enter exclusive section and flush TBs.
  - `plugin_init` constructor initializes lists/locks/hash tables and registers `atexit`.
- **Dependencies:** QEMU locking/RCU primitives, CPU iteration/hooks, TB flush/exclusive execution, TCG helper metadata (`TCGHelperInfo`), hash table (`qht`), plugin loader/core shared state.
- **Integration role:** Execution-time control plane connecting registered plugin callbacks with translation/runtime events.
- **Risks:**
  - Complex concurrency: recursive lock + RCU + async CPU callbacks + exclusive sections.
  - Misordered lock/exclusive handling could deadlock (code comments explicitly constrain ordering).
  - Callback invocation from external modules bypasses CFI checks by design.
  - Plugin callback may uninstall itself mid-iteration; code uses SAFE iterators but extensions must preserve this pattern.
- **Study notes:** Focus on lifecycle transitions (`installing`, `uninstalling`, `resetting`) and callback flag switching around each callback invocation.

## `sources/virtualization-containers/qemu/plugins/loader.c`
- **Purpose:** Parses `-plugin` options, loads plugin shared objects, validates API version, assigns IDs, and handles reset/uninstall teardown.
- **Important symbols/config:**
  - `qemu_plugin_opts` parser list; custom `plugin_add` supports multi-plugin and key/value argument construction.
  - Loader checks required symbols: `qemu_plugin_install`, `qemu_plugin_version`.
  - Version gate against `QEMU_PLUGIN_MIN_VERSION` and `QEMU_PLUGIN_VERSION`.
  - ID allocation uses `xorshift64star` with hash-table collision checks.
  - Teardown path `plugin_reset_uninstall(...)` flushes TBs before destroy when CPUs exist.
- **Dependencies:** GLib modules (`g_module_*`), QEMU opts parsing, plugin core state/lock, TB flush, async safe CPU execution.
- **Integration role:** Entry/exit manager for plugin modules, coordinating with core callback state and translation cache safety.
- **Risks:**
  - If plugin install fails, loader must force cleanup (`plugin_reset_uninstall`) to avoid leaked callbacks/resources.
  - Calling uninstall from install is treated as a bug and aborts.
  - Argument compatibility warning path (`arg=` deprecated) may surprise older plugin invocations.
- **Study notes:** Pair with `core.c` for full uninstall/reset semantics and lock ownership expectations.

## `sources/virtualization-containers/qemu/plugins/meson.build`
- **Purpose:** Build wiring for plugin subsystem, exported symbols, mode-specific source sets, and Windows-specific linker artifacts.
- **Important symbols/config:**
  - Early exit when `-Dplugins=false`.
  - Generates `qemu-plugin.symbols` via `scripts/qemu-plugin-symbols.py`.
  - Non-modules export control:
    - Darwin: `-exported_symbols_list`.
    - Other non-Windows: `--dynamic-list=...`.
  - Windows:
    - Generates `.def` and delay-import library (`dlltool`/`llvm-dlltool`).
    - Adds `win32_linker.c` and linker flags (`-delayload=qemu.exe` for clang/lld path).
  - Source partition:
    - user-only: `user.c`, `api-user.c`
    - system-only: `system.c`, `api-system.c`
    - both: `api.c`, `core.c`
    - common: `loader.c`
- **Dependencies:** Meson, Python, sed, dlltool/llvm-dlltool, GLib dependency object.
- **Integration role:** Ensures plugins can link against correct exported API surface across host OS/toolchains.
- **Risks:** Platform-specific symbol export/link behavior is fragile; Windows toolchain branching (`clang` vs gcc/ld) is easy to break.
- **Study notes:** Good map of architectural split (user/system/common) and ABI export policy.

## `sources/virtualization-containers/qemu/plugins/plugin.h`
- **Purpose:** Internal shared declarations/state for plugin subsystem (not public plugin ABI header).
- **Important symbols/config:**
  - `QEMU_PLUGIN_MIN_VERSION 2`.
  - `struct qemu_plugin_state`: ctx lists, callback lists, ID/CPU hash maps, scoreboards, event mask bitmap, recursive lock, dynamic callback array HT, `num_vcpus`.
  - `struct qemu_plugin_ctx`: module handle, plugin ID, per-event callbacks, descriptor, lifecycle flags (`installing`, `uninstalling`, `resetting`).
  - Prototypes for registration, reset/uninstall, dynamic callback construction, scoreboard helpers, mode-info fill.
- **Dependencies:** GLib module support, QEMU queue/hash table infrastructure, public `qemu/plugin.h` types.
- **Integration role:** Contract layer between `core.c`, `loader.c`, and mode-specific helpers.
- **Risks:** Locking and lifecycle fields are shared mutable state; misuse outside guarded API paths can corrupt plugin subsystem behavior.
- **Study notes:** Use as index for internal APIs and ownership boundaries before deep-diving implementation files.

## `sources/virtualization-containers/qemu/plugins/system.c`
- **Purpose:** System-emulation mode helper for populating plugin-visible runtime info.
- **Important symbols/config:** `qemu_plugin_fillin_mode_info` sets:
  - `info->system_emulation = true`
  - `info->system.smp_vcpus = ms->smp.cpus`
  - `info->system.max_vcpus = ms->smp.max_cpus`
- **Dependencies:** Machine/device model (`qdev_get_machine`, `MachineState`), plugin info struct.
- **Integration role:** Supplies loader/plugin install path with mode-specific metadata.
- **Risks:** Assumes machine object is available and castable at call time.
- **Study notes:** Compare with `user.c` to understand minimal mode info contract.

## `sources/virtualization-containers/qemu/plugins/user.c`
- **Purpose:** User-mode helper for plugin mode info.
- **Important symbols/config:** `qemu_plugin_fillin_mode_info` only sets `info->system_emulation = false`.
- **Dependencies:** Plugin info struct.
- **Integration role:** User-mode counterpart to `system.c`; communicates feature surface expectations to plugins.
- **Risks:** Minimal metadata means plugins must branch on mode for unsupported system fields.
- **Study notes:** Keep in mind when interpreting plugin install-time behavior portability.

## `sources/virtualization-containers/qemu/plugins/win32_linker.c`
- **Purpose:** Windows delay-load failure hook to resolve plugin references to `"qemu.exe"` against the current executable module.
- **Important symbols/config:**
  - Global hook: `PfnDliHook __pfnDliFailureHook2 = dll_failure_hook`.
  - On `dliFailLoadLib` and `pdli->szDll == "qemu.exe"`, returns `GetModuleHandle(NULL)`.
- **Dependencies:** Windows API (`windows.h`) and delay-load API (`delayimp.h`).
- **Integration role:** Enables Windows plugin delay-import strategy used by Meson-generated delay library even when executable name differs.
- **Risks:** Narrow special-case behavior; only handles one failure mode and one DLL name.
- **Study notes:** Read together with Windows branch in `meson.build` to understand full linking/runtime resolution flow.

