# Research: sources/base-system/systemd/src/basic/capability-to-name.awk

Source group: `group-008579-47170452dcd1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/basic/MurmurHash2.c`
- **Purpose**: Public-domain MurmurHash2 (32-bit) implementation for non-cryptographic hashing.
- **Key symbols/config**: `MurmurHash2(const void *key, int len, uint32_t seed)`, constants `m=0x5bd1e995`, `r=24`; tail-byte `switch` with fallthrough; final avalanche mix.
- **Dependencies/integration**: Uses `MurmurHash2.h`; likely consumed by hash tables or lightweight fingerprinting in `basic/`.
- **Risks/study notes**: Assumes unaligned 4-byte reads and `sizeof(int)==4`; endian-dependent output; not incremental/streaming; unsuitable for security use.

### `sources/base-system/systemd/src/basic/MurmurHash2.h`
- **Purpose**: Header exposing MurmurHash2 API with portability typedefs.
- **Key symbols/config**: `uint32_t MurmurHash2(...)`; MSVC-specific `uint{8,32,64}_t` typedef fallback.
- **Dependencies/integration**: Includes `<stdint.h>` on non-MSVC; used by callers needing stable 32-bit hash output.
- **Risks/study notes**: Mirrors algorithm limitations from `.c`; cross-platform behavior depends on compiler/data model assumptions.

### `sources/base-system/systemd/src/basic/af-list.c`
- **Purpose**: Address-family name/id conversion utilities.
- **Key symbols/config**: `af_to_name`, `af_to_name_short`, `af_from_name`, `af_max`, `af_to_ipv4_ipv6`, `af_from_ipv4_ipv6`; generated includes `af-from-name.inc`, `af-to-name.inc`.
- **Dependencies/integration**: Uses gperf-generated lookup (`lookup_af`), `string-util.h` helpers (`startswith`, `streq_ptr`), socket AF constants.
- **Risks/study notes**: Relies on generated tables being current with kernel/libc AF values; `af_to_name_short` asserts `"AF_"` prefix invariants.

### `sources/base-system/systemd/src/basic/af-list.h`
- **Purpose**: Public API for AF conversion helpers.
- **Key symbols/config**: Declares AF conversion functions with `_const_`/`_pure_` annotations.
- **Dependencies/integration**: Includes `basic-forward.h`; used broadly by networking-related code paths.
- **Risks/study notes**: ABI is straightforward; correctness depends on backing generated data.

### `sources/base-system/systemd/src/basic/af-to-name.awk`
- **Purpose**: Codegen for `af_names[]` mapping AF numeric constants to string names.
- **Key symbols/config**: Emits designated initializer table; excludes `AF_FILE`, `AF_ROUTE`, `AF_LOCAL`.
- **Dependencies/integration**: Build-time AWK pipeline feeds `af-to-name.inc`.
- **Risks/study notes**: Filtering rules encode policy (synonym suppression); input format/order must match expected source list.

### `sources/base-system/systemd/src/basic/alloc-util.c`
- **Purpose**: Core allocation helpers (duplication, growth, zeroing, bulk free).
- **Key symbols/config**: `memdup`, `memdup_suffix0`, `malloc_sizeof_safe`, `expand_to_usable`, `realloc0`, `greedy_realloc*`, `free_many`.
- **Dependencies/integration**: Uses `malloc_usable_size`, `MALLOC_SIZEOF_SAFE` contract, `memory-util` helpers, overflow guards.
- **Risks/study notes**: `malloc_usable_size` semantics are allocator-specific; `greedy_realloc` growth strategy trades memory for fewer reallocs; careful overflow handling is a major design theme.

### `sources/base-system/systemd/src/basic/alloc-util.h`
- **Purpose**: Allocation macro/toolbox for heap/stack buffers and safe multiplication.
- **Key symbols/config**: `new/new0/newa/newdup`, `alloca_safe` with `ALLOCA_MAX`, `MALLOC_SIZEOF_SAFE`, `GREEDY_REALLOC*`, cleanup helpers (`_cleanup_free_`).
- **Dependencies/integration**: Pulls `memory-util.h`, sanitizer hooks (`msan_unpoison`), compiler attributes (`_alloc_`, `_returns_nonnull_`).
- **Risks/study notes**: Heavy macro usage improves ergonomics but can hide control flow; stack-allocation macros require strict size discipline.

