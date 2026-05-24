# Research: sources/gaming/gamemode/common/common-governors.c

Source group: `group-017839-c284bfba6015`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/gamemode/common/common-cpu.c`
- **Purpose:** Parses CPU list expressions like `a,b-c,d` into numeric ranges.
- **Important symbols/config:** `parse_cpulist(char *cpulist, long *from, long *to)` returns pointer to next parse position (or `NULL` on error); single values become `from==to`.
- **Dependencies:** `strtol`; logging header included but not used here.
- **Integration role:** Utility parser likely used by CPU pin/park policy code to consume config strings incrementally.
- **Risks:** No whitespace handling; accepts trailing garbage after range by returning `endp + 1`; relies on caller loop correctness.
- **Study notes:** Return-pointer protocol is central: caller should iterate until returned pointer is at `'\0'`.

## FILE: `sources/gaming/gamemode/common/common-cpu.h`
- **Purpose:** Declares CPU parsing API and shared CPU-state structure.
- **Important symbols/config:** `GameModeCPUInfo` (`num_cpu`, `park_or_pin`, `online`, `to_keep`), `IS_CPU_PARK`, `IS_CPU_PIN`, `parse_cpulist(...)`.
- **Dependencies:** GNU sched CPU sets (`cpu_set_t`), `<sched.h>`, `<stdlib.h>`.
- **Integration role:** Common contract between daemon/runtime CPU-management components.
- **Risks:** `park_or_pin` is int flags (not enum), so invalid values are possible.
- **Study notes:** `_GNU_SOURCE` is enabled in header, affecting downstream compilation feature set.

## FILE: `sources/gaming/gamemode/common/common-external.c`
- **Purpose:** Runs external commands with stdout capture and timeout handling.
- **Important symbols/config:** `DEFAULT_TIMEOUT=5`; `read_child_stdout(...)`; `run_external_process(...)`; `EXTERNAL_BUFFER_MAX` bounded capture.
- **Dependencies:** `fork/execvp/pipe/select/read/kill/waitpid`, `errno`, logging macros.
- **Integration role:** Abstraction for invoking helper binaries/scripts and collecting their textual output safely.
- **Risks:** Fork-failure path returns `false` (0) instead of error `-1`; only stdout captured (stderr not captured); timeout path SIGKILLs child and continues to `waitpid`.
- **Study notes:** Output is fully drained (or discarded once full) to avoid pipe blocking; timeout uses `select` with mutable `timeval`.

## FILE: `sources/gaming/gamemode/common/common-external.h`
- **Purpose:** Public interface for external process execution helper.
- **Important symbols/config:** `EXTERNAL_BUFFER_MAX 1024`; `run_external_process(...)`.
- **Dependencies:** None beyond C types.
- **Integration role:** Shared include for modules that need command execution.
- **Risks:** Fixed buffer size may truncate useful diagnostics.
- **Study notes:** API returns status separately from captured output content.

## FILE: `sources/gaming/gamemode/common/common-governors.c`
- **Purpose:** Discovers CPU governor sysfs files and reads current governor state.
- **Important symbols/config:** `fetch_governors(...)` scans `/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor`; `get_gov_state()` enforces single consistent governor value across entries.
- **Dependencies:** `glob`, `realpath`, stdio file I/O, logging.
- **Integration role:** Provides governor introspection used before/after GameMode tuning.
- **Risks:** Duplicate-filter logic appears broken (`governors[i]` vs `governors[j]`, and `continue` only inner-loop); `char contents[length];` lacks explicit NUL space before `strtok`; VLA from `ftell` can be fragile.
- **Study notes:** Returns `"malformed"` when mixed governors detected, which is a deliberate guardrail behavior.

## FILE: `sources/gaming/gamemode/common/common-governors.h`
- **Purpose:** Declares governor discovery/state APIs and limits.
- **Important symbols/config:** `MAX_GOVERNORS 128`, `MAX_GOVERNOR_LENGTH PATH_MAX+1`, `fetch_governors`, `get_gov_state`.
- **Dependencies:** `<linux/limits.h>` for `PATH_MAX`.
- **Integration role:** Shared boundary for all governor-related code.
- **Risks:** Hard caps could silently omit governors above limit.
- **Study notes:** Interface assumes path-based governor identity, not CPU index identity.

## FILE: `sources/gaming/gamemode/common/common-gpu.c`
- **Purpose:** Detects GPU vendor ID for DRM card device index.
- **Important symbols/config:** `gamemode_get_gpu_vendor(long device)` reads `/sys/class/drm/card%ld/device/vendor`; validates with `GPUVendorValid`.
- **Dependencies:** sysfs file I/O, `snprintf`, `fgets`, `strtol`, logging.
- **Integration role:** Front-door detection for vendor-specific GPU optimizations.
- **Risks:** Fails closed to `Vendor_Invalid` on any read/parse issue; assumes sysfs path naming (`cardN`) availability.
- **Study notes:** Parsing uses base `0`, so `0x10de`-style values parse correctly.

## FILE: `sources/gaming/gamemode/common/common-gpu.h`
- **Purpose:** Defines GPU vendor enum, validation macro, and GPU state struct.
- **Important symbols/config:** `enum GPUVendor` (`NVIDIA`, `AMD`, `Intel`); `GPUVendorValid`; `GameModeGPUInfo` fields for NVIDIA and AMD tuning values.
- **Dependencies:** None special.
- **Integration role:** Shared data model for GPU optimization state persistence.
- **Risks:** Struct mixes vendor-agnostic and vendor-specific fields in one container; callers must gate by vendor.
- **Study notes:** `device` comment indicates sysfs path mapping via `card#`.

