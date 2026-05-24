# Research: sources/gaming/wine/dlls/kernel32/tests/toolhelp.c

Source group: `group-018958-d5204c3ab366`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/kernel32/tests/thread.c`

- **Purpose**: Large conformance suite for `kernel32`/`ntdll` thread behavior in Wine vs Windows, covering creation, suspension, termination, TLS/FLS, affinity, threadpool, wait callbacks, error mode, actctx inheritance, thread description, FPU control state, and remote-thread APIs.
- **Important symbols/config**
  - `NUM_THREADS`, `THREAD_ALL_ACCESS_NT4`, `USE_EXTENDED_PRIORITIES`, `CHECK_STACK`, `ARCH`.
  - Dynamic imports (`p...`) gate feature-dependent tests (e.g., `pCreateRemoteThreadEx`, `pNtQueryInformationThread`, `pSetThreadDescription`).
  - Synchronization helpers: `start_event`, `stop_event`, `num_synced`, `sync_threads_and_run_one()`.
  - Access-control probe macro: `obey_ar(...)` with `obeying_ars` state for old Windows variance.
- **Dependencies**
  - Win32 threading/sync/time APIs, activation context APIs, threadpool APIs.
  - NTDLL internals (`NtQueryInformationThread`, `NtSetInformationThread`, `RtlGetThreadErrorMode`, vectored exception APIs).
  - Architecture-specific context/selector handling under `__i386__`; floating-point control via CRT and inline asm.
- **Integration role**
  - Acts as a high-surface regression net for Wine’s thread implementation and kernel32↔ntdll boundary behavior.
  - Uses sub-process mode (`argv[2] == "sleep"` etc.) to validate cross-process thread entry-point/address assumptions.
- **Risks / fragility**
  - Timing-sensitive waits (`Sleep`, 1s/5s/10s thresholds), race-prone suspend/resume checks.
  - Highly platform/version dependent (`todo_wine`, `broken(...)`, skipped paths for unavailable APIs).
  - Some tests rely on privileged/unstable operations (remote thread, affinity groups, context ops, invalid-pointer exception behavior).
- **Study notes**
  - Read by thematic clusters: lifecycle, scheduling/priority, affinity, TLS/FLS, wait APIs, metadata (`ThreadNameInformation`), arch-specific context, FPU state.
  - `init_funcs()` is the feature matrix anchor; follow each test’s `if (!pX) win_skip` for OS capability boundaries.

---

### `sources/gaming/wine/dlls/kernel32/tests/time.c`

- **Purpose**: Validates time/date conversions, timezone and DST logic, system time precision, processor/system time accounting, calendar metadata, and tick/interrupt time APIs.
- **Important symbols/config**
  - Epoch/tick constants: `SECS_1601_TO_1970`, `TICKSPERSEC`, `TICKS_1601_TO_1970`.
  - Known reference timestamps (`NEWYEAR_1980_*`, `MAYDAY_2002_*`, `ATIME_*`) for deterministic conversion checks.
  - Helper logic: `system_time_to_minutes()`, `get_tz_bias()`, `day_of_month()`.
  - Dynamic APIs: `pSystemTimeToTzSpecificLocalTime`, `pTzSpecificLocalTimeToSystemTime`, `pGetTimeZoneInformationForYear`, `pNtGetTickCount`.
- **Dependencies**
  - `kernel32` time/calendar APIs and `ntdll` (`NtQuerySystemInformation`, `NtGetTickCount`, `RtlQueryUnbiasedInterruptTime`).
  - Locale/calendar constants (`CAL_*`) and timezone structures (`TIME_ZONE_INFORMATION`, `DYNAMIC_TIME_ZONE_INFORMATION`).
- **Integration role**
  - Core correctness tests for date/time math and timezone transitions, including historical per-year timezone rule lookups.
  - Cross-validates public APIs against lower-level system info (`SystemProcessorPerformanceInformation`).
- **Risks / fragility**
  - Environment sensitivity: local timezone, DST rules, locale/calendar data differences by OS version.
  - Uses `TZ` env var mutation; behavior intentionally checks that Windows APIs largely ignore POSIX-style `TZ`.
  - Version-conditional expectations (`broken(...)`, skip on older OS lacking APIs).
- **Study notes**
  - Distinguish three classes: pure conversion invariants, timezone-transition semantics, and live clock/tick monotonicity.
  - `test_GetTimeZoneInformationForYear()` is historically sensitive and useful for policy-data regression tracking.

---

### `sources/gaming/wine/dlls/kernel32/tests/timer.c`

- **Purpose**: Exercises timeout semantics under system clock adjustments across wait primitives and timer APIs.
- **Important symbols/config**
  - `TICKSPERSEC`; `adjust_system_time()` shifts system time via `SetSystemTime`.
  - Worker threads for: `WaitForSingleObject`, `Sleep`, `SleepEx`, waitable timers (relative/absolute/periodic), `SetTimer`, threadpool timer.
- **Dependencies**
  - Win32 waitable timers, message loop (`GetMessageW`/`WM_TIMER`), threadpool timer APIs, and system-time setters.
- **Integration role**
  - Detects whether relative waits are monotonic-clock based and whether absolute timers react to wall-clock jumps.
  - Compares legacy timers and threadpool timers under the same clock-change experiment.
- **Risks / fragility**
  - Requires privilege to set system time; otherwise test skips.
  - Timing thresholds (`>2000ms`, `<2000ms`) are coarse and can still be noisy on loaded systems.
  - Temporarily mutates global system clock (+10 then -11 sec), potentially disruptive outside isolated test environments.
- **Study notes**
  - The central behavioral distinction is **relative timeout robustness** vs **absolute due-time sensitivity** to wall-clock changes.

---

### `sources/gaming/wine/dlls/kernel32/tests/toolhelp.c`

- **Purpose**: Verifies ToolHelp snapshot enumeration for processes/threads/modules, reset behavior of `*First/*Next`, module list composition, and WOW64-specific module visibility.
- **Important symbols/config**
  - Dynamic imports: `CreateToolhelp32Snapshot`, `Process32*`, `Thread32*`, `Module32*`, plus `NtQuerySystemInformation`.
  - Multi-process harness via `init()`: parent spawns child with inherited event handles; child creates extra thread and loads `shell32.dll`.
  - Expected-module tables (`curr_expected_modules`, `sub_expected_modules`, `msinfo32_*_expected_modules`) + path-prefix matcher for `system32`/`syswow64`.
- **Dependencies**
  - ToolHelp API, process creation/synchronization, WOW64 detection (`IsWow64Process`), PEB/LDR probing (`NtQueryInformationProcess` + `ReadProcessMemory`).
  - GUI readiness for `msinfo32.exe` branch (`WaitForInputIdle`, `EnumWindows`).
- **Integration role**
  - Validates snapshot fidelity and ordering assumptions; cross-checks thread ordering with `SystemProcessInformation`.
  - Covers both same-bitness and mixed-bitness (64-bit host + 32-bit target) module enumeration semantics.
- **Risks / fragility**
  - Race/retry handling around `ERROR_BAD_LENGTH` snapshots and process startup timing.
  - Depends on presence/launchability of `%SystemRoot%\SysWOW64\msinfo32.exe` for WOW64 branch.
  - Uses undocumented/low-level assumptions (old WOW PEB loader state).
- **Study notes**
  - Key nuance: `TH32CS_SNAPMODULE32` behavior differs when combined vs standalone; explicit `test_module32_only()` captures this.
  - Module-path matching is case-insensitive prefix-based, not full-path exact.

---

### `sources/gaming/wine/dlls/kernel32/tests/version.c`

- **Purpose**: Tests OS/product version reporting and compatibility behavior, firmware table APIs, and package full-name parsing.
- **Important symbols/config**
  - Dynamic imports: `GetProductInfo`, firmware table APIs, `PackageIdFromFullName`, `NtQuerySystemInformation`, `RtlGetVersion`.
  - Extensive `VerifyVersionInfo` matrix (`verify_version_tests[]`) with expected success/error outcomes.
  - PE/manifest compatibility test harness (`test_pe_os_version`) that patches temporary executable OS version fields and writes supported-OS GUID manifests.
- **Dependencies**
  - Kernel32 + ntdll version/system info APIs, app model (`PACKAGE_ID`), PE header layout (`IMAGE_NT_HEADERS` offsets), process spawning.
- **Integration role**
  - Ensures Wine reproduces Windows version-lie/compat logic interplay between PE declared OS version, manifest support GUIDs, and API-visible version.
  - Validates SMBIOS firmware table plumbing against `SystemFirmwareTableInformation`.
  - Verifies AppX package fullname parser behavior and buffer contract details.
- **Risks / fragility**
  - Highly OS-version dependent; includes skips/broken expectations for old/new Windows differences.
  - File-mutation harness writes temp executables/manifests and launches child processes; sensitive to filesystem/AV/policy constraints.
  - Firmware table tests depend on platform firmware support availability.
- **Study notes**
  - Separate “reported version” paths: `GetVersionEx`/`VerifyVersionInfo` vs `RtlGetVersion` ground truth.
  - `test_pe_os_version` is the most integration-heavy part and good for understanding Windows compatibility shims behavior.

