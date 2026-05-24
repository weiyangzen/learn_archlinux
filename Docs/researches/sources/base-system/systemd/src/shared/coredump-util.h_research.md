# Research: sources/base-system/systemd/src/shared/coredump-util.h

Source group: `group-008807-8cc4fe23bc7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/shared/conf-parser.c`
- **Purpose**
  - Core line-oriented config parser engine used across systemd shared code: parses sectioned `key=value` files, dispatches to typed callbacks, supports main file + drop-ins, and records file `stat` metadata for change detection.
- **Important symbols / configuration**
  - Lookup path: `config_item_table_lookup()` (linear table) and `config_item_perf_lookup()` (gperf/perfect-hash style, offset-based data binding).
  - Parse pipeline: `config_parse()` → `parse_line()` → `next_assignment()` → parser callback.
  - Drop-in orchestration: `config_parse_many_full()`, `config_parse_many_files()`, `config_parse_standard_file_with_dropins_full()`.
  - Change tracking: `hashmap_put_stats_by_path()`, `config_get_stats_by_path()`, `stats_by_path_equal()`.
  - Section utilities: `ConfigSection` hash/compare/new + `config_section_parse()` for section-object parsers.
  - Large family of `config_parse_*` typed handlers (bool, size/time, IDs, paths, addr/prefix, mtu, rlimit, calendar, timezone, protocol, etc.).
  - Behavior flags: `CONFIG_PARSE_RELAXED` (suppress unknown-key warnings), `CONFIG_PARSE_WARN` (promote logging severity).
- **Dependencies**
  - Heavy reuse of shared helpers: string parsing, validation, network/address parsing, logging, file I/O, path safety, hashmaps/sets, `conf_files_list_dropins()`, `chase_and_fopenat_unlocked()`.
- **Integration role**
  - Foundational parser infrastructure for many subsystem-specific config tables in systemd; centralizes syntax handling, safety checks, and assignment semantics.
- **Risks**
  - Many handlers intentionally “warn and ignore” invalid input; callers must not assume strict failure unless specific `ltype`/flags enforce fatal behavior.
  - Section filtering + relaxed mode can silently skip settings.
  - Duplicate/symlinked main-vs-drop-in handling depends on inode checks; edge cases rely on filesystem correctness.
  - Continuation handling and UTF-8 checks are robust, but very long lines fail hard (`-ENOBUFS`).
- **Study notes**
  - Best entry points: `config_parse()` and `config_parse_many_full()`.
  - For any specific key, inspect its table entry (`ltype`, target pointer/offset) and matching `config_parse_*` callback semantics.

---

### `sources/base-system/systemd/src/shared/conf-parser.h`
- **Purpose**
  - Public interface for the shared config parser framework, table formats, flags, parser prototypes, and helper macros.
- **Important symbols / configuration**
  - Table structs: `ConfigTableItem` (direct pointer target) and `ConfigPerfItem` (userdata offset target).
  - Lookup abstraction: `ConfigItemLookup`.
  - Main APIs: `config_parse*`, `config_parse_many_full`, drop-in helpers, stats-map APIs.
  - Section parser abstraction: `ConfigSectionParser`, `config_section_parse()`.
  - Macro generators: `DEFINE_CONFIG_PARSE*` family for consistent parser callback definitions.
  - String constraints via `ConfigParseStringFlags`.
- **Dependencies**
  - `conf-parser-forward.h`, logging, fd/shared forward types, hashmap/set types via forward headers.
- **Integration role**
  - Contract layer used by all modules defining config tables and parser callbacks.
- **Risks**
  - Macro-heavy API can hide behavior; wrong `ltype` meaning or wrong data pointer/offset causes subtle runtime misparse.
  - Inline wrappers default to root/current-dir assumptions (`XAT_FDROOT`, `AT_FDCWD`) that matter for namespace-aware code.
- **Study notes**
  - Treat this header as the parser DSL: table row + callback + ltype conventions define behavior.

---

### `sources/base-system/systemd/src/shared/copy.c`
- **Purpose**
  - Comprehensive file/tree copy engine supporting efficient data movement, metadata preservation, hardlink reconstruction, sparse holes, reflinks, fsync policies, SELinux labeling, and optional fs-verity propagation.