## FILE: `sources/gaming/gamemode/common/common-helpers.c`
- **Purpose:** Provides external definitions for inline cleanup helpers declared in header.
- **Important symbols/config:** `extern inline void cleanup_close(int *fd);`, `extern inline void cleanup_free(void *ptr);`.
- **Dependencies:** `common-helpers.h`.
- **Integration role:** Prevents missing-symbol linker issues when compiler does not inline header functions.
- **Risks:** Relies on C99 inline semantics; toolchain differences can be subtle.
- **Study notes:** This file exists mainly for linkage correctness, not runtime logic.

## FILE: `sources/gaming/gamemode/common/common-helpers.h`
- **Purpose:** Utility macros/functions for clamping, safe formatting, suffix checks, and GCC cleanup attributes.
- **Important symbols/config:** `CLAMP`, `buffered_snprintf`, `safe_snprintf`, `strtail`, `cleanup_close/free`, `autoclose_fd`, `autofree`.
- **Dependencies:** libc, GCC/Clang `__attribute__((cleanup(...)))`.
- **Integration role:** Cross-cutting ergonomics and RAII-like cleanup patterns used by common code.
- **Risks:** Macros may evaluate arguments multiple times (`CLAMP`); `buffered_snprintf`/`safe_snprintf` expect array-like `b` for `sizeof(b)`.
- **Study notes:** `cleanup_free` accepts `void *` but expects pointer-to-pointer payload.

## FILE: `sources/gaming/gamemode/common/common-logging.c`
- **Purpose:** Runtime switch between stdout/stderr logging and syslog logging.
- **Important symbols/config:** static `use_syslog`; `set_use_syslog(name)` calls `openlog`; `get_use_syslog()`.
- **Dependencies:** syslog API.
- **Integration role:** Backend state for logging macros in `common-logging.h`.
- **Risks:** Global mutable state is process-wide and not synchronized.
- **Study notes:** Once enabled, macros route all future logs through syslog path.

## FILE: `sources/gaming/gamemode/common/common-logging.h`
- **Purpose:** Logging/fatal/hint macro layer used across common modules.
- **Important symbols/config:** `LOG_MSG`, `LOG_ERROR`, `LOG_ONCE`, `FATAL_ERRORNO`, `FATAL_ERROR`, `LOG_HINTED`, plus syslog/plain variants.
- **Dependencies:** stdio, syslog, errno/string handling, `get_use_syslog()`.
- **Integration role:** Centralizes diagnostic behavior and one-shot hinting.
- **Risks:** Macro side effects/format-string discipline required; static counters in macros are not thread-safe.
- **Study notes:** `LOG_HINTED` appends one-time hint strings without changing main message call sites.

## FILE: `sources/gaming/gamemode/common/common-pidfds.c`
- **Purpose:** Opens pidfds and maps pidfds back to PIDs via `/proc/self/fdinfo`.
- **Important symbols/config:** Compatibility `pidfd_open` syscall shim (`__NR_pidfd_open 434`) when libc lacks wrapper; `open_pidfds`, `pidfds_to_pids`, `open_fdinfo_dir`.
- **Dependencies:** `build-config.h` (`HAVE_FN_PIDFD_OPEN`), Linux procfs format, cleanup helpers (`autofree`), `openat/getdelim/fdopen`.
- **Integration role:** Robust process-tracking primitive for daemon logic that avoids PID-reuse races.
- **Risks:** Return-count semantics in `pidfds_to_pids` may be off when a failure occurs mid-loop; parser assumes fdinfo `Pid:\tN` field format.
- **Study notes:** Internal errors are propagated as negative errno-like values, then translated back to `errno` in public path.

## FILE: `sources/gaming/gamemode/common/common-pidfds.h`
- **Purpose:** Declares pidfd utility API.
- **Important symbols/config:** `open_pidfds`, `pidfds_to_pids`, `open_fdinfo_dir` contracts and count-based behavior.
- **Dependencies:** `<sys/types.h>`.
- **Integration role:** Shared header for daemon/client process bookkeeping.
- **Risks:** No include guard/`#pragma once` visible, so multiple-include behavior depends on include graph discipline.
- **Study notes:** API intentionally returns partial-success counts.

