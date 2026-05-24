# Research: sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/ether-addr-util.c

Source group: `group-004061-10e00be7feb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/alloc-util.c`
- **Purpose:** Core heap helpers for duplication and growth (`memdup*`, `greedy_realloc*`) with overflow and size-safety checks.
- **Important symbols/config:** `memdup()`, `memdup_suffix0()` (extra NUL byte), `greedy_realloc()`, `greedy_realloc0()`, `greedy_realloc_append()`, `expand_to_usable()`.
- **Dependencies:** `MALLOC_SIZEOF_SAFE`, `MUL_ASSIGN_SAFE`, `memcpy_safe`, `memzero`, `_unlikely_` macros from shared utility headers.
- **Integration role:** Central allocator backend used by many parsing/building paths that need amortized array growth.
- **Risks:** Relies on allocator usable-size behavior via `MALLOC_SIZEOF_SAFE`; incorrect `size` argument to `greedy_realloc*` can cause logic errors.
- **Study notes:** Track callsites using `GREEDY_REALLOC*` macros to ensure `need` counts elements, not bytes.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/alloc-util.h`
- **Purpose:** Allocation macro layer (heap + stack) and safety wrappers around multiply, duplicate, realloc-zeroing, and cleanup patterns.
- **Important symbols/config:** `new/new0/newa/newa0`, `malloc_multiply`, `memdup_multiply`, `MALLOC_SIZEOF_SAFE`, `MALLOC_ELEMENTSOF`, `_cleanup_free_`, `realloc0`, `ALLOCA_MAX`.
- **Dependencies:** `assert-util.h`, `memory-util.h`, `macro.h`; optional MemorySanitizer via `HAS_FEATURE_MEMORY_SANITIZER`.
- **Integration role:** Shared contract for type-safe allocation idioms across this library.
- **Risks:** Heavy macro use + compiler attributes (`_alloc_`, `_returns_nonnull_`) can be non-portable/toolchain-sensitive.
- **Study notes:** Understand `expand_to_usable()` + `malloc_usable_size()` rationale; it is key to later realloc helpers.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/arphrd-util.h`
- **Purpose:** ARPHRD mapping API declaration.
- **Important symbols/config:** `arphrd_to_name()`, `arphrd_from_name()`, `arphrd_to_hw_addr_len()`.
- **Dependencies:** `inttypes.h`, `stddef.h`.
- **Integration role:** Provides canonical hardware-type ↔ name conversion and hardware-address length lookup.
- **Risks:** Header-only view; behavior/coverage depends on unseen implementation table.
- **Study notes:** Locate implementation to confirm supported ARPHRD IDs and normalization rules.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/assert-util.h`
- **Purpose:** Assertion-return helpers with logging side effects.
- **Important symbols/config:** `assert_log`, `assert_return`, `assert_return_errno`, runtime toggle getters/setters for assert-return criticality.
- **Dependencies:** `assert-fundamental.h`, `macro.h`; uses `log_internal()` and GLib warning helper in current macro form.
- **Integration role:** Standardized early-return guard style across subsystem code.
- **Risks:** In this adapted variant, `log_assert_failed_return` is macro-expanded logging; side effects differ from function-based upstream pattern.
- **Study notes:** Check where `assert_return*` is used in hot paths because it alters control flow + `errno`.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/bitfield.h`
- **Purpose:** Type-safe bit-index and bit-iteration macros.
- **Important symbols/config:** `INDEX_TO_MASK`, `INDEXES_TO_MASK`, `SET_BIT/CLEAR_BIT/BIT_SET`, `BIT_FOREACH`, `BIT_NEXT_SET`.
- **Dependencies:** `macro.h` (assert helpers, uniqueness macros, flag macros).
- **Integration role:** Used by feature/flag manipulators (notably fallback loops like `BIT_FOREACH` in chattr).
- **Risks:** Macro evaluation complexity; wrong signedness/type width can produce subtle shifts if misused.
- **Study notes:** `INDEX_TO_MASK` has compile-time fast path and runtime assertions; useful for debugging invalid bit indices.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/btrfs.c`
- **Purpose:** Btrfs subvolume creation utilities with validation and mkdir fallback.
- **Important symbols/config:** `btrfs_validate_subvolume_name`, `btrfs_subvol_make`, `btrfs_subvol_make_fallback`.
- **Dependencies:** Linux `BTRFS_IOC_SUBVOL_CREATE`, path helpers (`path_extract_*`), fd reopen/open helpers.
- **Integration role:** Abstracts filesystem-specific creation while giving callers a uniform “subvol or dir” outcome.
- **Risks:** Uses `strncpy` into ioctl struct (safe due zero-init but truncation semantics matter); fallback umask handling must stay paired.
- **Study notes:** Return convention of `_fallback` is tri-state (`1` subvol, `0` dir fallback, `<0` error).

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/btrfs.h`
- **Purpose:** Public declarations for Btrfs helper functions.
- **Important symbols/config:** Validation + create + create-with-fallback APIs.
- **Dependencies:** `fcntl.h` for `AT_FDCWD`/mode-related types.
- **Integration role:** Minimal interface boundary for callers needing btrfs-aware directory creation.
- **Risks:** No include guard pragma in snippet, but conventional header style still valid.
- **Study notes:** Pair with `.c` to keep behavior expectations on return codes.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/cgroup-util.h`
- **Purpose:** Large cgroup abstraction surface (controller enums/masks, attribute I/O, process enumeration, kill operations, path parsing, unified-mode detection).
- **Important symbols/config:** `CGroupController`, `CGroupMask`, weight/limit constants, `CGroupFlags`, managed OOM enums, `cg_file_handle` helpers.
- **Dependencies:** kernel/fs types, `PidRef`, `Set`, shared constants/util macros.
- **Integration role:** Core control-plane header for cgroup v1/v2 management and policy plumbing.
- **Risks:** Very wide API; version/feature drift across kernels is a major compatibility surface.
- **Study notes:** Start from mask/controller conversions and unified-mode probes (`cg_unified*`) before deeper attribute calls.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/chase.h`
- **Purpose:** Secure path “chasing”/normalization/open/stat interface with explicit policy flags.
- **Important symbols/config:** `ChaseFlags` (nofollow, safe transition, in-root resolution, parent extraction, mkdir-on-missing, type constraints), `CHASE_MAX`, `chase*`/`chaseat*` APIs.
- **Dependencies:** `stat-util.h`, stdio/dirent types.
- **Integration role:** Central path resolution primitive used to avoid symlink and privilege-boundary pitfalls.
- **Risks:** Flag combinations are nuanced; misuse can weaken intended safety guarantees.
- **Study notes:** Pay special attention to `CHASE_SAFE`, `CHASE_PROHIBIT_SYMLINKS`, and `CHASE_AT_RESOLVE_IN_ROOT`.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/chattr-util.c`
- **Purpose:** Read/set Linux inode flags via `FS_IOC_{GET,SET}FLAGS`, including robust fallback behavior.
- **Important symbols/config:** `chattr_full`, `read_attr_fd`, `read_attr_at`, fallback mode `CHATTR_FALLBACK_BITWISE`.
- **Dependencies:** ioctl/fs flags, `bitfield.h` iteration, fd reopen helpers, errno classification helpers.
- **Integration role:** Filesystem attribute enforcement with careful verification for filesystems that silently ignore sets.
- **Risks:** ioctl behavior varies by FS/device; code defensively rejects non-regular/non-dir to avoid ioctl collisions.
- **Study notes:** Return semantics: `1` changed/applied, `0` no-op, negative errors including synthesized `-ENOANO`.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/chattr-util.h`
- **Purpose:** Chattr flag policy definitions and wrappers.
- **Important symbols/config:** `CHATTR_EARLY_FL`, `CHATTR_ALL_FL`, `CHATTR_SECRET_FLAGS`, `ChattrApplyFlags`, convenience wrappers (`chattr_at/fd/path`, `chattr_secret`).
- **Dependencies:** `missing_fs.h` for filesystem flag constants.
- **Integration role:** Encodes higher-level flag sets for common lifecycle cases (early-create, secret files).
- **Risks:** “Early” flags are FS-specific assumptions; behavior may differ on non-supporting filesystems.
- **Study notes:** `chattr_secret()` always enables bitwise fallback for resilience.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/constants.h`
- **Purpose:** Compile-time feature probes and shared system default constants.
- **Important symbols/config:** sanitizer feature defines, timeout defaults, config path cascades (`CONF_PATHS*`), memlock defaults, varlink paths, kernel baseline.
- **Dependencies:** Expected time-unit macros (`USEC_PER_*`, defaults from elsewhere).
- **Integration role:** Single source for baseline tunables and portability feature flags.
- **Risks:** Hidden dependency on external macro definitions can break if include ordering changes.
- **Study notes:** `HAS_FEATURE_*_SANITIZER` affects conditional behavior in other headers (e.g., alloc/msan helpers).

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/devnum-util.c`
- **Purpose:** Parse/format device major:minor and map between canonical synthetic device paths and `(mode,dev_t)`.
- **Important symbols/config:** `parse_devnum`, `device_path_make_major_minor`, `device_path_make_inaccessible`, `device_path_parse_major_minor`.
- **Dependencies:** parse/path/string helpers, `makedev`, mode checks.
- **Integration role:** Supports device policy logic without mandatory filesystem I/O for common path forms.
- **Risks:** Limited accepted path forms; non-canonical device paths return `-ENODEV`.
- **Study notes:** Special handling of `/run/systemd/inaccessible/{chr,blk}` maps to `(major=0,minor=0)`.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/devnum-util.h`
- **Purpose:** Device-number bounds, formatting, conversions, and API declarations.
- **Important symbols/config:** `DEVNUM_MAJOR_MAX`, `DEVNUM_MINOR_MAX`, `DEVICE_{MAJOR,MINOR}_VALID`, `DEVNUM_FORMAT_*`, `FORMAT_DEVNUM`.
- **Dependencies:** `stdio-util.h`, sys types.
- **Integration role:** Validation contract for parsing and for callsites that manipulate device IDs.
- **Risks:** Header declares `device_path_make_canonical()` while shown `.c` has it disabled (`NM_IGNORED`), so consumers must match build configuration.
- **Study notes:** The validity macros intentionally avoid `-Wtype-limits` pitfalls.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/dns-def.h`
- **Purpose:** DNS size-limit constants.
- **Important symbols/config:** `DNS_LABEL_MAX`, escaped label max, hostname max (presentation and wire), max labels.
- **Dependencies:** none beyond preprocessor.
- **Integration role:** Shared bounds for DNS parsing/serialization and validation.
- **Risks:** Pure constants; correctness depends on all parsers consistently using them.
- **Study notes:** Distinguish `DNS_HOSTNAME_MAX` (253, text) vs `DNS_WIRE_FORMAT_HOSTNAME_MAX` (255, wire with terminator).

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/env-file.c`
- **Purpose:** Environment-file parser with shell-like quoting/escaping behavior for key/value extraction.
- **Important symbols/config:** `parse_env_file_internal` state machine, `parse_env_file_push`, UTF-8 validation helper, exported `parse_env_filev`.
- **Dependencies:** file readers (`read_full_stream/file`), `GREEDY_REALLOC`, string/utf8/log helpers.
- **Integration role:** Converts env-file content into caller-selected outputs via callback; current active path mainly key-targeted extraction.
- **Risks:** Parser behavior around escaped-comment continuation changed (explicit debug log note); many upstream helpers in file are disabled via `NM_IGNORED`.
- **Study notes:** Track state transitions (`PRE_KEY`→`KEY`→`PRE_VALUE`...) to reason about whitespace trimming and quote semantics.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/env-file.h`
- **Purpose:** Public env-file parsing/loading/writing API declarations.
- **Important symbols/config:** variadic parse helpers/macros, load/merge/write APIs.
- **Dependencies:** stdio/fcntl/stdarg + `macro.h`.
- **Integration role:** Intended façade for callers that need env-file read/merge/write operations.
- **Risks:** In this code snapshot, several declared functions are in `#if 0` blocks in `.c`; verify link-time availability in this fork.
- **Study notes:** `parse_env_file(...)` macro appends sentinel `NULL` automatically.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/env-util.c`
- **Purpose:** Environment utility implementations; active subset focuses on getenv parsing and simple set/unset helpers.
- **Important symbols/config:** active: `strv_env_pairs_get`, `getenv_bool`, `secure_getenv_bool`, `secure_getenv_uint64`, `set_unset_env`, `putenv_dup`; many advanced env-manipulation functions are disabled.
- **Dependencies:** parse helpers (`parse_boolean`, `safe_atou64`), allocation/string helpers.
- **Integration role:** Bridges environment variables into typed values and controlled mutation.
- **Risks:** Large API surface is partially compiled out (`NM_IGNORED`); header/API expectations must match build.
- **Study notes:** `putenv_dup` intentionally uses `setenv` semantics to avoid `putenv` lifetime pitfalls.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/env-util.h`
- **Purpose:** Full environment utility API contract and flags.
- **Important symbols/config:** `ReplaceEnvFlags`, `replace_env*`, `strv_env_*` family, typed getenv helpers.
- **Dependencies:** std headers + `macro.h`.
- **Integration role:** Central declaration point for env validation, substitution, and mutation helpers.
- **Risks:** Declares many functions that may be disabled in this adapted `.c`; potential unresolved symbols if misconfigured.
- **Study notes:** `sc_arg_max()` is shared bound used by validation logic in full implementation.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/errno-util.h`
- **Purpose:** Negative-errno handling patterns and errno-classification predicates.
- **Important symbols/config:** `RET_NERRNO`, `RET_GATHER`, `negative_errno`, `errno_or_else`, `ERRNO_IS_*` families (transient, not-supported, ioctl-not-supported, privilege, etc.), `PROTECT_ERRNO`.
- **Dependencies:** `assert-util.h`, `macro.h`.
- **Integration role:** Normalizes syscall error style throughout codebase (negative errno returns).
- **Risks:** Macros may evaluate args multiple times (`STRERROR_OR_EOF` note); callers need side-effect-safe usage.
- **Study notes:** Classification helpers are heavily reused for fallback decisions (e.g., chattr, fd logic).

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/escape.c`
- **Purpose:** C-style escaping/unescaping primitives.
- **Important symbols/config:** active: `cescape_char`, `cescape_length`, `cunescape_one`; extensive additional escape helpers are disabled via `NM_IGNORED`.
- **Dependencies:** hex/octal decode helpers, utf8 validation for `\U` code points.
- **Integration role:** Low-level token/string parser support for modules like `extract-word`.
- **Risks:** `cunescape_one` has strict length/sequence checks; caller flags decide whether NUL escapes are allowed.
- **Study notes:** `*eight_bit` output controls whether result is literal byte vs UTF-8 encoded scalar in higher layers.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/escape.h`
- **Purpose:** Escape/unescape API and shell-quoting character-set definitions.
- **Important symbols/config:** `SHELL_NEED_ESCAPE`, `SHELL_NEED_QUOTES`, `UnescapeFlags`, `ShellEscapeFlags`, `XEscapeFlags`, function declarations.
- **Dependencies:** `string-util.h`, basic integer/types headers.
- **Integration role:** Common contract for text escaping across config parsing and command rendering.
- **Risks:** Header exposes functions that may be excluded from compiled `.c` in this adaptation.
- **Study notes:** Different shell modes (`SHELL_ESCAPE_POSIX`) imply different quoting semantics.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/ether-addr-util.c`
- **Purpose:** Hardware/MAC/IP-like address parsing, formatting, comparison, hashing.
- **Important symbols/config:** `parse_hw_addr_full`, `parse_ether_addr`, `hw_addr_to_string_full`, `ether_addr_to_string`, hash ops definitions, `ether_addr_mark_random`.
- **Dependencies:** `in_addr` parsing helpers, siphash wrappers, hex helpers, constants like `ETH_ALEN`/`INFINIBAND_ALEN`.
- **Integration role:** Shared representation and conversions for network identity handling.
- **Risks:** Accepts multiple textual formats and optional inferred lengths; caller must pass correct `expected_len` policy.
- **Study notes:** `expected_len==0` enables mixed acceptance (IPv4/IPv6/Ethernet/InfiniBand), which is convenient but broad.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/ether-addr-util.h`
- **Purpose:** Address data structure and API declarations/macros for hardware address operations.
- **Important symbols/config:** `struct hw_addr_data`, `HW_ADDR_MAX_SIZE`, parse/format helpers, null/broadcast/multicast/local predicates, hash ops externs.
- **Dependencies:** networking headers, hash/in-addr/memory utilities.
- **Integration role:** Canonical type + helper layer used by networking components.
- **Risks:** Union-based interpretation requires callers to track `.length` correctly.
- **Study notes:** `hw_addr_is_null` treats either zero length or all-zero bytes as null-like.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/extract-word.c`
- **Purpose:** Token extraction parser with quote/escape/separator controls.
- **Important symbols/config:** `extract_first_word` supports many `ExtractFlags`; warning/multi-word helpers are currently disabled.
- **Dependencies:** `cunescape_one`, UTF-8 encoder, greedy realloc/string helpers.
- **Integration role:** Core parser for config-like list/argument syntaxes.
- **Risks:** Flag combinations are subtle (`EXTRACT_UNQUOTE`, `EXTRACT_CUNESCAPE`, separator coalescing/retention); malformed quoting returns `-EINVAL` unless relaxed.
- **Study notes:** Function mutates input pointer semantics (`*p=NULL` at end); callers must account for this iterator style.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/extract-word.h`
- **Purpose:** Extract-word flags and API declarations.
- **Important symbols/config:** `ExtractFlags` enum, `extract_first_word`, `extract_many_words` sentinel macro.
- **Dependencies:** `macro.h`.
- **Integration role:** Declares parser behavior knobs used across configuration parsers.
- **Risks:** Some declared helpers may be disabled in this build variant.
- **Study notes:** Default mode still strips escaped backslashes unless retention flags are set.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/fd-util.c`
- **Purpose:** File-descriptor lifecycle helpers (close safety, cloexec/nonblock toggles, reopen logic, fd-path resolution, ancillary-data cleanup).
- **Important symbols/config:** active: `close_nointr`, `safe_close*`, `fclose_nointr`, `fd_nonblock`, `fd_cloexec`, `cmsg_close_all`, `fdname_is_valid`, `fd_get_path`, `fd_move_above_stdio`, `fd_reopen*`, `proc_fd_enoent_errno`; many advanced routines are disabled.
- **Dependencies:** wide system headers + many utility modules (`fs-util`, `path-util`, `parse-util`, logging).
- **Integration role:** Foundational FD hygiene layer used by higher-level process/socket/filesystem code.
- **Risks:** Best-effort helpers intentionally suppress errors in some paths (`fd_move_above_stdio`); `/proc/self/fd` dependency handled but still environment-sensitive.
- **Study notes:** `fd_reopen_condition` is key pattern for converting `O_PATH` fds lazily and safely.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/fd-util.h`
- **Purpose:** FD utility API, cleanup macros, and path-format helpers.
- **Important symbols/config:** cleanup attributes (`_cleanup_close_` etc.), pointer/fd conversion macros, `TAKE_FD`, `close_and_replace`, `/proc` path format macros, declaration set for fd utilities.
- **Dependencies:** socket/stdio/dirent headers + macro/memory helpers.
- **Integration role:** Shared interface layer for FD operations and RAII-like cleanup semantics in C.
- **Risks:** Header exposes more functions than active `.c` subset in this adaptation; consumers must align with build-time exclusions.
- **Study notes:** `safe_close_above_stdio()` and `fd_move_above_stdio()` together encode the project’s stdio-safety convention.