- **Important symbols / configuration**
  - Data copy core: `copy_bytes_full()` with strategy cascade: `reflink` (optional) → `copy_file_range` → `sendfile` → read/write fallback.
  - Sparse support: `COPY_HOLES` + `create_hole()` with `SEEK_DATA/SEEK_HOLE`.
  - Recursive copy core: `fd_copy_tree_generic()` + leaf helpers (`fd_copy_regular/symlink/fifo/node`) + directory recursion `fd_copy_directory()`.
  - Hardlink preservation: `HardlinkContext`, `try_hardlink()`, `memorize_hardlink()` using on-disk inode lookup dir.
  - Attribute/xattr/time helpers: `copy_times()`, `copy_xattr()`, `copy_access()/owner()/rights`.
  - Atomic and path-level APIs: `copy_file_at_full()`, `copy_file_atomic_at_full()`, `copy_tree_at_full()`, `copy_directory_at_full()`.
  - Integrity extras: `COPY_VERIFY_LINKED`, `COPY_PRESERVE_FS_VERITY`, `prepare_nocow()`.
- **Dependencies**
  - Linux syscalls/ioctls (`copy_file_range`, `sendfile`, `FICLONE*`, fs-verity ioctls, `fallocate`, `syncfs`) and many systemd shared fs/path/xattr/selinux helpers.
- **Integration role**
  - Shared low-level copy primitive used by higher-level image, filesystem, and deployment flows that need correctness and policy control.
- **Risks**
  - Complex flag interactions (`MERGE`, `REPLACE`, `LOCK_BSD`, sync variants) can change semantics significantly.
  - Partial failures may leave partial trees/files unless atomic path used.
  - Hardlink and fs-verity flows are Linux/filesystem-feature dependent; unsupported cases may degrade or fail per flags.
  - TOCTOU window mitigation exists (`COPY_VERIFY_LINKED`) but only when requested.
- **Study notes**
  - Start with `copy_file_at_full()` (single file) and `copy_tree_at_full()` (recursive) to understand call graph.
  - For performance behavior, inspect `copy_bytes_full()` branch conditions and limits (`PROGRESS_STEP_SIZE`, `COPY_BUFFER_SIZE`).

---

### `sources/base-system/systemd/src/shared/copy.h`
- **Purpose**
  - Public API and flags for shared copy operations (bytes, file, atomic file, directory/tree, reflink).
- **Important symbols / configuration**
  - `CopyFlags` defines policy matrix (reflink, merge/replace, mount boundary, xattrs, holes, sync mode, hardlinks, signal cancel, fs-verity, lock return, etc.).
  - `DenyType` for inode/content exclusion in tree copy denylist.
  - Progress callbacks: `copy_progress_bytes_t`, `copy_progress_path_t`.
  - Convenience wrappers around `_full` functions with default `AT_FDCWD`/NULL params.
- **Dependencies**
  - Forward shared types (`Hashmap`, `struct stat`, uid/gid types).
- **Integration role**
  - Stable interface layer consumed by other systemd modules; keeps copy policy explicit via bitflags.
- **Risks**
  - Misconfigured flags can weaken durability (`COPY_FSYNC*` omitted), alter overwrite behavior, or skip expected metadata.
  - Wrapper defaults may hide needed explicitness in namespace/chroot contexts.
- **Study notes**
  - Always audit call sites for exact `CopyFlags`; behavior is primarily flag-driven.

---

### `sources/base-system/systemd/src/shared/coredump-util.c`
- **Purpose**
  - Utilities for core-dump policy: dumpable mode, coredump filter parsing/writing, auxv parsing for security-relevant IDs, and host-level core disabling helper.
- **Important symbols / configuration**
  - `set_dumpable()` wraps `prctl(PR_SET_DUMPABLE)`.
  - `coredump_filter_mask_from_string()` parses symbolic tokens (`default`, `all`, named filters) and numeric masks.
  - `parse_auxv()` dispatches to 32/64-bit parsers to extract `AT_SECURE`, UID/EUID/GID/EGID.
  - `set_coredump_filter()` writes `/proc/self/coredump_filter`.
  - `disable_coredumps()` sets `/proc/sys/kernel/core_pattern` to pipe into `/bin/false` unless in container.