### `sources/base-system/systemd/src/basic/ansi-color.c`
- **Purpose**: Runtime ANSI color/underline mode detection and validation.
- **Key symbols/config**: cache vars `cached_color_mode`, `cached_underline_enabled`; `get_color_mode`, `parse_systemd_colors`, `underline_enabled`, `looks_like_ansi_color_code`.
- **Dependencies/integration**: Reads env (`SYSTEMD_COLORS`, `NO_COLOR`, `COLORTERM`, `TERM`), TTY checks via `terminal-util`/`process-util`; string-table mapping.
- **Risks/study notes**: Global caches are process-local and mutable (reset API exists); logic intentionally avoids logging recursion.

### `sources/base-system/systemd/src/basic/ansi-color.h`
- **Purpose**: Color mode enum, ANSI escape constants, and inline style-selection helpers.
- **Key symbols/config**: `ColorMode` including fixed/auto/true; many `ANSI_*` constants; `DEFINE_ANSI_FUNC*` macros for mode-aware emission.
- **Dependencies/integration**: Uses `get_color_mode()`/`underline_enabled()` at call sites to gate styling.
- **Risks/study notes**: Escape strings are centralized (good consistency); fallback sequencing for 256-color mode is intentional compatibility behavior.

### `sources/base-system/systemd/src/basic/architecture.c`
- **Purpose**: Normalize `uname().machine` to internal `Architecture` enum.
- **Key symbols/config**: `uname_architecture()` with compile-time arch-specific mapping tables and runtime cache; `architecture_table[]` + string lookup.
- **Dependencies/integration**: Depends on compile-target guards plus `uname`; used where canonical architecture identity is needed.
- **Risks/study notes**: `assert_not_reached()` if uname string is unexpected for compiled arch mapping; mapping maintenance is critical when new kernels/architectures appear.

### `sources/base-system/systemd/src/basic/architecture.h`
- **Purpose**: Architecture enum + compile-time native tuple and secondary-arch macros.
- **Key symbols/config**: `Architecture` enum, `native_architecture()`, `LIB_ARCH_TUPLE`, optional `ARCHITECTURE_SECONDARY`, `STACK_GROWS_UP`.
- **Dependencies/integration**: Compile-time feature matrix across many CPU families/endianness/ABI variants.
- **Risks/study notes**: Contains deliberate `#error` placeholders for unsupported tuple cases; correctness directly affects library path resolution.

### `sources/base-system/systemd/src/basic/argv-util.c`
- **Purpose**: Track invocation args, detect invocation context, and rename process title/argv.
- **Key symbols/config**: globals `saved_argc/saved_argv`; `save_argc_argv`, `invoked_as`, `invoked_by_systemd`, `argv_looks_like_help`, `rename_process_full`.
- **Dependencies/integration**: Uses `prctl(PR_SET_NAME/PR_SET_MM_*)`, `mmap`, capability checks (`CAP_SYS_RESOURCE`), glibc invocation globals.
- **Risks/study notes**: `PR_SET_MM` path is privilege-sensitive and kernel-behavior-sensitive; partial truncation expected due fixed buffers; designed to mitigate argv spoofing edge cases.

### `sources/base-system/systemd/src/basic/argv-util.h`
- **Purpose**: Header for argv/process-title utilities.
- **Key symbols/config**: Exposes saved argv globals and rename helpers.
- **Dependencies/integration**: Used by binaries that need consistent process naming/help heuristics.
- **Risks/study notes**: Global mutable state requires early, correct `save_argc_argv()` call.

### `sources/base-system/systemd/src/basic/arphrd-to-name.awk`
- **Purpose**: Codegen for ARPHRD id→name switch function.
- **Key symbols/config**: Emits `arphrd_to_name(int id)` with `case ARPHRD_*`; excludes raw `HDLC` token.
- **Dependencies/integration**: Build-time generation of `arphrd-to-name.inc`.
- **Risks/study notes**: Input token normalization matters (`ARPHRD_` prefix assumed).

### `sources/base-system/systemd/src/basic/arphrd-util.c`
- **Purpose**: ARP hardware type parsing and hardware address-length mapping.
- **Key symbols/config**: `arphrd_from_name`, `arphrd_to_hw_addr_len`; gperf lookup include + generated to-name include.
- **Dependencies/integration**: Linux headers (`if_arp`, `if_infiniband`), `in_addr`/`in6_addr` sizes for tunnel types.
- **Risks/study notes**: Length mapping must stay synced with kernel semantics; unknown types return 0 length.

