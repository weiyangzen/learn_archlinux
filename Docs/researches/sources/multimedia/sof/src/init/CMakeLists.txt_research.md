# Research: sources/multimedia/sof/src/init/CMakeLists.txt

Source group: `group-025904-f91e004771e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/init/CMakeLists.txt`

**Purpose**
- Zephyr-only build wiring for `src/init`.
- Adds `init.c` and `ext_manifest.c` into the Zephyr library target.

**Important symbols/configuration**
- `is_zephyr(zephyr)`: gates behavior to Zephyr builds.
- `zephyr_library_sources(...)`: compile-unit inclusion list.

**Dependencies**
- Relies on Zephyr CMake helpers/macros (`is_zephyr`, `zephyr_library_sources`).
- No non-Zephyr fallback path in this file.

**Integration role**
- Entry point that ensures both initialization logic and extended manifest metadata are linked into firmware when building with Zephyr.

**Risks**
- Silent omission in non-Zephyr builds (intentional here, but easy to miss if porting).
- Any new init source in this directory must be manually added or it won’t compile.

**Study notes**
- Minimal file; real behavior is entirely in `init.c` and `ext_manifest.c`.


## `sources/multimedia/sof/src/init/README.md`

**Purpose**
- Architectural documentation for DSP initialization and extended firmware manifest in `src/init`.
- Explains primary/secondary core boot flow and metadata elements exposed to host.

**Important symbols/configuration discussed**
- Primary path: `sof_init()` → `primary_core_init()` via `SYS_INIT(..., POST_KERNEL, ...)`.
- Secondary path: `secondary_core_init()`, `check_restore()`, cold-boot vs restore split.
- Manifest structures: `ext_man_fw_ver`, `ext_man_cc_ver`, `ext_man_probe`, `ext_man_dbg_info`, `ext_man_config`.

**Dependencies**
- Zephyr init framework (`SYS_INIT`, boot levels).
- SOF subsystems (trace, notifier, PM runtime, scheduler, IPC/mailbox, IDC, AMS).
- Host-side parser expectations for `.fw_metadata` contents.

**Integration role**
- Serves as cross-component map between RTOS boot, SOF runtime bring-up, and host firmware capability discovery.

**Risks**
- Documentation drift risk: sequence diagrams and prose may diverge from code/config guards.
- Some behavior is conditional; readers must verify active `CONFIG_*` options in build.

**Study notes**
- Good orientation doc, but treat as design intent; confirm with `init.c` and `ext_manifest.c` for exact runtime/build-time behavior.


## `sources/multimedia/sof/src/init/ext_manifest.c`

**Purpose**
- Defines static extended manifest elements placed in `.fw_metadata` for host-side capability/version discovery before firmware load.

**Important symbols/configuration**
- Section/alignment placement: `__section(".fw_metadata")`, `__aligned(EXT_MAN_ALIGN)`.
- Manifest entries:
  - `ext_man_fw_ver` (`EXT_MAN_ELEM_FW_VERSION`): firmware/ABI/hash/build metadata.
  - `ext_man_cc_ver` (`EXT_MAN_ELEM_CC_VERSION`): compiler identity/options.
  - `ext_man_probe` (`EXT_MAN_ELEM_PROBE_INFO`) behind `#if CONFIG_PROBE`.
  - `ext_man_dbg_info` (`EXT_MAN_ELEM_DBG_ABI`): debug ABI version.
  - `ext_man_config` (`EXT_MAN_ELEM_CONFIG_DATA`): key/value config dictionary.
- Reproducibility behavior:
  - `#if BLD_COUNTERS`: includes real build/date/time.
  - Else uses fixed placeholders (`build = -1`, deterministic strings).
- Dictionary sizing contract:
  - `CONFIG_ELEM_CNT (EXT_MAN_CONFIG_LAST_ELEM - 1)` plus warning comment to increment when adding elements.

**Dependencies**
- ABI and struct definitions from `kernel/ext_manifest.h`, `kernel/abi.h`, `user/abi_dbg.h`.
- Version/toolchain macros from `sof_versions.h`, `sof/compiler_info.h`.
- Feature macros (`CONFIG_PROBE`, `CONFIG_DEBUG_MEMORY_USAGE_SCAN`, etc.).

