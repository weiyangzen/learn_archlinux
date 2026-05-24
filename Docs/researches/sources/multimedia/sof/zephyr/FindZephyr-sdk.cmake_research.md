# Research: sources/multimedia/sof/zephyr/FindZephyr-sdk.cmake

Source group: `group-026231-9ae997ef4caf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/sof/zephyr/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/zephyr/CMakeLists.txt)
- **Purpose:** Top-level Zephyr build orchestration for SOF, gated by `CONFIG_SOF_FULL_ZEPHYR_APPLICATION`; wires sources, platform selection, LLEXT module build flow, include paths, linker snippets, and generated metadata.
- **Important symbols/config:** `sof_llext_build()`, `sof_append_relative_path_definitions()`, global property `SOF_LLEXT_LAST_TARGET`, `SOF` interface lib, `modules_sof` Zephyr lib, platform selectors (`CONFIG_SOC_*`, `CONFIG_ZEPHYR_POSIX`), `PLATFORM` fatal check, `CONFIG_SOF_USERSPACE_INTERFACE_DMA`, `CONFIG_LIBRARY_BASE_ADDRESS`.
- **Dependencies:** Zephyr CMake APIs (`zephyr_library_sources*`, `add_llext_*`, `zephyr_linker_sources`, `zephyr_syscall_header`), Python scripts (`llext_link_helper.py`, `llext_offset_calc.py`, `llext_write_uuids.cmake`), west/rimage signing path, generated headers (`autoconf.h`, `uuid-registry.h`).
- **Integration role:** Main bridge from SOF tree into Zephyr module/app build, including legacy XTOS-shared CMake compatibility macros and per-SoC source composition.
- **Risks:** Very high coupling and conditional complexity; platform coverage depends on many `CONFIG_SOC_*` branches; LLEXT build serialization is global-state based; several temporary compatibility wrappers and migration comments indicate ongoing transition risk.
- **Study notes:** Track migration boundaries labeled “will transition to Zephyr” and “old way below”; LLEXT chain and post-build packaging are critical for runtime module loading.

### [sources/multimedia/sof/zephyr/FindZephyr-sdk.cmake](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/zephyr/FindZephyr-sdk.cmake)
- **Purpose:** Minimal SDK locator copied from Zephyr to find `Zephyr-sdk` in common prefixes.
- **Important symbols/config:** `find_package(Zephyr-sdk ... REQUIRED QUIET CONFIG PATHS ...)`, output of `ZEPHYR_SDK_INSTALL_DIR`.
- **Dependencies:** CMake package config for Zephyr SDK.
- **Integration role:** Utility for tooling/scripts that need SDK autodetection behavior without importing full upstream finder logic.
- **Risks:** Hardcoded path list can diverge from upstream behavior; quiet mode may hide diagnostic detail until fatal.
- **Study notes:** Used alongside Docker scripts that intentionally manipulate SDK autodetect behavior.

### [sources/multimedia/sof/zephyr/Kconfig](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/zephyr/Kconfig)
- **Purpose:** SOF-on-Zephyr feature matrix and policy toggles.
- **Important symbols/config:** `SOF_FULL_ZEPHYR_APPLICATION`, userspace family (`SOF_USERSPACE_*`), heap sizing (`SOF_ZEPHYR_HEAP_SIZE`, shared/private heap sizes), virtual memory (`SOF_VREGIONS`, `VIRTUAL_HEAP`, region size), scheduler/pipeline flags (`PIPELINE_2_0`, `ZEPHYR_DP_SCHEDULER`, `DMA_DOMAIN`), boot test toggles.
- **Dependencies:** Zephyr core symbols (`USERSPACE`, `ACE`, `IPC_MAJOR_4`, `ZTEST`, SoC symbols), plus `rsource "../Kconfig.sof"`.
- **Integration role:** Controls what CMake and runtime code paths are compiled and enabled across architectures.
- **Risks:** Large number of interdependent options/select/imply chains; memory-size options can violate physical limits if misconfigured.
- **Study notes:** Userspace + heap configs are the most sensitive cluster for correctness and memory pressure.

### [sources/multimedia/sof/zephyr/README](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/zephyr/README)
- **Purpose:** Historical overview of SOF migration from XTOS to Zephyr and legacy build/test hints.
- **Important symbols/config:** Points to official build docs URL; QEMU and logging options (`LOG_BACKEND_XTENSA_SIM`, `LOG_PRINTK`, `-semihosting`).
- **Dependencies:** External repos/tools (`qemu` branch, xtensa build scripts).
- **Integration role:** Context doc for transition-era workflows.
- **Risks:** Contains legacy instructions and branch references that may age quickly.
- **Study notes:** Treat as background; prefer linked official docs for current procedures.

### [sources/multimedia/sof/zephyr/boot_test.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/zephyr/boot_test.c)
- **Purpose:** Minimal boot-test entrypoint using Zephyr ztest.
- **Important symbols/config:** `ZTEST_SUITE(sof_boot, ...)`, `sof_run_boot_tests()` calling `ztest_run_all(NULL, false, 1, 1)`.
- **Dependencies:** Zephyr logging and ztest, SOF boot test header.
- **Integration role:** Executes registered boot self-tests when enabled by Kconfig/build.
- **Risks:** Behavior depends on broader ztest registration elsewhere; this file itself has no test cases.
- **Study notes:** Main value is hook wiring, not test logic.

### [sources/multimedia/sof/zephyr/docker-build.sh](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/zephyr/docker-build.sh)
- **Purpose:** Wrapper to run SOF Zephyr build inside container with environment normalization.
- **Important symbols/config:** Unsets `ZEPHYR_BASE` and `ZEPHYR_SDK_INSTALL_DIR`, amends `PATH` for `sparse`, auto-selects `-u` for west init/update, calls `xtensa-build-zephyr.py`.
- **Dependencies:** Docker image layout assumptions (`/opt/toolchains`, `/opt/sparse`), SOF build script.
- **Integration role:** CI/local reproducible entrypoint for containerized build runs.
- **Risks:** Relies on image internals and symlink hack to restore autodetection; fragile if image conventions change.
- **Study notes:** Script explicitly documents rationale for overriding Zephyr CI SDK discovery policy.

### [sources/multimedia/sof/zephyr/docker-run.sh](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/zephyr/docker-run.sh)
- **Purpose:** Runs arbitrary commands in pinned `thesofproject/zephyr-lite:v0.29.0` container against mounted west workspace.
- **Important symbols/config:** `run_command()` wrapper, `SOF_DOCKER_RUN` TTY handling, env passthrough (`REAL_CC`, proxies), `sudo-cwd.sh` execution.
- **Dependencies:** `docker`, `west topdir`, selected image tag.
- **Integration role:** Stable execution wrapper for tooling/debug/build commands in controlled container environment.
- **Risks:** Hard-pinned image tag can drift from CI expectations; depends on local Docker and west workspace validity.
- **Study notes:** Comments clarify tag semantics and manual image tag override strategy.

### [sources/multimedia/sof/zephyr/edf_schedule.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/zephyr/edf_schedule.c)
- **Purpose:** Zephyr-backed EDF scheduler adapter for SOF tasks.
- **Important symbols/config:** `edf_workq`, `edf_work_handler()`, scheduler ops (`schedule_task*` callbacks), `scheduler_init_edf()`, `schedule_task_init_edf*()`, stack via `CONFIG_STACK_SIZE_EDF`, priority via `CONFIG_EDF_THREAD_PRIORITY`.
- **Dependencies:** SOF task/scheduler APIs, Zephyr work queue/thread APIs, system heap assignment (`sof_sys_heap_get()`).
- **Integration role:** Maps SOF task lifecycle/state machine onto Zephyr delayable work queue semantics.
- **Risks:** Cancellation/state transitions can race if callers assume stronger guarantees; budgeted init currently ignores `cycles_budget`.
- **Study notes:** Key behavior is reschedule by deadline ticks and single dedicated work queue thread.

### [sources/multimedia/sof/zephyr/lib.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/zephyr/lib.c)
- **Purpose:** Provides vector-prefixed memory helper symbols.
- **Important symbols/config:** `__vec_memcpy`, `__vec_memset` forwarding to `memcpy`/`memset`.
- **Dependencies:** `rtos/string.h`.
- **Integration role:** Likely satisfies expected symbol names from optimized/vectorized call sites or toolchain ABI expectations.
- **Risks:** Thin wrappers; correctness delegated to libc/RTOS implementations.
- **Study notes:** No extra logic beyond symbol indirection.

### [sources/multimedia/sof/zephyr/module.yml](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/zephyr/module.yml)
- **Purpose:** Registers SOF as a Zephyr module and advertises sample app path.
- **Important symbols/config:** `name: sof`, `samples: - app/`; relies on default `cmake` and `kconfig` paths.
- **Dependencies:** Zephyr module discovery (`west`/module metadata parsing).
- **Integration role:** Entry metadata enabling Zephyr to discover and attempt building this module.
- **Risks:** If module layout changes, defaults may break silently until build discovery step.
- **Study notes:** Kept intentionally minimal.

### [sources/multimedia/sof/zephyr/schedule.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/zephyr/schedule.c)
- **Purpose:** Exposes per-core scheduler registry accessor for architecture layer.
- **Important symbols/config:** static `_schedulers[CONFIG_CORE_COUNT]`, `arch_schedulers_get()`, `EXPORT_SYMBOL`.
- **Dependencies:** SOF scheduler APIs and CPU ID helpers.
- **Integration role:** Core glue so scheduler framework resolves current-core scheduler set.
- **Risks:** Assumes valid `cpu_get_id()` indexing within `CONFIG_CORE_COUNT`.
- **Study notes:** Tiny but foundational ABI surface via exported symbol.

### [sources/multimedia/sof/zephyr/sof_shell.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/zephyr/sof_shell.c)
- **Purpose:** Adds Zephyr shell commands for SOF runtime diagnostics/testing.
- **Important symbols/config:** `sof test_inject_sched_gap` and `sof module_heap_usage`; `SOF_TEST_INJECT_SCHED_GAP_USEC`; uses `domain_block/unblock()` and `module_adapter_heap_usage()`.
- **Dependencies:** Zephyr shell/kernel, SOF runtime (`sof_get`, IPC component list, module adapter APIs).
- **Integration role:** Operator-facing debug interface in firmware for scheduling perturbation and per-module heap telemetry.
- **Risks:** Injected scheduling gaps intentionally disturb timing; parsing via `strtol` minimal validation; cross-core reliability caveat noted.
- **Study notes:** Useful for field triage of DP timing and userspace/module memory behavior.

### [sources/multimedia/sof/zephyr/uuid-snippet.ld](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/zephyr/uuid-snippet.ld)
- **Purpose:** Linker snippet declaring runtime iterable UUID table section.
- **Important symbols/config:** `ITERABLE_SECTION_ROM(sof_uuid_entry, 4)`.
- **Dependencies:** Zephyr linker snippet mechanism and UUID entry producers.
- **Integration role:** Ensures UUID entries are discoverable at runtime via iterable section.
- **Risks:** Alignment/section-name mismatches elsewhere would break discovery.
- **Study notes:** Activated from CMake via `zephyr_linker_sources("ROM_SECTIONS" uuid-snippet.ld)`.

### [sources/multimedia/sof/zephyr/wrapper.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/zephyr/wrapper.c)
- **Purpose:** Large compatibility bridge implementing SOF arch/platform hooks on top of Zephyr primitives during migration from XTOS-native behavior.
- **Important symbols/config:** interrupt wrappers (`interrupt_register/enable/disable` under AMD conditions), notifier/AMS getters, `start_complete()` and `boot_complete()`, timestamp helpers, `poll_for_register_delay()`, custom `k_sys_fatal_error_handler()`, multicore IDC storage under `CONFIG_MULTICORE && CONFIG_SMP`.
- **Dependencies:** Broad SOF subsystems (IPC, pipeline, scheduler, PM, LLEXT manager) and Zephyr kernel/PM/log/fatal APIs.
- **Integration role:** Critical adaptation layer that keeps SOF interfaces stable while delegating execution/runtime control to Zephyr.
- **Risks:** Many stub/linkage-only functions and platform `#if` branches; incomplete IRQ mask/unmask for some paths; fatal handler intentionally crashes in POSIX emulation for stack trace behavior; high maintenance hotspot.
- **Study notes:** This is the key migration file to track for “moved to Zephyr vs still SOF-owned” boundaries and platform-specific exceptions.