## FILE: `sources/gaming/gamemode/common/common-power.c`
- **Purpose:** Reads Intel RAPL energy counters for CPU core and iGPU (`uncore`).
- **Important symbols/config:** `get_cpu_energy_uj`, `get_igpu_energy_uj`, internal `get_energy_uj(rapl_name, ...)`, `read_file_in_dir`.
- **Dependencies:** sysfs powercap tree, `glob`, file I/O, `strtoll`, logging.
- **Integration role:** Telemetry foundation for power-threshold or energy-aware optimization decisions.
- **Risks:** Several early-return branches in `get_energy_uj` skip `globfree(&glo)` (resource leak); assumes Intel RAPL sysfs layout.
- **Study notes:** Casts to `uint32_t` intentionally to mirror wraparound behavior used by kernel tooling (delta arithmetic).

## FILE: `sources/gaming/gamemode/common/common-power.h`
- **Purpose:** Declares energy counter read APIs.
- **Important symbols/config:** `bool get_cpu_energy_uj(uint32_t*)`, `bool get_igpu_energy_uj(uint32_t*)`.
- **Dependencies:** `<stdbool.h>`, `<stdint.h>`.
- **Integration role:** Stable interface for modules consuming energy telemetry.
- **Risks:** 32-bit value may wrap quickly on high-load systems if caller does not handle deltas.
- **Study notes:** API semantics are “energy-to-date”, not instantaneous power.

## FILE: `sources/gaming/gamemode/common/common-profile.c`
- **Purpose:** Reads ACPI platform profile state and checks feature presence.
- **Important symbols/config:** global `profile_path="/sys/firmware/acpi/platform_profile"`; `profile_exists`; `get_profile_state`.
- **Dependencies:** `access`, stdio file I/O, logging.
- **Integration role:** Enables profile-aware policy logic (e.g., performance/balanced profile coordination).
- **Risks:** Uses VLA sized by `ftell`; on read/seek failure may return empty cached buffer rather than explicit error token (except open failure returns `"none"`).
- **Study notes:** Returned profile buffer is static and overwritten per call.

## FILE: `sources/gaming/gamemode/common/common-profile.h`
- **Purpose:** Exposes platform-profile path and read/check APIs.
- **Important symbols/config:** `extern const char *profile_path`, `profile_exists`, `get_profile_state`.
- **Dependencies:** `<unistd.h>`, `<linux/limits.h>` (not directly used in declarations).
- **Integration role:** Allows testability/override of path symbol and shared access to profile feature.
- **Risks:** Mutable global path pointer can be changed externally.
- **Study notes:** `profile_exists()` returns `1/0` via `!access(...)` pattern.

## FILE: `sources/gaming/gamemode/common/common-splitlock.c`
- **Purpose:** Reads kernel split-lock mitigation state.
- **Important symbols/config:** global `splitlock_path="/proc/sys/kernel/split_lock_mitigate"`; `get_splitlock_state()` parses long.
- **Dependencies:** procfs sysctl file read, `strtol`, logging.
- **Integration role:** Hardware/mitigation-state probe for performance policy decisions on supported kernels/CPUs.
- **Risks:** Minimal parse validation (`strtol` end pointer ignored); non-numeric content would silently map to `0`.
- **Study notes:** `-1` is used as generic error sentinel when open/read fails.

## FILE: `sources/gaming/gamemode/common/common-splitlock.h`
- **Purpose:** Declares split-lock state API and exported sysctl path symbol.
- **Important symbols/config:** `extern const char *splitlock_path`, `long get_splitlock_state(void)`.
- **Dependencies:** `<linux/limits.h>` included but not required for declarations.
- **Integration role:** Shared contract for modules needing split-lock inspection.
- **Risks:** Comment typo (“mitagation”) only, no functional impact.
- **Study notes:** Path export allows tests or alternate-runtime overrides.

## FILE: `sources/gaming/gamemode/common/meson.build`
- **Purpose:** Builds common code into static libraries and exports Meson dependencies.
- **Important symbols/config:** `common_sources`; `daemon_common` static lib; `link_daemon_common`; separate `lib_common` (helpers + pidfds) and `link_lib_common`.
- **Dependencies:** `config_h_dir` include dir, Meson `static_library`/`declare_dependency`.
- **Integration role:** Splits broader daemon-common utilities from a smaller reusable common subset.
- **Risks:** Duplicate compilation of `common-helpers.c` and `common-pidfds.c` into two static libs (intentional, but can increase build size and drift risk if link usage is inconsistent).
- **Study notes:** No install targets; these are internal linkage artifacts for project components.

