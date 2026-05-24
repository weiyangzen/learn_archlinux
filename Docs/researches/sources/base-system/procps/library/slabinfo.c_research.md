# Research: sources/base-system/procps/library/slabinfo.c

Source group: `group-004368-b14c05feef1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/procps/library/signames.c`
- **Purpose:** Converts a hex signal mask string into a comma-separated list of signal abbreviations (`TERM`, `RTMIN+02`, etc.).
- **Important symbols/config:** `procps_sigmask_names`, `sigstat_strsignal_abbrev`, fallback `sigabbrev_np`, `__SIGRTMIN/__SIGRTMAX` compatibility macros, `SIGNAME_MAX`.
- **Dependencies:** libc signal APIs/macros (`NSIG`, `SIGRTMIN`...), `signals.h`, `misc.h`, `procps-private.h`.
- **Integration role:** Formatting layer for procfs-derived signal masks used by higher-level process-display/reporting code.
- **Risks:** Loop starts at `i=0` then computes `1 << (signum-1)` via `mask_sig_val_num(0)` (undefined shift); truncation behavior is coarse (`"+"` marker); logic is Linux/glibc-centric for realtime/libc-reserved signals.
- **Study notes:** Verify expected bit numbering vs kernel mask conventions and check callers’ expectations for truncation/invalid signal rendering.

### `sources/base-system/procps/library/slabinfo.c`
- **Purpose:** Implements libproc2 slab-cache data collection from `/proc/slabinfo` with `get/select/reap/sort` APIs and delta support.
- **Important symbols/config:** `struct slabinfo_info`, `struct slabs_node`, `struct slabs_summ`, `Item_table[]` (enum→setter/sort/type), `SLABINFO_logical_end`, `ENFORCE_LOGICAL`, `ITEMTABLE_DEBUG`.
- **Dependencies:** `/proc/slabinfo`, `mergesort_r` from `sort.c`, `slabinfo.h`, `procps-private.h`.
- **Integration role:** Core backend for slab metrics consumed by tools wanting per-cache rows and global aggregates with stable typed result stacks.
- **Risks:** Parser tightly bound to slabinfo v2 textual format; `cache_size` explicitly approximate under SLUB fallback behavior; pointer-sanity heuristic in `*_items_check_failed` is non-portable style; context object is mutable and not inherently thread-safe for concurrent callers.
- **Study notes:** Track the shared “item-table + extent-backed stack” pattern; it is reused in `stat.c`/`vmstat.c` and is central to extending enum sets safely.

### `sources/base-system/procps/library/sort.c`
- **Purpose:** Provides `mergesort_r`, a stable bottom-up mergesort specialized for arrays of pointers.
- **Important symbols/config:** `mergesort_r(void *base, size_t nmemb, compar, arg)`; single `malloc`; optional single final `memcpy`.
- **Dependencies:** only `stdlib.h`/`string.h`.
- **Integration role:** Shared sorter used by module-specific sort APIs (`procps_stat_sort`, `procps_slabinfo_sort`).
- **Risks:** Assumes `base` is an array of pointers; no `errno` contract on allocation failure; potential size overflow in `nmemb * sizeof(void*)` for extreme inputs.
- **Study notes:** Comparator receives pointer-to-pointer elements (qsort_r-like signature), so callers must cast consistently.

### `sources/base-system/procps/library/stat.c`
- **Purpose:** Collects CPU summary, per-CPU, NUMA-node, and system counters from `/proc/stat` with history/delta semantics.
- **Important symbols/config:** `struct stat_info`, `struct hist_tic`, `struct hist_sys`, `Item_table[]`, `STAT_logical_end`; build flags `PRETEND_E_CORES`, `CPU_IDLE_FORCED`, `ENFORCE_LOGICAL`, `ITEMTABLE_DEBUG`.
- **Dependencies:** `/proc/stat`, `/proc/cpuinfo`, `numa.h` (`numa_init`, `numa_max_node`, `numa_node_of_cpu`), `sort.c`.
- **Integration role:** Main typed API (`procps_stat_new/get/select/reap/sort`) for CPU/NUMA telemetry used by monitoring UIs and collectors.
- **Risks:** Text parsing assumptions can break on format drift; `s_int/sl_int` sort comparators do subtraction (overflow-prone); hotplug races are mitigated but not eliminated; per-context mutable state is not safe for unsynchronized multi-threaded use.
- **Study notes:** `stat_derive_unique` is key for consistent derived totals and rollback handling when counters appear to go backward.