### `sources/base-system/systemd/src/basic/arphrd-util.h`
- **Purpose**: Public ARPHRD helper declarations.
- **Key symbols/config**: to/from-name + `arphrd_to_hw_addr_len`.
- **Dependencies/integration**: Includes `basic-forward.h`; used in network-device parsing paths.
- **Risks/study notes**: Accuracy depends on generated tables and kernel constants.

### `sources/base-system/systemd/src/basic/assert-util.c`
- **Purpose**: Assertion logging helpers with abort behavior integration.
- **Key symbols/config**: `log_assert_failed`, `log_assert_failed_unreachable`, `log_assert_failed_return`; static `log_abort_msg`.
- **Dependencies/integration**: Dispatches through logging subsystem; critical/non-critical assert-return behavior switch.
- **Risks/study notes**: Uses static buffer for abort message; unreachable path message includes emoji, potentially intentional for high visibility.

### `sources/base-system/systemd/src/basic/assert-util.h`
- **Purpose**: Assertion macros integrating logging and return-path control.
- **Key symbols/config**: `assert_log`, `assert_return`, `assert_return_errno`; weak hook `log_get_assert_return_is_critical`.
- **Dependencies/integration**: Extends fundamental assert utilities for `basic/` users.
- **Risks/study notes**: Behavior can shift based on weak-symbol hook at link/runtime; callers must expect debug-only logging for non-fatal asserts.

### `sources/base-system/systemd/src/basic/audit-util.c`
- **Purpose**: Read per-process audit session/loginuid from procfs with pidref safety.
- **Key symbols/config**: `audit_read_field` internal helper; `audit_session_from_pid`, `audit_loginuid_from_pid`.
- **Dependencies/integration**: Uses `PidRef`, procfs helpers, container detection, numeric parsers.
- **Risks/study notes**: Explicitly avoids leaking host audit info into containers (`-ENODATA`); robustly distinguishes missing procfs vs unsupported audit.

### `sources/base-system/systemd/src/basic/audit-util.h`
- **Purpose**: Audit helper API and session validity rule.
- **Key symbols/config**: `AUDIT_SESSION_INVALID`, `audit_session_is_valid()`.
- **Dependencies/integration**: Consumed by login/session attribution code.
- **Risks/study notes**: `id==0` treated invalid by policy.

### `sources/base-system/systemd/src/basic/basic-forward.h`
- **Purpose**: Central forward-declarations and common exported includes/constants for `basic/`.
- **Key symbols/config**: shared typedefs (`usec_t`, `nsec_t`), many struct forward decls, enums/types forward decls, constants (`AT_*`, invalid IDs, infinity markers).
- **Dependencies/integration**: Foundational include to reduce include fan-out and keep inline helpers lightweight.
- **Risks/study notes**: Changes here have broad compile impact; constants must stay aligned with libc/kernel definitions.

### `sources/base-system/systemd/src/basic/bitfield.h`
- **Purpose**: Type-safe-ish bit index/mask macros and iteration helpers.
- **Key symbols/config**: `INDEX_TO_MASK`, `SET_BIT/CLEAR_BIT/BIT_SET`, `BIT_FOREACH`, `BIT_NEXT_SET`.
- **Dependencies/integration**: Relies on macro framework (`UNIQ_T`, `FOREACH_ARGUMENT`, `FLAGS_SET`).
- **Risks/study notes**: Macro-heavy; compile-time asserts catch many misuse cases, but side-effectful arguments still require caution.

### `sources/base-system/systemd/src/basic/btrfs-util.c`
- **Purpose**: Validate and create Btrfs subvolumes, with mkdir fallback.
- **Key symbols/config**: `btrfs_validate_subvolume_name`, `btrfs_subvol_make`, `btrfs_subvol_make_fallback`.
- **Dependencies/integration**: Uses Btrfs ioctl (`BTRFS_IOC_SUBVOL_CREATE`), path extraction, `xopenat`, umask logic.
- **Risks/study notes**: Correctly bounds subvolume names; fallback mode carefully emulates `mkdir` umask behavior; unsupported FS returns graceful fallback path.

### `sources/base-system/systemd/src/basic/btrfs-util.h`
- **Purpose**: Btrfs subvolume API + flag enum.
- **Key symbols/config**: `BtrfsSubvolFlags` values (`RO`, `NODATACOW`) and error-range markers.
- **Dependencies/integration**: Used by higher-level filesystem setup logic.
- **Risks/study notes**: Flags enum doubles as error-carrying type conventions in caller code.

