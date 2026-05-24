# Research: sources/base-system/procps/library/include/xtra-procps-debug.h

Source group: `group-004369-2a296eb4adc4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/procps/library/include/devname.h`
- **Purpose:** Declares device-number to TTY-name conversion helper for procps consumers.
- **Important symbols/config:** `ABBREV_DEV`, `ABBREV_TTY`, `ABBREV_PTS` control output shortening; `dev_to_tty(...)` takes output buffer, truncation (`chop`), device id, pid, flags.
- **Dependencies:** Uses `dev_t` (requires system type definitions from includer context).
- **Integration role:** Shared utility for rendering human-readable controlling terminal names (likely backing `TTY_NAME`-style fields/UI).
- **Risks:** Caller-managed buffer size and truncation semantics are easy to misuse; flag combinations can produce ambiguous display output.
- **Study notes:** Trace `dev_to_tty` implementation to confirm return value contract (`unsigned`) and precedence between `chop` and abbreviation flags.

## `sources/base-system/procps/library/include/diskstats.h`
- **Purpose:** Public libproc2 interface for `/proc/diskstats` snapshots, per-device selection, reaping, and sorting.
- **Important symbols/config:** `enum diskstats_item` mixes raw fields and derived deltas; sentinel types `DISKSTATS_TYPE_DISK` / `DISKSTATS_TYPE_PARTITION`; access macros `DISKSTATS_GET` and `DISKSTATS_VAL`; lifecycle APIs `new/ref/unref`.
- **Dependencies:** `/proc/diskstats`, `proc(5)` field mapping; optional debug override via `XTRA_PROCPS_DEBUG`.
- **Integration role:** Feeds storage telemetry views (rates from delta fields, inventory from reap/select, custom ordering from sort).
- **Risks:** `signed int` deltas can overflow/wrap on long intervals or counter resets; macro-based typed access has no compile-time enum/type pairing checks.
- **Study notes:** Verify how `DISKSTATS_extra` is populated/reset and whether deltas are interval-based or “since previous call per `info` object”.

## `sources/base-system/procps/library/include/escape.h`
- **Purpose:** String/command escaping and formatting helpers for process display.
- **Important symbols/config:** `ESC_BRACKETS` and `ESC_DEFUNCT`; `escape_command(...)` formats from `proc_t`; `escape_str(...)` sanitizes arbitrary strings.
- **Dependencies:** `readproc.h` (`proc_t`).
- **Integration role:** Presentation layer utility for `ps`/`top` style safe output.
- **Risks:** Output truncation based on `bytes`/`bufsize`; behavior around non-printable and multibyte input must be validated.
- **Study notes:** Check exact escaping policy and zombie tagging precedence when both command line and `comm` are available.

## `sources/base-system/procps/library/include/meminfo.h`
- **Purpose:** libproc2 API for `/proc/meminfo` metrics, derived values, and deltas.
- **Important symbols/config:** Large `enum meminfo_item` with memory/swap raw fields, derived totals (`*_USED`, `*_CACHED_ALL`) and `DELTA_*`; `MEMINFO_GET`/`MEMINFO_VAL`; `new/ref/unref/get/select`.
- **Dependencies:** `/proc/meminfo`; optional debug macro rewrites via `xtra-procps-debug.h`.
- **Integration role:** Core memory telemetry source for snapshots and interval change analysis.
- **Risks:** Kernel-version-dependent keys may be absent; all values documented as KiB but consumers may accidentally mix page or byte units; signed delta width may be limiting.
- **Study notes:** Identify missing-field handling policy (zero vs unavailable) and how derived fields behave when source keys are absent.

## `sources/base-system/procps/library/include/misc.h`
- **Purpose:** Cross-cutting utility API: platform/runtime facts, namespace helpers, mask-name decoding.
- **Important symbols/config:** CPU count/hertz/pid-length/version helpers; uptime/load/users; namespace enum + `procps_ns`; `procps_sigmask_names` and `procps_capmask_names`; `LINUX_VERSION*` macros.
- **Dependencies:** `<sys/types.h>`, `<dirent.h>`, procfs/namespace files.
- **Integration role:** Shared foundation used by higher-level process/stat modules for timing, namespace IDs, and human-readable masks.
- **Risks:** Version-code macros mask major to 8 bits while builder accepts larger values; namespace availability varies by kernel.
- **Study notes:** Confirm ownership/lifetime of `procps_uptime_sprint*` returned strings and thread-safety of these convenience formatters.