### `sources/base-system/procps/library/sysinfo.c`
- **Purpose:** Lightweight system helpers: kernel tick rate, load average, PID width, online CPU count.
- **Important symbols/config:** `procps_hertz_get`, `procps_loadavg`, `procps_pid_length`, `procps_cpu_count`, `LOADAVG_FILE`, `PROCFS_PID_MAX`.
- **Dependencies:** `/proc/loadavg`, `/proc/sys/kernel/pid_max`, `sysconf`.
- **Integration role:** Utility layer shared by higher-level procps components and formatting paths.
- **Risks:** `procps_pid_length` caches per-thread and won’t reflect runtime `pid_max` changes; `newlocale/uselocale` return values are not fully defended.
- **Study notes:** Locale-forced numeric parsing (`C`) is deliberate to avoid decimal separator issues.

### `sources/base-system/procps/library/uptime.c`
- **Purpose:** Reads uptime/idle time, estimates container uptime, counts users, and formats uptime strings.
- **Important symbols/config:** `procps_uptime`, `procps_container_uptime`, `procps_users`, `procps_uptime_snprint`, thread-local buffers `upbuf/shortbuf`.
- **Dependencies:** `/proc/uptime`, utmp/utmpx, optional systemd/elogind APIs, `pids` API (`procps_pids_new/select`), loadavg helper.
- **Integration role:** Backend for `uptime`-style output and user/session-aware status displays.
- **Risks:** Operator-precedence bug pattern: `rv = (clock_gettime(...) < 0)` and similarly for `procps_pids_new` stores boolean, not actual error code; early returns in container path can leak `pids_info`; formatting truncates by returning `size`.
- **Study notes:** Container uptime is computed as `CLOCK_BOOTTIME - PID1_start_time`, so hidepid and PID1 visibility directly affect reliability.

### `sources/base-system/procps/library/version.c`
- **Purpose:** Parses kernel/procfs version and returns packed `LINUX_VERSION(x,y,z)`.
- **Important symbols/config:** `procps_linux_version`, `PROCFS_OSRELEASE`, `PROCFS_OSPATTERN`; Cygwin/GNU path switches to `/proc/version`.
- **Dependencies:** procfs version files, `misc.h` macro `LINUX_VERSION`.
- **Integration role:** Feature gating or compatibility checks based on running kernel version.
- **Risks:** Strict numeric parsing may fail on unusual release strings; ignores suffix metadata by design.
- **Study notes:** Accepts `x.y` for modern kernels but requires `x.y.z` for old `2.x` style.

### `sources/base-system/procps/library/vmstat.c`
- **Purpose:** Reads `/proc/vmstat`, maps many counters into typed enum-based results, and supports delta fields.
- **Important symbols/config:** massive `struct vmstat_data`, `vmstat_make_hash_failed` (name→field hash), `Item_table[]`, `VMSTAT_logical_end`.
- **Dependencies:** `/proc/vmstat`, glibc `hsearch_r` hash table APIs, `vmstat.h`.
- **Integration role:** VM metrics provider via `procps_vmstat_new/get/select`, consistent with libproc2 typed-stack model.
- **Risks:** Single `read()` into fixed `VMSTAT_BUFF` (8192) can truncate large `/proc/vmstat` outputs and silently miss tail metrics; long manual field/table/hash lists are synchronization-sensitive; same pointer-heuristic validation caveat as other modules.
- **Study notes:** The hash indirection avoids big if/else parsers and makes unknown keys naturally ignorable, but maintenance burden is high.

### `sources/base-system/procps/library/wchan.c`
- **Purpose:** Resolves process wait-channel name from `/proc/<pid>/wchan`.
- **Important symbols/config:** `lookup_wchan(int pid)`, thread-local static buffer, normalization of leading `.` and `_`.
- **Dependencies:** procfs per-pid wchan file, basic file I/O.
- **Integration role:** Supplies symbolic wait-channel strings for process display tools.
- **Risks:** Minimal error signaling (`"?"`/`"-"` string sentinels only); fixed-size buffer and simple parsing; no distinction between permission failure and missing process.
- **Study notes:** Normalization is architecture-motivated (ppc64 leading dot), so output is intentionally “presentation-friendly,” not raw kernel symbol text.