**Integration role**
- Producer side of firmware metadata ABI consumed by host drivers/tools.
- Couples build-time config to runtime-discoverable capabilities.

**Risks**
- Manifest/schema drift: wrong `elem_size`, enum ordering, or `CONFIG_ELEM_CNT` mismatch can break parsers.
- Compile-time macro omissions can emit incomplete/misleading metadata.
- Deterministic build placeholders may confuse diagnostics if consumers expect real timestamp/build counter.

**Study notes**
- Verify host parser assumptions for each `EXT_MAN_ELEM_*` and config key.
- Any new config element needs coordinated enum/count and parser-side support.


## `sources/multimedia/sof/src/init/init.c`

**Purpose**
- Core SOF runtime initialization orchestration on Zephyr.
- Handles primary-core boot path; includes conditional secondary-core bring-up/restore support.

**Important symbols/configuration**
- Global context:
  - `static struct sof sof;`
  - `sof_get()` exported via `EXPORT_SYMBOL`.
- Primary init path:
  - `sof_init()` registered with `SYS_INIT(sof_init, POST_KERNEL, 99)`.
  - `primary_core_init(...)` performs context setup, logging timestamp setup, trace/notifier/PM init, platform init, optional AMS, optional IPC4 FW register ABI write, optional LP SRAM unpack, then `task_main_start(sof)`.
- Secondary-core path (`#if CONFIG_MULTICORE`):
  - `check_restore()` infers cold boot vs retained-state restore from allocated core structures (`idc`, notifier, schedulers).
  - `secondary_core_init(...)` initializes notifier, LL/DP schedulers, IDC, optional AMS, optional dynamic clock adjustment.
- Version/logging:
  - `print_version_banner()` under `CONFIG_ZEPHYR_LOG`, includes ABI/debug ABI and source hash info.
- Optional features guarded by config:
  - `CONFIG_TRACE`, `CONFIG_ZEPHYR_LOG`, `CONFIG_LOG_MODE_MINIMAL`,
  - `CONFIG_ZEPHYR_DP_SCHEDULER`, `CONFIG_AMS`,
  - `CONFIG_IPC_MAJOR_4`, `CONFIG_NO_SECONDARY_CORE_ROM`,
  - `CONFIG_KCPS_DYNAMIC_CLOCK_CONTROL`,
  - `CONFIG_SOF_TELEMETRY_IO_PERFORMANCE_MEASUREMENTS`,
  - `CONFIG_SOF_USERSPACE_LL`.

**Dependencies**
- RTOS: init, interrupts, tasking, timing/log timestamp interfaces.
- SOF subsystems: trace, notifier, PM runtime, schedulers (LL/DP), IDC, AMS, platform init, panic handling.
- IPC4 mailbox/register layout when enabled.
- Memory/cache ops in `lp_sram_unpack()` (`memcpy_s`, `dcache_writeback_region`).

**Integration role**
- Central handoff point from Zephyr boot to SOF runtime scheduling.
- Establishes system services order and ensures platform-specific init occurs before main task loop.
- Provides secondary-core initialization path for multicore DSP deployments.

**Risks**
- Initialization ordering is critical; regressions can cause hard boot failures or silent subsystem misbehavior.
- `secondary_core_restore()` is currently a stub (`return 0`), so restore flows may be underimplemented depending on platform expectations.
- `check_restore()` uses pointer-presence heuristics; possible false positives/negatives if memory retention assumptions change.
- `lp_sram_unpack()` trusts manifest layout/content; malformed entries could cause unsafe memory copies without local bounds validation.
- Mixed error handling style (panic on platform init failure vs logged non-fatal AMS failure) may obscure failure semantics.

**Study notes**
- For debugging boot issues, map trace points (`TRACE_BOOT_*`) to expected sequence and active `CONFIG_*`.
- Validate platform-specific `platform_init()` and task scheduler startup interactions first; they are primary convergence points.


