# Research: sources/base-system/procps/library/libproc2.pc.in

Source group: `group-004367-6d2e365a56da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/procps/library/.gitignore`
- **Purpose:** Excludes unit-test binaries (`test_*`) from VCS in the `library` subtree.
- **Important symbols/config:** Explicit test executable names (`test_Itemtables`, `test_escape`, `test_namespace`, etc.), no globbing.
- **Dependencies:** Assumes local build/test tooling emits these exact filenames.
- **Integration role:** Keeps repository clean during local CI/dev runs.
- **Risks:** New test binaries not listed here may be accidentally committed.
- **Study notes:** Compare with actual test target names in build scripts to ensure coverage.

## `sources/base-system/procps/library/COPYING`
- **Purpose:** Contains GNU Library GPL v2 (June 1991) license text and distribution conditions.
- **Important symbols/config:** Core clauses on modification/distribution, static/dynamic linking obligations, no-warranty terms.
- **Dependencies:** Legal metadata file; not runtime code.
- **Integration role:** Governs redistribution/compliance for this library subtree.
- **Risks:** Headers in source files reference LGPL 2.1+ wording; this file is older LGPLv2 text, so compliance review should verify intended effective license set in this repo.
- **Study notes:** Check for companion license files (`COPYING.LESSER`, `LICENSES/`) in adjacent directories to resolve version specificity.

## `sources/base-system/procps/library/capname.c`
- **Purpose:** Converts capability bitmask strings to readable capability-name lists.
- **Important symbols/config:** `procps_capmask_names`, `FULL_CAP`, `FULL_CAP_MASK`, `capability_isset`, `cap_names[]`, `CAPABILITY_COUNT`.
- **Dependencies:** `capnames.h`, `misc.h`, `procps-private.h`; parses hex via `sscanf(..., PRIx64, ...)`.
- **Integration role:** Used for formatting capability fields in higher-level proc output APIs.
- **Risks:** Loop uses `i <= CAPABILITY_COUNT` and indexes `cap_names[i]`; correctness depends on array sizing in headers. Truncation behavior emits `"+"`, which callers must interpret.
- **Study notes:** Validate expected behavior for unknown capability bits and buffers near boundary sizes.

## `sources/base-system/procps/library/devname.c`
- **Purpose:** Resolves device numbers (`dev_t`) to tty/device names.
- **Important symbols/config:** `dev_to_tty`, `driver_name`, `guess_name`, `link_name`, thread-local `tty_map`; flags `ABBREV_DEV`, `ABBREV_TTY`, `ABBREV_PTS`.
- **Dependencies:** `/proc/tty/drivers`, `/proc/<pid>/fd/*`, `/dev/*`, `stat`, major/minor macros.
- **Integration role:** Provides tty name rendering for process APIs (`top`, `ps`, and `pids` item setters).
- **Risks:** Heavy legacy mapping logic (hardcoded major/minor tables), environment-dependent paths, potential stale assumptions as kernel/device naming evolves.
- **Study notes:** Prioritize tests on modern distros and containerized environments where `/dev` and `/proc` visibility differ.

## `sources/base-system/procps/library/diskstats.c`
- **Purpose:** Implements libproc2 disk I/O context API (`new/ref/unref/get/reap/select/sort`) over `/proc/diskstats`.
- **Important symbols/config:** `diskstats_info`, `dev_node` history (`new/old`), `Item_table`, `DISKSTATS_logical_end`, `diskstats_read_failed`, `diskstats_stacks_alloc/fetch`.
- **Dependencies:** `/proc/diskstats`, `/sys/block`, `mergesort_r`, `strverscmp`, internal `diskstats.h`.
- **Integration role:** Core data-plane for per-device metrics and deltas, with reusable selection/reaping stack abstractions shared by other libproc2 modules.
- **Risks:** Parsing assumes fixed 14-field line shape; kernel format drift would break. Time granularity and delta semantics depend on successful periodic reads.
- **Study notes:** Track memory lifecycle of extent blobs and reconfiguration paths (`select_ext` vs `fetch_ext`) when changing requested item sets.

## `sources/base-system/procps/library/escape.c`
- **Purpose:** Sanitizes strings/commands for safe display, including UTF-8 validation and control-char escaping.
- **Important symbols/config:** `escape_str`, `escape_command`, `u8charlen`, `esc_all`, `SECURE_ESCAPE_ARGS`, flags `ESC_BRACKETS`/`ESC_DEFUNCT`.
- **Dependencies:** locale (`nl_langinfo(CODESET)`), `proc_t` command/state fields.
- **Integration role:** Shared output-safety utility used by process parsing/formatting (`readproc`, command fields).
- **Risks:** UTF-8 validator is explicitly “not future-proof”; may reject/replace edge-case valid sequences or evolve poorly with Unicode changes.
- **Study notes:** Add fuzz-style tests for malformed UTF-8 and mixed binary inputs; verify bracket/defunct formatting boundaries.

## `sources/base-system/procps/library/libproc2.pc.in`
- **Purpose:** pkg-config template for consumers linking `libproc2`.
- **Important symbols/config:** `Name`, `Version`, `Libs: -lproc2`, `Cflags: -I${includedir}`.
- **Dependencies:** Autoconf substitutions (`@prefix@`, `@libdir@`, `@VERSION@`).
- **Integration role:** External build integration contract for downstream projects.
- **Risks:** `Libs.private` empty; static-linking consumers may miss transitive deps if required by build configuration.
- **Study notes:** Verify generated `.pc` in installed artifacts for distro packaging.