### `sources/base-system/systemd/src/basic/build-path.c`
- **Purpose**: Detect build-tree execution context and prefer matching callout binaries.
- **Key symbols/config**: ELF dynamic parsing (`get_runpath*`), `get_build_exec_dir`, `invoke_callout_binary`, `pin_callout_binary`.
- **Dependencies/integration**: Uses auxv/ELF program headers, `$ORIGIN` runpath heuristics, env override (`<BINARY>_PATH`), executable resolution helpers.
- **Risks/study notes**: ELF introspection is architecture/libc-sensitive (explicit MIPS/RISC-V/musl handling); fallback order affects which binary actually runs.

### `sources/base-system/systemd/src/basic/build-path.h`
- **Purpose**: Declarations for build-dir callout discovery/execution helpers.
- **Key symbols/config**: `get_build_exec_dir`, `invoke_callout_binary`, `pin_callout_binary`.
- **Dependencies/integration**: Used where helper executables should track build-vs-installed context.
- **Risks/study notes**: Semantics depend on runtime ELF metadata and environment override discipline.

### `sources/base-system/systemd/src/basic/build.c`
- **Purpose**: Expose compiled feature matrix and version output formatting.
- **Key symbols/config**: giant `systemd_features` compile-time string; `systemd_features_with_color`; `version()`.
- **Dependencies/integration**: compile-time feature macros (`HAVE_*`, `ENABLE_*`), ANSI helpers, word extraction/string building.
- **Risks/study notes**: Feature list quality depends on build-system defines; parsing this long string must stay resilient (logs warning on split failures).

### `sources/base-system/systemd/src/basic/build.h`
- **Purpose**: Export version/feature string interface.
- **Key symbols/config**: `extern systemd_features`, `version()`.
- **Dependencies/integration**: Used by CLI entry points printing build info.
- **Risks/study notes**: Minimal; ABI stability mainly around `systemd_features` text semantics.

### `sources/base-system/systemd/src/basic/bus-label.c`
- **Purpose**: Escape/unescape labels for D-Bus-object-path-safe components.
- **Key symbols/config**: `bus_label_escape`, `bus_label_unescape_n`; `_` + hex encoding scheme, empty-string special case.
- **Dependencies/integration**: Uses ASCII classification and hex encode/decode helpers.
- **Risks/study notes**: Unescape is tolerant (invalid escapes treated literally), which improves robustness but can preserve malformed input.

### `sources/base-system/systemd/src/basic/bus-label.h`
- **Purpose**: Bus label escaping API.
- **Key symbols/config**: `bus_label_escape`, `bus_label_unescape_n`, inline `bus_label_unescape`.
- **Dependencies/integration**: Shared by D-Bus path construction/parsing code.
- **Risks/study notes**: Caller must free returned strings.

### `sources/base-system/systemd/src/basic/capability-list.c`
- **Purpose**: Capability name/number conversion and mask formatting/parsing helpers.
- **Key symbols/config**: `capability_to_name/string/from_name`, `capability_set_to_string*`, `capability_set_to_strv`, `capability_set_from_string`.
- **Dependencies/integration**: Generated lookup tables, `cap_last_cap()` runtime bound, bitfield/string helpers.
- **Risks/study notes**: Hard cap at `CAP_LIMIT` (62) due `uint64_t` + sentinel design; unknown tokens in parsing are logged and ignored (non-fatal).

### `sources/base-system/systemd/src/basic/capability-list.h`
- **Purpose**: Public API for capability list conversions.
- **Key symbols/config**: `CAPABILITY_TO_STRING_MAX`, conversion functions, set serialization/parsing APIs.
- **Dependencies/integration**: Used by config parsers and diagnostics.
- **Risks/study notes**: Numeric fallback formatting buffer size is intentionally tight and bounded.

### `sources/base-system/systemd/src/basic/capability-to-name.awk`
- **Purpose**: Generate capability id→lowercase-name table.
- **Key symbols/config**: emits `capability_names[]` designated initializers.
- **Dependencies/integration**: Build-time source for `capability-to-name.inc`.
- **Risks/study notes**: Assumes input token naming format compatible with `tolower()` output conventions.