## `sources/base-system/procps/library/include/numa.h`
- **Purpose:** NUMA abstraction hooks used by PIDS/STAT interfaces.
- **Important symbols/config:** `numa_init()`, `numa_uninit()`, function pointers `numa_max_node`, `numa_node_of_cpu`.
- **Dependencies:** Runtime binding to NUMA capability/provider.
- **Integration role:** Optional indirection layer so core library can expose NUMA-derived fields without hard link-time dependency assumptions.
- **Risks:** Global function pointers imply init-order and concurrency hazards if accessed before init/uninit or during teardown.
- **Study notes:** Inspect initialization fallback behavior when NUMA library/support is absent.

## `sources/base-system/procps/library/include/pids.h`
- **Purpose:** Main libproc2 process/task data interface with selectable fields, fetch/reap/select/sort operations.
- **Important symbols/config:** Extensive `enum pids_item` spanning identity, CPU, memory, cgroup, namespace, smaps, systemd, container, IO, deltas/utilization; fetch/select/sort enums; `struct pids_fetch` + state counts; `PIDS_VAL` accessor; lifecycle and reset APIs.
- **Dependencies:** Multiple procfs files (`stat`, `status`, `io`, `smaps_rollup`, `cgroup`, `ns`, etc.), NSS lookups (`getpwuid/getgrgid`), NUMA/systemd/container helpers.
- **Integration role:** Modern structured replacement/companion to legacy `readproc` for process analytics and display pipelines.
- **Risks:** Very heterogeneous field types increase misuse risk; derived percentages/times depend on hertz and sampling interval; thread-inclusive modes can inflate totals if misunderstood.
- **Study notes:** Map `PIDS_SELECT_*` numeric values against `readproc.h` `PROC_PID/PROC_UID` constants (comments indicate coupling).

## `sources/base-system/procps/library/include/procps-private.h`
- **Purpose:** Internal/shared low-level macros for libprocps build and utility.
- **Important symbols/config:** `PROCPS_EXPORT` visibility attribute; `STRINGIFY*`; `MAXTABLE`.
- **Dependencies:** Compiler support for GCC-style visibility attribute.
- **Integration role:** Internal ABI/export control and common macro helpers reused across modules.
- **Risks:** Attribute portability on non-GCC/Clang toolchains; macro name collisions if included broadly.
- **Study notes:** Check where this private header leaks into public compile units and whether portability guards exist elsewhere.

## `sources/base-system/procps/library/include/pwcache.h`
- **Purpose:** UID/GID to name lookup cache interface.
- **Important symbols/config:** `P_G_SZ` fixed username/groupname size; `pwcache_get_user`, `pwcache_get_group`.
- **Dependencies:** passwd/group resolution backend and `<sys/types.h>`.
- **Integration role:** Performance layer for repeated identity-name resolution in process scans.
- **Risks:** Fixed `P_G_SZ` can truncate long names; returned pointer ownership/lifetime likely internal/static.
- **Study notes:** Validate thread-safety and cache invalidation policy for changing NSS databases.

## `sources/base-system/procps/library/include/readproc.h`
- **Purpose:** Legacy/full-feature process table API (`openproc/readproc`) and core `proc_t` schema.
- **Important symbols/config:** Massive `proc_t` struct (stat/status/statm/io/smaps/systemd/container fields); `PROCTAB` iterator state; many `PROC_FILL*`/filter/edit flags; APIs `openproc`, `readproc`, `readeither`, `closeproc`, helpers.
- **Dependencies:** procfs hierarchy, `misc.h` (`procps_ns`), uid/gid/name resolution, optional systemd/container logic.
- **Integration role:** Foundational compatibility interface used by traditional tools and helpers (including `escape.h`).
- **Risks:** Struct is large and mixed ownership (many dynamic strings/vectors); caller must honor zero-init and lifecycle contract; flag combinations affect performance and field validity.
- **Study notes:** Critical to document per-flag population guarantees and memory ownership rules for reused caller buffers.

## `sources/base-system/procps/library/include/slabinfo.h`
- **Purpose:** libproc2 slab allocator telemetry API from `/proc/slabinfo`.
- **Important symbols/config:** `enum slabinfo_item` includes per-cache raw metrics, aggregate totals, and aggregate deltas; `SLABINFO_GET/VAL`; `new/ref/unref/get/reap/select/sort`.
- **Dependencies:** `/proc/slabinfo`, page size for derived byte totals.
- **Integration role:** Kernel memory allocator observability for monitoring/diagnostics.
- **Risks:** Derived percentages and totals rely on integer arithmetic; kernel slabinfo format differences can affect parser coverage.
- **Study notes:** Confirm whether per-cache deltas exist (enum suggests aggregate deltas only) and how “active” is defined across slab allocator variants.