## `sources/base-system/procps/library/libproc2.sym`
- **Purpose:** ELF symbol version script controlling exported ABI and version namespaces.
- **Important symbols/config:** `LIBPROC_2`, `LIBPROC_2.1`, `LIBPROC_2.2`; `global:` exported APIs; `local: *;` hides everything else.
- **Dependencies:** Linker version-script support and matching function implementations.
- **Integration role:** Preserves ABI compatibility and staged symbol additions (`procps_capmask_names`, `procps_sigmask_names` in 2.2).
- **Risks:** Export list drift (missing new API here) causes runtime symbol visibility bugs despite successful compile.
- **Study notes:** Cross-check with headers and release notes on every API addition.

## `sources/base-system/procps/library/meminfo.c`
- **Purpose:** Implements libproc2 memory/swap stats API over `/proc/meminfo`, including derived and delta fields.
- **Important symbols/config:** Large `meminfo_data` struct, hash map field resolver (`hsearch_r`), `Item_table`, `MEMINFO_logical_end`, `procps_meminfo_get/select`.
- **Dependencies:** `/proc/meminfo`, POSIX hash APIs, internal `meminfo.h`.
- **Integration role:** Central source for memory metrics consumed by top-like tools via typed result stacks.
- **Risks:** Field availability varies by kernel; missing/zero fields trigger fallback logic that can mask source anomalies. Container environments may distort totals/available math.
- **Study notes:** Verify behavior on kernels with new meminfo keys and in cgroup-constrained containers.

## `sources/base-system/procps/library/namespace.c`
- **Purpose:** Small namespace utility API: map namespace IDs↔names and read namespace inode IDs for a PID.
- **Important symbols/config:** `ns_names[]`, `procps_ns_get_name`, `procps_ns_get_id`, `procps_ns_read_pid`, `PROCPS_NS_COUNT`.
- **Dependencies:** `/proc/<pid>/ns/*`, `stat`.
- **Integration role:** Shared helper used by process collection code (`PROC_FILLNS` paths).
- **Risks:** Returns `0` for per-namespace read failures without detailed error granularity; callers must treat zero as “unavailable”.
- **Study notes:** Check enum/name ordering consistency with headers; this table is index-sensitive.

## `sources/base-system/procps/library/numa.c`
- **Purpose:** Optional NUMA support via runtime `dlopen`/`dlsym` of libnuma, with graceful no-NUMA fallback.
- **Important symbols/config:** Function pointers `numa_max_node`, `numa_node_of_cpu`; `numa_init`, `numa_uninit`; build flag `NUMA_DISABLE`; dev flag `PRETEND_NUMA`.
- **Dependencies:** `libdl`, `libnuma.so(.1)` at runtime unless disabled.
- **Integration role:** Enables NUMA node reporting in higher-level process/stat items without hard link dependency.
- **Risks:** Intentional `dlclose` avoidance (documented leak in libnuma path) trades memory cleanliness for stability; acceptable but noteworthy for long-lived daemons.
- **Study notes:** Confirm behavior when libnuma is present but missing symbols; fallback should stay deterministic (`-1`).

## `sources/base-system/procps/library/pids.c`
- **Purpose:** Main libproc2 process/task API implementation with configurable item selection, fetch/reap/select, sorting, and historical deltas.
- **Important symbols/config:** `pids_info`, massive `Item_table` mapping item→collector/sort/free/flags, history hash (`history_info`), `procps_pids_new/reset/get/reap/select/sort`.
- **Dependencies:** `readproc` oldlib backend (`openproc/readproc/readeither`), `devname`, `numa`, `wchan`, container helpers, `/proc` data.
- **Integration role:** Primary abstraction layer for process metrics in modern libproc2; bridges legacy readproc with typed result stacks.
- **Risks:** High complexity and many ownership paths (`STR_set`/`VEC_set` transfer semantics) increase memory-management fragility; item-table ordering must match enum exactly; history resizing error paths are critical.
- **Study notes:** Focus review on reset/reconfig logic, ENOMEM propagation, and string/vector ownership invariants under repeated reap/select cycles.

## `sources/base-system/procps/library/pwcache.c`
- **Purpose:** Thread-local UID/GID to name cache for user/group lookups.
- **Important symbols/config:** `pwcache_get_user`, `pwcache_get_group`, fixed hash buckets (`HASHSIZE 64`), per-thread linked chains.
- **Dependencies:** libc NSS interfaces `getpwuid`, `getgrgid`.
- **Integration role:** Reduces repeated passwd/group resolution overhead during process scans.
- **Risks:** Unbounded cache growth per thread lifetime; no eviction/reset API.
- **Study notes:** If used in very long-running high-churn UID/GID contexts, consider lifecycle cleanup strategy.

## `sources/base-system/procps/library/readproc.c`
- **Purpose:** Legacy `/proc` scanner and parser backing libproc2 process collection (processes, tasks, flags-driven field extraction).
- **Important symbols/config:** `openproc/closeproc/readproc/readeither`, parsers `stat2proc`, `status2proc`, `smaps2proc`, helpers for cmdline/env/cgroup conversion, container ID extraction, systemd/elogind integration.
- **Dependencies:** Extensive `/proc` filesystem reads, optional `sd-login` APIs, internal helpers (`escape`, `pwcache`, `namespace`, `devname`).
- **Integration role:** Data ingestion engine consumed directly by `pids.c`; supplies `proc_t` objects with many optional fields based on `PROC_FILL*` flags.
- **Risks:** Parsing logic is format-sensitive and performance-critical; many dynamic allocations per task; behavior differences between process and thread paths can be subtle. Global thread-local utility buffers are reused and must remain carefully bounded.
- **Study notes:** Key audit areas are parser robustness (`status2proc` hash dispatch), vector/string memory ownership, and fallback behavior when proc entries race/disappear.

