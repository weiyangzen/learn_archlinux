# Research: sources/base-system/systemd/src/basic/percent-util.c

Source group: `group-008584-0f78202c5436`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/basic/nulstr-util.c`
- **Purpose:** Utilities to convert between NUL-separated string blobs (`nulstr`) and `strv` arrays, with explicit handling for sized buffers and embedded empty entries.
- **Important symbols/config:** `nulstr_get()`, `strv_parse_nulstr_full()`, `strv_split_nulstr()`, `strv_make_nulstr()`, `set_make_nulstr()`.
- **Dependencies:** `strv` helpers (`strv_extend`, `strv_new`), allocation helpers (`new0`, `memdup_suffix0`, `GREEDY_REALLOC`), set-to-strv conversion.
- **Integration role:** Used by process/cmdline/env parsers and any code that serializes string vectors into compact IPC/file formats.
- **Risks/study notes:** Semantics differ between sized parse and iterator parse; `strv_make_nulstr()` appends an extra terminal NUL not counted in `ret_size` (easy to misuse).

### FILE: `sources/base-system/systemd/src/basic/nulstr-util.h`
- **Purpose:** Public API/macros for iterating and converting NUL-separated string sequences.
- **Important symbols/config:** `NULSTR_FOREACH`, `NULSTR_FOREACH_PAIR`, inline wrappers (`nulstr_contains`, `strv_parse_nulstr`, `strv_from_nulstr`).
- **Dependencies:** `basic-forward.h`, `Set` and `strv` types.
- **Integration role:** Common header used across `basic/` for nulstr iteration and conversions.
- **Risks/study notes:** `NULSTR_FOREACH` stops on empty string, so embedded empties require sized parsing APIs.

### FILE: `sources/base-system/systemd/src/basic/ordered-set.c`
- **Purpose:** Convenience operations for ordered sets (allocation-on-demand, string insertion helpers, pretty printing).
- **Important symbols/config:** `ordered_set_ensure_allocated`, `ordered_set_ensure_put`, `ordered_set_consume`, `ordered_set_put_strdup*_full`, `ordered_set_print`.
- **Dependencies:** Backed by ordered hashmap API; string/vector helpers; stdio output formatting.
- **Integration role:** Simplifies set usage at call sites, especially for owned strings and merged string collections.
- **Risks/study notes:** Ownership-sensitive paths (`consume` frees on duplicate/failure); return values encode added-vs-existing behavior.

### FILE: `sources/base-system/systemd/src/basic/ordered-set.h`
- **Purpose:** Thin typed wrapper over `OrderedHashmap` to provide set semantics and iteration helpers.
- **Important symbols/config:** Inline adapters (`ordered_set_put/get/remove/...`), `ORDERED_SET_FOREACH`, strdup helper macros with `string_hash_ops_free`.
- **Dependencies:** `hashmap.h` core implementation.
- **Integration role:** Shared abstraction for deterministic-order unique collections.
- **Risks/study notes:** Key/value are same pointer (`put(p,p)`); hash ops must match object lifetime rules.

### FILE: `sources/base-system/systemd/src/basic/origin-id.h`
- **Purpose:** Macro template to stamp objects with module-origin IDs and detect cross-module misuse.
- **Important symbols/config:** `_DEFINE_ORIGIN_ID_HELPERS`, `DEFINE_ORIGIN_ID_HELPERS`, `DEFINE_PRIVATE_ORIGIN_ID_HELPERS`.
- **Dependencies:** `random_u64()`, `getpid_cached()`, `pthread_once`.
- **Integration role:** ABI-safety guard when multiple copies of code may exist in one process.
- **Risks/study notes:** Must be used consistently in all relevant modules/types; check mixes random seed with PID to catch post-fork reuse.

### FILE: `sources/base-system/systemd/src/basic/os-util.c`
- **Purpose:** OS/extension release discovery and parsing utilities; image-name validation; support-EOL logic; fancy-name handling.
- **Important symbols/config:** `ImageClass` table lookup, `open_os_release*`, `open_extension_release*`, `parse_extension_release*`, `load_*_pairs`, `os_release_support_ended`, `use_fancy_name`.
- **Dependencies:** Path chasing, fd/stat/xattr helpers, env-file parsing, time/UTF-8/string utilities, logging.
- **Integration role:** Central plumbing for os-release and extension-release metadata across boot/runtime features (sysext/confext/machine image handling).
- **Risks/study notes:** Fallback extension-release search can return `-ENOTUNIQ` on ambiguity; strict-xattr behavior is subtle; date parsing expects `%Y-%m-%d` UTC semantics.

### FILE: `sources/base-system/systemd/src/basic/os-util.h`
- **Purpose:** API contract for image class enums and os/extension-release helpers.
- **Important symbols/config:** `ImageClass` enum boundaries, parse/load macros (`parse_os_release`, `parse_extension_release_at`), tree checks.
- **Dependencies:** `basic-forward.h`.
- **Integration role:** Shared interface used by components needing release metadata.
- **Risks/study notes:** Macro argument order for parse helpers is easy to misread; `_IMAGE_CLASS_INVALID` routes to normal os-release path.

### FILE: `sources/base-system/systemd/src/basic/parse-util.c`
- **Purpose:** Core parsers for booleans, numeric types, ranges/sizes, ports, loadavg fixed-point, capability sets, and safe `atoi` family.
- **Important symbols/config:** `parse_boolean`, `parse_size`, `safe_atou_full` flags, `parse_ip_port_range`, `parse_capability_set`, `nft_identifier_valid`.
- **Dependencies:** capability APIs, string/extract helpers, errno mapping, kernel constants (MTU, nft limits).
- **Integration role:** Foundational parsing layer reused broadly in config, procfs, unit/property parsing.
- **Risks/study notes:** Distinguish `EINVAL` vs `ERANGE` semantics carefully; `mangle_base()` accepts `0b`/`0o`; `parse_size()` allows chained terms with descending suffix precedence.

### FILE: `sources/base-system/systemd/src/basic/parse-util.h`
- **Purpose:** Public declarations/macros for parser utilities and safe numeric conversion flags.
- **Important symbols/config:** `SAFE_ATO_*` flags, inline width-specialized wrappers (`safe_atou32`, `safe_atou64`, etc.), `loadavg_t` macros.
- **Dependencies:** type-size assumptions via `assert_cc`.
- **Integration role:** Uniform conversion API for the codebase.
- **Risks/study notes:** Behavior varies with architecture (`LONG_MAX` branches); callers must pass correct base/flag combinations.

### FILE: `sources/base-system/systemd/src/basic/path-util.c`
- **Purpose:** Path normalization/comparison/splitting, executable lookup, glob-prefix matching, and path list resolution.
- **Important symbols/config:** `path_make_relative`, `path_simplify_full`, `path_find_first/last_component`, `find_executable_full`, `default_PATH`.
- **Dependencies:** chase/fs/stat/fd/log helpers, glob/fnmatch, string/strv utilities.
- **Integration role:** Core path logic used by process execution, configuration validation, and filesystem operations.
- **Risks/study notes:** Many helpers preserve nuanced semantics (absolute vs relative, dot-dot safety, trailing slash); executable search ignores non-absolute PATH elements.

### FILE: `sources/base-system/systemd/src/basic/path-util.h`
- **Purpose:** Public path API and constants for default PATH layouts.
- **Important symbols/config:** PATH composition macros, `PathStartWithFlags`, `PathSimplifyFlags`, `path_join/path_extend` vararg macros.
- **Dependencies:** `basic-forward.h`, `STRV_MAKE`-based convenience macros.
- **Integration role:** Widely included utility header for path operations and predicates.
- **Risks/study notes:** Macro helpers like `PATH_FOREACH_PREFIX*` mutate buffers in place; callers must provide writable storage.

### FILE: `sources/base-system/systemd/src/basic/pcapng.h`
- **Purpose:** Struct/constant definitions for writing/reading PCAPNG blocks/options.
- **Important symbols/config:** block type enums, option enums, `PCAPNG_BYTE_ORDER_MAGIC`, section/interface/EPB/ISB structs.
- **Dependencies:** only forward/basic types.
- **Integration role:** Shared binary layout contract for packet-capture related code.
- **Risks/study notes:** Layout/padding/endian correctness is critical; comments reference draft/RFC lineage (spec evolution awareness needed).

### FILE: `sources/base-system/systemd/src/basic/percent-util.c`
- **Purpose:** Parse percent-family values (`%`, `‰`, `‱`) with bounded and unbounded variants.
- **Important symbols/config:** `parse_percent*`, `parse_permille*`, `parse_permyriad*`, internal parsers for whole/tenths/hundredths.
- **Dependencies:** `safe_atoi`, string suffix helpers (`endswith`).
- **Integration role:** Normalized fractional parsing for settings that accept multiple notation styles.
- **Risks/study notes:** Decimal-place rules are strict (e.g., percent-to-permyriad allows max two fractional digits); negative values rejected.

### FILE: `sources/base-system/systemd/src/basic/percent-util.h`
- **Purpose:** API plus scale conversion helpers between percent-like ints and full `uint32_t` scale.
- **Important symbols/config:** `UINT32_SCALE_FROM_*`, `UINT32_SCALE_TO_*`, `PERMYRIAD_AS_PERCENT_FORMAT_*`.
- **Dependencies:** clamp/assert/error conventions.
- **Integration role:** Bridges human-readable percentages and internal normalized scale values.
- **Risks/study notes:** Conversions clamp on input and round; reverse conversion can return `-ERANGE` for overflow-to-int edge cases.

### FILE: `sources/base-system/systemd/src/basic/pidfd-util.c`
- **Purpose:** pidfd feature detection and metadata extraction (pid, ppid, uid, cgroupid, namespace fds, inode IDs).
- **Important symbols/config:** `pidfd_check_pidfs`, `pidfd_get_info`, `pidfd_get_pid` (ioctl then fdinfo fallback), `pidfd_get_inode_id*`.
- **Dependencies:** ioctl/kernel pidfd APIs, procfs field parsing, fs-type checks, handle/stat fallbacks.
- **Integration role:** Backend primitives for robust process identity and race-resistant process operations.
- **Risks/study notes:** Heavy kernel-version behavior variance; static/thread-local capability caches can mask runtime environment changes per thread.

### FILE: `sources/base-system/systemd/src/basic/pidfd-util.h`
- **Purpose:** Public pidfd utility interface.
- **Important symbols/config:** getters for pid/ns/uid/ppid/cgroup/inode, pidfs check.
- **Dependencies:** exports `<sys/pidfd.h>` and `pidfd_info` types.
- **Integration role:** consumed by `pidref` and process utilities.
- **Risks/study notes:** Callers must handle `-EOPNOTSUPP`/`-ENOPKG`/`-ESRCH` distinctions correctly.

### FILE: `sources/base-system/systemd/src/basic/pidref.c`
- **Purpose:** Implements `PidRef` lifecycle/operations: acquisition, equality, signaling, waiting, verification, hashing.
- **Important symbols/config:** `pidref_set_*`, `pidref_equal`, `pidref_verify`, `pidref_wait_for_terminate_full`, `pidref_is_self`, hash ops definitions.
- **Dependencies:** pidfd utilities, process helpers, fd waiting, signal/waitid APIs, hash/siphash.
- **Integration role:** High-level process reference abstraction to avoid PID reuse races while degrading gracefully when pidfd features are partial.
- **Risks/study notes:** Semantics differ for unset/remote/automatic refs; equality may intentionally return true on verification fallback failures; timeout wait requires pidfd.

### FILE: `sources/base-system/systemd/src/basic/pidref.h`
- **Purpose:** Defines `PidRef` model and API, including special states and cleanup helpers.
- **Important symbols/config:** `PidRef` fields (`pid`, `fd`, `fd_id`), `PIDREF_NULL`, `PIDREF_AUTOMATIC`, `pidref_is_set/remote`.
- **Dependencies:** signal/basic types, hash ops externs.
- **Integration role:** Core process handle type used across modules that track processes over time.
- **Risks/study notes:** Remote state encoded as `fd == -EREMOTE`; many APIs return `-ESRCH`/`-EREMOTE` depending on state.

### FILE: `sources/base-system/systemd/src/basic/prioq.c`
- **Purpose:** Binary-heap priority queue implementation with optional caller-maintained index tracking.
- **Important symbols/config:** `prioq_put`, `prioq_pop`, `prioq_remove`, `prioq_reshuffle`, `shuffle_up/down`, `PRIOQ_IDX_NULL` handling.
- **Dependencies:** allocation helpers, caller-provided comparator.
- **Integration role:** Generic scheduling/ordering primitive for O(log n) insert/remove and O(1) top access.
- **Risks/study notes:** Index pointer correctness depends on caller lifetime; comparator must be stable/consistent for heap invariants.

### FILE: `sources/base-system/systemd/src/basic/prioq.h`
- **Purpose:** Public API/macros for priority queue operations.
- **Important symbols/config:** typed `prioq_ensure_put` macro, `PRIOQ_FOREACH_ITEM`, cleanup helper.
- **Dependencies:** `compare_func_t` from forward types.
- **Integration role:** Reusable container interface for components needing priority ordering.
- **Risks/study notes:** `PRIOQ_FOREACH_ITEM` iterates by current heap array order (not sorted order beyond heap property).

### FILE: `sources/base-system/systemd/src/basic/proc-cmdline.c`
- **Purpose:** Read, tokenize, filter, and query kernel command-line arguments with initrd-aware `rd.` handling.
- **Important symbols/config:** `proc_cmdline*`, `proc_cmdline_filter_pid1_args`, `proc_cmdline_get_key/get_bool`, relaxed key comparison (`-` vs `_`).
- **Dependencies:** file/proc readers, container detection, argv/strv parsing, boolean parser, initrd/virt helpers.
- **Integration role:** Central command-line intake for boot/runtime behavior toggles and option dispatch.
- **Risks/study notes:** Option filtering emulates getopt-like state machine and can be subtle with optional args; environment override (`SYSTEMD_PROC_CMDLINE`) affects behavior in tests/debug.

### FILE: `sources/base-system/systemd/src/basic/proc-cmdline.h`
- **Purpose:** Public flags/types/APIs for proc cmdline parsing.
- **Important symbols/config:** `ProcCmdlineFlags`, callback type `proc_cmdline_parse_t`, key query helpers.
- **Dependencies:** basic-forward types.
- **Integration role:** Shared interface for modules consuming kernel cmdline settings.
- **Risks/study notes:** Some flag combinations are invalid for certain functions (enforced by assertions in C file).

### FILE: `sources/base-system/systemd/src/basic/process-util.c`
- **Purpose:** Broad process utility layer: cmdline/comm/status/procfs queries, pid/ppid/start-time lookups, forking wrappers, namespace fork, spawn wrappers, process liveness checks.
- **Important symbols/config:** `pid_get_*` family, `pidref_get_*` wrappers with verification, `pidref_safe_fork_full`, `namespace_fork_full`, `getpid_cached`, `posix_spawn_wrapper`, `read_errno/report_errno_and_exit`.
- **Dependencies:** extensive (`pidref`, `pidfd`, fd/fs/log/signal/namespace/cgroup/rlimit/socket/time/path/nulstr parsers).
- **Integration role:** One of the key glue modules for process lifecycle management and safe child handling across systemd components.
- **Risks/study notes:** High complexity and many mode flags in fork/spawn paths; subtle race handling (PID reuse, reparenting); behavior differs by kernel/features (`pidfd`, clone3, cgroup clone-into support).