### `sources/base-system/systemd/src/basic/capability-util.c`
- **Purpose**: Runtime Linux capability management (read/apply/drop/enforce/ambient/bounding, pid inspection).
- **Key symbols/config**: `capability_get/apply`, `cap_last_cap`, `capability_ambient_set_apply`, `capability_bounding_set_drop`, `drop_privileges`, `capability_quintet_*`, `pidref_get_capability`.
- **Dependencies/integration**: Heavy `prctl`/`capget`/`capset`/procfs usage; integrates with logging, pidref validation, user/group dropping.
- **Risks/study notes**: Security-critical code path; ordering of effective/permitted/inheritable/bounding changes is subtle and intentional; many fallback paths for kernel/procfs variance.

### `sources/base-system/systemd/src/basic/capability-util.h`
- **Purpose**: Capability model/types/constants and high-level API declarations.
- **Key symbols/config**: `CapabilityQuintet`, `CAP_MASK_UNSET`, `CAP_LIMIT`, helpers (`all_capabilities`, equality/set checks), enforce/mangle APIs.
- **Dependencies/integration**: Exports `<linux/capability.h>` and ties into bitflag utility macros.
- **Risks/study notes**: Sentinel-based design reserves capability bit 63; future kernel cap-count growth would require redesign.

### `sources/base-system/systemd/src/basic/capsule-util.c`
- **Purpose**: Validate capsule names.
- **Key symbols/config**: `capsule_name_is_valid` checks filename validity then validates `"c-" + name` as user/group name.
- **Dependencies/integration**: `filename_is_valid`, `valid_user_group_name`.
- **Risks/study notes**: Returns negative on allocation failure, boolean-ish otherwise; validation policy is coupled to user/group naming constraints.

### `sources/base-system/systemd/src/basic/capsule-util.h`
- **Purpose**: Capsule name validation API.
- **Key symbols/config**: `capsule_name_is_valid`.
- **Dependencies/integration**: Included by cgroup/user-unit parsing logic.
- **Risks/study notes**: Semantics are policy-enforcing, not purely syntactic.

### `sources/base-system/systemd/src/basic/cgroup-util.c`
- **Purpose**: Large cgroup v2 utility layer: path building, process enumeration/kill, parsing unit/slice/session info, attributes/xattrs, controller masks, delegation checks.
- **Key symbols/config**: `cg_is_available`, `cg_get_path`, `cg_kill*`, `cg_pid_get_path*`, `cg_path_get_*`, `cg_escape/unescape`, `cg_mask_*`, table lookups (`cgroup_controller`, managed OOM modes).
- **Dependencies/integration**: Deep integration with `/sys/fs/cgroup`, `/proc`, `PidRef`, xattrs, unit-name/session/user parsing, set/hash utilities.
- **Risks/study notes**: Highly race-prone domain handled with retries/verifications; many security boundary checks (namespace escape, kernel thread skip, delegation attrs); behavior differs across kernels/features (e.g., `cgroup.kill` availability).

### `sources/base-system/systemd/src/basic/cgroup-util.h`
- **Purpose**: Public cgroup utility API and core enums/masks/constants.
- **Key symbols/config**: `CGroupController`, `CGroupMask`, `CGroupFlags`, IO weight/limit constants, managed OOM enums, broad function surface.
- **Dependencies/integration**: Foundational header for service manager/resource-control code.
- **Risks/study notes**: API is extensive; flag/mask correctness is critical to avoid controller misconfiguration or privilege mistakes.

### `sources/base-system/systemd/src/basic/chase.c`
- **Purpose**: Robust path canonicalization/open/stat/access helpers with root-boundary control, symlink policy, safety checks, and optimized shortcuts.
- **Key symbols/config**: `chaseat/chase`, `chase_openat2`, `CHASE_*` handling, unsafe UID-transition checks, `chase_and_*` wrappers.
- **Dependencies/integration**: Uses `openat2`, `xopenat_full`, `statx`, path/file helpers, logging, automount and symlink policies.
- **Risks/study notes**: Security-sensitive path traversal logic; many subtle semantics around `root_fd` vs `dir_fd`, absolute symlinks, `..` clamping, and fallback from `openat2` (ENOSYS/EPERM/EAGAIN).

### `sources/base-system/systemd/src/basic/chase.h`
- **Purpose**: Public interface for chase/canonicalization subsystem.
- **Key symbols/config**: `ChaseFlags`, `CHASE_MAX`, wrappers for open/opendir/stat/access/fopen/unlink and `*_at` variants.
- **Dependencies/integration**: Used across code needing race-aware, policy-aware path resolution.
- **Risks/study notes**: Callers must choose flags carefully (`NOFOLLOW`, `SAFE`, `PARENT`, `MUST_BE_*`) to match security expectations.

