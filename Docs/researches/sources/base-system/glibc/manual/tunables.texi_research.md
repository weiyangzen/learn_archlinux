# Research: sources/base-system/glibc/manual/tunables.texi

Source group: `group-002427-36e8f64b8ce6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/manual/time.texi`

- **Purpose:** Canonical glibc manual chapter for time APIs: terminology, data models, wall-clock/CPU time retrieval, conversion/formatting/parsing, timezone control, alarms, and sleeping.
- **Important symbols/configuration:**  
  `time_t`, `clock_t`, `struct timespec`, `struct timeval`, `struct tm`, `struct tms`; `difftime`; `clock`, `times`; `time`, `clock_gettime`, `clock_getres`, `timespec_get`, `gettimeofday`; `clock_settime`, `ntp_adjtime`, `adjtime`; `localtime(_r)`, `gmtime(_r)`, `mktime`, `timegm`; `strftime(_l)`, `wcsftime`, `strptime`, `getdate(_r)`; `setitimer/getitimer`, `alarm`, `sleep`, `nanosleep`, `clock_nanosleep`; clocks like `CLOCK_REALTIME`, `CLOCK_MONOTONIC`, CPU clocks; env/state `TZ`, `DATEMSK`, `tzset`, `tzname`, `timezone`, `daylight`.
- **Dependencies:** Primarily headers `time.h`, `sys/time.h`, `sys/times.h`, `sys/timex.h`, `unistd.h`; POSIX/ISO C/GNU feature sets; kernel clock/timer support; timezone database files (`/usr/share/zoneinfo`, `/etc/localtime`).
- **Integration role:** Serves as the contract layer between libc implementation and application behavior, including portability boundaries, thread-safety annotations, deprecation guidance, and cross-links to process/signal/resource/timezone subsystems.
- **Risks/caveats called out in doc:**  
  Static-buffer APIs (`localtime`, `gmtime`, `asctime`, `ctime`, `getdate`) are MT-unsafe; deprecated/removed interfaces in newer standards (`gettimeofday`, `asctime_r`, `ctime_r` etc.) reduce portability; timezone globals are obsolescent and non-thread-safe; leap-second and pre-epoch behavior varies by platform/config; privileged clock-setting APIs can fail with `EPERM`; `getdate` is unsafe for SUID due to `DATEMSK`; `sleep` + signals can cause timing surprises.
- **Study notes:** Prefer `clock_gettime` + `CLOCK_MONOTONIC` for elapsed timing; prefer `_r`/explicit-buffer APIs; use `strftime`/`strptime` carefully with locale and ambiguity; treat `TZ` proleptic format sign convention as counterintuitive (west-positive); watch POSIX.1-2024 changes and C23 additions (`timegm` standardization).

## `sources/base-system/glibc/manual/tsort.awk`

- **Purpose:** AWK helper to generate a topologically sorted chapter list for manual build ordering.
- **Important symbols/configuration:** Arrays `to[]`, `from[]`, `all[]`; counters `dnt` (dependency count) and `cnt` (node list size); iterative “move-before” loop controlled by `moved`.
- **Dependencies:** Requires awk runtime and edge-pair input format (`$1 $2` per line). No external libraries.
- **Integration role:** Build-time utility in documentation pipeline; resolves chapter ordering constraints so generated manuals appear in dependency-respecting sequence.
- **Risks/caveats:** No explicit cycle detection/reporting; algorithm stops when no move occurs, so cyclic constraints may silently yield partial ordering. Runtime is quadratic/cubic-ish for large inputs. Assumes needed nodes are present in first column entries.
- **Study notes:** Behavior resembles a manual stable reordering pass rather than formal graph library topological sort; useful to compare against `tsort(1)` for correctness/performance in larger dependency sets.

## `sources/base-system/glibc/manual/tunables.texi`

- **Purpose:** User/developer documentation for glibc runtime tunables and their operational/safety semantics.
- **Important symbols/configuration:** `GLIBC_TUNABLES` syntax (`name=value` pairs, colon-separated); loader option `--list-tunables`; namespace model (`glibc.<subsystem>.<name>`). Covered namespaces include `glibc.malloc`, `glibc.rtld`, `glibc.pthread`, `glibc.cpu`, `glibc.mem`, `glibc.gmon`, `glibc.elf`.
- **Dependencies:** Dynamic loader behavior, environment-variable ingestion, architecture-specific backends (x86, AArch64, s390x, powerpc, loongarch), kernel capabilities (THP, MTE/tagging, BTI/GCS, huge pages), and occasionally preload/debug components (`libc_malloc_debug`, `LD_PRELOAD`).
- **Integration role:** Policy/control surface for distro maintainers and performance/security tuning at runtime, without rebuilding glibc; bridges allocator, loader, threading, CPU dispatch, memory policy, and profiling behavior.
- **Risks/caveats emphasized:** Tunables are **not stable ABI** and may change/remove across releases or distro builds; feature availability varies by arch/kernel; some knobs are security-sensitive (`enable_secure`, executable stack behavior, CET/BTI/GCS modes); bad values can hurt performance/memory or disable behavior; some compatibility aliases exist and can mask configuration drift.
- **Study notes:** Prioritize namespace-by-namespace mapping when auditing runtime behavior. Validate active values with loader listing, and treat defaults as version/distribution dependent. For production hardening, pay special attention to `rtld` and control-flow protection tunables; for performance tuning, focus on `malloc`, `pthread`, `cpu`, and `elf.thp` with workload-specific benchmarking.

