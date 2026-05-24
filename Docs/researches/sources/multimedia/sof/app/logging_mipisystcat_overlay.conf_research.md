# Research: sources/multimedia/sof/app/logging_mipisystcat_overlay.conf

Source group: `group-025674-70538d7b9406`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/app/CMakeLists.txt`
- **Purpose:** Defines the Zephyr app target for SOF sample firmware (`project(sample_sof)`), with `src/main.c` as app entry source.
- **Important symbols/config:** `find_package(Zephyr)`, `target_sources(app PRIVATE ...)`, `zephyr_library_include_directories(app PUBLIC ...)`.
- **Dependencies:** Requires Zephyr build system (`$ZEPHYR_BASE`) and SOF source headers under `../src/...`.
- **Integration role:** Bridges this app folder to shared SOF core headers (Xtensa arch include + generic include).
- **Risks:** Relative include paths are brittle if directory layout changes.
- **Study notes:** Header exposure is `PUBLIC`, so transitive compile units can consume SOF headers.

### FILE: `sources/multimedia/sof/app/Kconfig`
- **Purpose:** Applies app-level Kconfig defaults and imports Zephyr + Intel ADSP board defconfig overlays.
- **Important symbols/config:** `SCHED_CPU_MASK_PIN_ONLY`, `SMP_BOOT_DELAY`, `COMPILER_CODEGEN_VLIW` choice defaulting to `..._AUTO` for `xt-clang`.
- **Dependencies:** Depends on `SMP`, `ZEPHYR_TOOLCHAIN_VARIANT`, `SOC_FAMILY_INTEL_ADSP`.
- **Integration role:** Sets baseline scheduler/toolchain behavior before `Kconfig.zephyr`; conditionally pulls Intel ADSP board defaults.
- **Risks:** Toolchain-conditional VLIW default can diverge behavior across compilers.
- **Study notes:** `rsource` inclusion implies platform-specific config path is important for Intel targets.

### FILE: `sources/multimedia/sof/app/ctf_kernel_traces_overlay.conf`
- **Purpose:** Enables Zephyr kernel tracing with CTF output via ADSP memory window backend.
- **Important symbols/config:** `CONFIG_TRACING=y`, `CONFIG_TRACING_CTF=y`, `CONFIG_TRACING_BACKEND_ADSP_MEMORY_WINDOW=y`, sync mode (`ASYNC=n`, `SYNC=y`).
- **Dependencies:** Requires tracing-enabled Zephyr build and ADSP memory-window transport support.
- **Integration role:** Adds low-level runtime observability useful for timing/thread diagnostics.
- **Risks:** Tracing overhead may perturb timing-sensitive audio behavior.
- **Study notes:** Thread metadata is enabled (`THREAD_NAME`, `DEBUG_THREAD_INFO`) for richer trace decode.

### FILE: `sources/multimedia/sof/app/debug_overlay.conf`
- **Purpose:** Debug/test-oriented overlay: assertions, boot-test allowances, GDB stub, and logging defaults.
- **Important symbols/config:** `CONFIG_DEBUG`, `CONFIG_ASSERT`, `CONFIG_GDBSTUB`, `CONFIG_SOF_BOOT_TEST_ALLOWED`, `CONFIG_TEST_EXTRA_STACK_SIZE=7168`, `CONFIG_LOG_RUNTIME_DEFAULT_LEVEL=3`.
- **Dependencies:** Works with Zephyr ztest/test infrastructure and GDB stub support on target.
- **Integration role:** Used for deeper diagnostics and CI-like validation with runtime log filtering expectations.
- **Risks:** Increased stack/memory/runtime cost; some optional safety checks intentionally disabled by default.
- **Study notes:** Commented options (`STACK_SENTINEL`, heap/spin validation) are explicit knobs for heavier debug passes.

### FILE: `sources/multimedia/sof/app/debug_stream_overlay.conf`
- **Purpose:** Enables SOF debug-stream transport and routes assert/exception diagnostics through it.
- **Important symbols/config:** `CONFIG_SOF_DEBUG_STREAM_SLOT`, `..._TEXT_MSG`, `..._THREAD_INFO`, `CONFIG_EXCEPTION_DUMP_HOOK`, `CONFIG_EXCEPTION_DUMP_HOOK_ONLY`, `CONFIG_XTENSA_BACKTRACE_EXCEPTION_DUMP_HOOK`.
- **Dependencies:** Requires debug-stream-capable platform/windows and Xtensa exception hook support.
- **Integration role:** Establishes an alternate high-bandwidth debug path; coordinates memory-window slot usage with telemetry.
- **Risks:** Slot conflicts with telemetry/mtrace; misconfiguration can lose logs or exceptions.
- **Study notes:** Explicit tuning of `CONFIG_MEMORY_WIN_2_SIZE` and disabling telemetry indicates tight shared-memory budgeting.

### FILE: `sources/multimedia/sof/app/llext_relocatable.conf`
- **Purpose:** Switches loadable extension format to relocatable ELF.
- **Important symbols/config:** `CONFIG_LLEXT_TYPE_ELF_RELOCATABLE=y`.
- **Dependencies:** Requires Zephyr LLEXT support pipeline.
- **Integration role:** A focused overlay for extension/linkage mode selection.
- **Risks:** Relocation handling path differs from other LLEXT types; tooling compatibility matters.
- **Study notes:** Single-purpose config, likely combined with other overlays when testing extension workflows.

### FILE: `sources/multimedia/sof/app/logging_mipisystcat_overlay.conf`
- **Purpose:** Enables MIPI Sys-T Catalog logging and routes ADSP logging backends to Sys-T output.
- **Important symbols/config:** `CONFIG_LOG_MIPI_SYST_ENABLE`, `CONFIG_LOG_MIPI_SYST_USE_CATALOG`, `CONFIG_LOG_BACKEND_ADSP_OUTPUT_SYST`, `CONFIG_LOG_BACKEND_ADSP_MTRACE_OUTPUT_SYST`.
- **Dependencies:** Depends on Zephyr Sys-T logging support and compatible backend transport.
- **Integration role:** Standardizes firmware logs into Sys-T catalog format for host-side tooling.
- **Risks:** Contains duplicate assignment of `CONFIG_LOG_BACKEND_ADSP_OUTPUT_SYST=y` (benign but noisy/maintainability issue).
- **Study notes:** Explicit reference to Zephyr sample doc implies intended interoperability with upstream logging ecosystem.

### FILE: `sources/multimedia/sof/app/os_linux_overlay.conf`
- **Purpose:** Linux-driver compatibility profile for SOF firmware.
- **Important symbols/config:** `CONFIG_SOF_OS_LINUX_COMPAT_PRIORITY=y`, `CONFIG_ADSP_IMR_CONTEXT_SAVE=n`, `CONFIG_SOF_USERSPACE_PROXY=n`, `CONFIG_LOG_RUNTIME_DEFAULT_LEVEL=3`, `CONFIG_VIRTUAL_HEAP_EXTENDED=n`.
- **Dependencies:** Targets environments using Linux SOF kernel driver assumptions.
- **Integration role:** Preserves backwards compatibility and resource allocation priorities for deployed products.
- **Risks:** Compatibility-first constraints may block adoption of newer firmware/driver features.
- **Study notes:** Comments document policy: firmware updates should avoid requiring newer upstream kernel patches.

### FILE: `sources/multimedia/sof/app/perf_overlay.conf`
- **Purpose:** Enables performance instrumentation while reducing nonessential logging overhead.
- **Important symbols/config:** `CONFIG_PERFORMANCE_COUNTERS`, `..._COMPONENT`, `CONFIG_SYS_HEAP_RUNTIME_STATS`, `CONFIG_TIMING_FUNCTIONS`, disables clock gating/dynamic clock control and LL/top-level stats logs.
- **Dependencies:** Requires target support for counters/timing paths.
- **Integration role:** Creates profiling-focused runtime characteristics for benchmarking components.
- **Risks:** Disabling power features (`IDLE_CLOCK_GATING`, dynamic clock) changes real-world behavior/power profile.
- **Study notes:** Vendor-dependent toggle for Intel HD-DMA ISR timing highlights platform-specific measurement sensitivity.

### FILE: `sources/multimedia/sof/app/prj.conf`
- **Purpose:** Main baseline project config for SOF Zephyr firmware build.
- **Important symbols/config:** output controls (`BUILD_OUTPUT_BIN=n`, `..._STRIPPED=y`), libc selection (`MINIMAL_LIBC=y`), logging pipeline (`LOG_MODE_DEFERRED`, buffer/thread stack sizes), optimization (`SPEED_OPTIMIZATIONS=y`, `COMPILER_OPT=-fstrict-overflow`), scheduler and timing (`SCHED_DEADLINE`, `SYS_CLOCK_TICKS_PER_SEC=15000`), core features (`DAI`, heap size).
- **Dependencies:** Depends on Zephyr logging/scheduler subsystems and SOF platform support.
- **Integration role:** Defines default performance/debug/runtime behavior used by other overlays.
- **Risks:** Non-default compiler overflow semantics and high tick rate can affect correctness/timing assumptions.
- **Study notes:** Comments preserve rationale and upstream issue links; this file is the anchor for overlay diffs.

### FILE: `sources/multimedia/sof/app/sample.yaml`
- **Purpose:** Declares Zephyr sample metadata and CI test matrix for SOF.
- **Important symbols/config:** sample name/tags/modules, `build_only: true`, `platform_allow`, `integration_platforms`.
- **Dependencies:** Zephyr test runner infrastructure and `sof` module presence.
- **Integration role:** Controls where the sample builds in CI and which platforms are used for integration coverage.
- **Risks:** Platform list drift can silently reduce coverage or break newly supported boards.
- **Study notes:** Includes both Intel ADSP and NXP i.MX ADSP targets; integration subset is narrower than allowed set.

### FILE: `sources/multimedia/sof/app/shell_overlay.conf`
- **Purpose:** Enables Zephyr shell over ADSP memory-window backend, with logging backend adjustments.
- **Important symbols/config:** `CONFIG_SHELL*`, `CONFIG_SHELL_BACKEND_ADSP_MEMORY_WINDOW=y`, `CONFIG_LOG_BACKEND_ADSP_MTRACE=n`, `CONFIG_LOG_BACKEND_ADSP=y`, `CONFIG_WINSTREAM_CONSOLE=y`, telemetry performance options off.
- **Dependencies:** Requires ADSP shell backend transport and winstream log path.
- **Integration role:** Provides interactive debug/control path while resolving transport conflicts.
- **Risks:** Shared window resource conflicts (mtrace vs shell/log/telemetry) can break observability if toggles mismatch.
- **Study notes:** This overlay is conflict-management heavy; comments document exact slot contention rationale.

### FILE: `sources/multimedia/sof/app/stub_build_all_ipc3.conf`
- **Purpose:** Builds broad component set using stubbed components for IPC3-oriented configurations.
- **Important symbols/config:** `CONFIG_COMP_STUBS=y` plus many component/codec toggles (Google RTC AP, DRC, RTNR, Smart Amp, Cadence, etc.).
- **Dependencies:** Depends on availability of listed component Kconfig symbols and IPC3 build context.
- **Integration role:** Likely used for compile-coverage of optional/vendor components without full runtime implementations.
- **Risks:** Large feature surface may hide runtime incompatibilities despite successful build.
- **Study notes:** Mixed proprietary/vendor codec flags indicate this is primarily a validation breadth profile.

### FILE: `sources/multimedia/sof/app/stub_build_all_ipc4.conf`
- **Purpose:** Stub-coverage profile for IPC4 with selected component set.
- **Important symbols/config:** `CONFIG_COMP_STUBS=y`, `CONFIG_IPC_MAJOR_4=y`, `CONFIG_COMP_ARIA`, `CHAIN_DMA`, `UP_DOWN_MIXER`, plus samples/Cadence.
- **Dependencies:** IPC4-capable build path and component symbol support.
- **Integration role:** IPC4 counterpart to IPC3 stub build, validating compilation across IPC generation differences.
- **Risks:** Reduced component set vs IPC3 may leave uneven coverage across IPC versions.
- **Study notes:** Explicit `IPC_MAJOR_4` makes this overlay a clean switch for generation-specific CI jobs.

### FILE: `sources/multimedia/sof/app/winconsole_overlay.conf`
- **Purpose:** Enables logging over Zephyr winstream backend (typically memory window 3), independent of SOF IPC definitions.
- **Important symbols/config:** `CONFIG_LOG_BACKEND_ADSP=y`, `CONFIG_WINSTREAM_CONSOLE=y`, telemetry performance options disabled.
- **Dependencies:** Requires ADSP winstream support and compatible host client tooling.
- **Integration role:** Alternative console/log transport for debug workflows, especially with Zephyr-side tools.
- **Risks:** Not supported by Linux SOF driver (explicitly noted), so unsuitable for Linux-driver-based validation.
- **Study notes:** Comment references upstream `cavstool.py` client, useful for host-side collection setup.