- **Dependencies**
  - ELF constants, `prctl`, procfs/sysctl writes, string-table helpers, unaligned readers, container detection.
- **Integration role**
  - Shared security/runtime helper for components managing dump behavior and interpreting process metadata.
- **Risks**
  - System-wide core disabling is intrusive and privilege-dependent.
  - Auxv parsing assumes valid buffer format and ELF class; malformed auxv returns errors.
- **Study notes**
  - `parse_auxv` macro-generated routines are key for understanding robustness checks (alignment/terminator).

---

### `sources/base-system/systemd/src/shared/coredump-util.h`
- **Purpose**
  - Public declarations/enums for coredump filters, dumpable mode, auxv parsing, and coredump policy setters.
- **Important symbols / configuration**
  - `CoredumpFilter` enum + `COREDUMP_FILTER_MASK_DEFAULT`/`_ALL`.
  - `SuidDumpMode` mirrors kernel `PR_SET_DUMPABLE` modes.
  - API: `set_dumpable`, `coredump_filter_mask_from_string`, `parse_auxv`, `set_coredump_filter`, `disable_coredumps`.
- **Dependencies**
  - Shared forward declarations and errno enum conventions.
- **Integration role**
  - Interface for callers needing controlled core-dump behavior.
- **Risks**
  - `MASK_ALL` intentionally `UINT32_MAX` (not `UINT64_MAX`) due kernel behavior; callers must not assume full 64-bit acceptance.
- **Study notes**
  - Enum/string lookup pairing (`DECLARE_STRING_TABLE_LOOKUP`) is central for CLI/config token parsing.

---

### `sources/base-system/systemd/src/shared/cpu-set-util.c`
- **Purpose**
  - CPU affinity set utility layer: parsing, mutation, serialization, dbus conversion, and effective CPU count discovery.
- **Important symbols / configuration**
  - Internal cap: `CPU_SET_MAX_NCPU` = 8192.
  - Converters: `cpu_set_to_string()`, `cpu_set_to_range_string()`, `cpu_set_to_mask_string()`.
  - Builders: `cpu_set_realloc/add/add_range/add_set/add_all`.
  - Parser: `config_parse_cpu_set()` for config callbacks; `parse_cpu_set()` as standalone.
  - Runtime queries: `cpus_in_affinity_mask()`, `cpus_online()` (min of `sysconf` and cgroup effective cpuset).
  - D-Bus marshalling: `cpu_set_to_dbus()` / `cpu_set_from_dbus()`.
- **Dependencies**
  - libc `CPU_*` macros, scheduler affinity syscall, cgroup attribute helpers, shared parsing/logging helpers.
- **Integration role**
  - Used by units/resources codepaths where CPU lists/masks are configured or transmitted.
- **Risks**
  - Invalid ranges may be ignored (non-critical config mode), potentially surprising users.
  - Large/high-index CPU specs hit explicit range limits.
  - `cpus_online()` depends on cgroup read success; falls back to system-reported online CPUs.
- **Study notes**
  - `config_parse_cpu_set()` has dual behavior via `ltype`: strict/debug-style parser mode vs config warning mode.

---

### `sources/base-system/systemd/src/shared/cpu-set-util.h`
- **Purpose**
  - Public API/type declarations for `CPUSet` lifecycle, parsing/formatting, dbus conversion, and CPU count helpers.
- **Important symbols / configuration**
  - `CPUSet { cpu_set_t *set; size_t allocated; }` tracks dynamic size explicitly.
  - Cleanup/replace helpers: `cpu_set_done()`, `cpu_set_done_and_replace`.
  - API set mirrors `.c` implementation; inline `cpu_set_count()` safely handles empty cases.
- **Dependencies**
  - `<sched.h>`, parser callback prototypes, shared forward types.
- **Integration role**
  - Contract for modules that store or parse CPU affinity masks.
- **Risks**
  - Callers must respect allocation ownership and cleanup discipline (`cpu_set_done`) to avoid leaks.
- **Study notes**
  - Treat `allocated` as byte-size contract for all `CPU_*_S` operations; mixing mismatched sizes is a correctness hazard.