## `sources/base-system/procps/library/include/sort.h`
- **Purpose:** Stable mergesort utility for pointer arrays with user context callback.
- **Important symbols/config:** `mergesort_r(base, nmemb, compar, arg)`; returns `1` success, `0` malloc failure; intentionally pointer-only (no element-size arg).
- **Dependencies:** `<stddef.h>` types (`size_t`) expected via includer context.
- **Integration role:** Common sorter backend likely used by `*_sort` APIs across modules.
- **Risks:** Nonstandard return convention vs `qsort`; comparator receives pointer elements, so callsites must match expected indirection.
- **Study notes:** Inspect implementation for temporary allocation strategy and stability guarantees under equal keys.

## `sources/base-system/procps/library/include/stat.h`
- **Purpose:** libproc2 CPU/system/NUMA statistics interface over `/proc/stat` plus derived/delta metrics.
- **Important symbols/config:** `enum stat_item` includes tick counters, grouped sums, deltas, system counters, core/NUMA metadata; `stat_reaped` splits summary/cpu/numa; sentinels `STAT_SUMMARY_ID`, `STAT_NODE_INVALID`; `STAT_GET/VAL`; reap/select/sort APIs.
- **Dependencies:** `/proc/stat`, `/proc/cpuinfo`, NUMA mapping helper.
- **Integration role:** Central CPU utilization and system activity source with optional NUMA-node aggregation.
- **Risks:** Tick math sensitive to wrap/reset/hotplug; delta signed types can go negative on counter anomalies.
- **Study notes:** Verify behavior of `STAT_REAP_NUMA_NODES_TOO` when nodes are offline and contributor count semantics (`STAT_TIC_NUM_CONTRIBUTORS`).

## `sources/base-system/procps/library/include/vmstat.h`
- **Purpose:** libproc2 interface for extensive `/proc/vmstat` counters and derived deltas.
- **Important symbols/config:** Very large `enum vmstat_item` for raw VM counters + `VMSTAT_DELTA_*`; result union (`ul_int`/`sl_int`); `VMSTAT_GET/VAL`; lifecycle and `get/select`.
- **Dependencies:** `/proc/vmstat`; optional debug macro substitution.
- **Integration role:** Fine-grained kernel VM behavior telemetry (reclaim, THP, NUMA faults, swap, writeback).
- **Risks:** Kernel-dependent key presence and evolving metric set; large enum increases mismatch risk between requested field and expected type/sign.
- **Study notes:** Confirm unknown-key handling and whether select/get incurs full parse each call or cached snapshot semantics per `vmstat_info`.

## `sources/base-system/procps/library/include/wchan.h`
- **Purpose:** Wait-channel symbol lookup API.
- **Important symbols/config:** `lookup_wchan(int pid)` returns symbolic kernel wait channel string.
- **Dependencies:** Kernel symbol resolution sources (e.g., `/proc/<pid>/wchan`, kallsyms-like data).
- **Integration role:** Human-readable blocking-point diagnostics for process tools.
- **Risks:** Symbol visibility may be restricted by kernel config/permissions; returned pointer ownership unspecified.
- **Study notes:** Check fallback behavior when symbol lookup is unavailable (numeric/address/placeholder).

## `sources/base-system/procps/library/include/xtra-procps-debug.h`
- **Purpose:** Debug instrumentation layer that wraps typed access macros to validate calls with file/line/type-string context.
- **Important symbols/config:** Conditional blocks per module (`PROCPS_*_H`); redefines `*_GET` and `*_VAL` to call `xtra_*` validators; uses `STRINGIFY`.
- **Dependencies:** Requires `XTRA_PROCPS_DEBUG` in module headers and corresponding `xtra_*` implementations.
- **Integration role:** Development-time guardrail for enum/type/index misuse in macro-based access patterns.
- **Risks:** Macro redefinition side effects and potential overhead in debug builds; partial coverage (not every module gets both get/val wrappers).
- **Study notes:** Useful for auditing typed-access correctness; compare wrapper coverage against all public macros to find uninstrumented paths.

