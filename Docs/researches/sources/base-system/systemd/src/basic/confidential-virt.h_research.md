# Research: sources/base-system/systemd/src/basic/confidential-virt.h

Source group: `group-008580-7cd6c583312f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/basic/chattr-util.c`
- **Purpose:** Safe wrapper layer around Linux file attribute ioctls (`FS_IOC_GETFLAGS/SETFLAGS`, `FS_IOC_FSGETXATTR/FSSETXATTR`) plus project-ID helpers.
- **Important symbols/config:** `chattr_full()`, `read_attr_fd/at()`, `read_fs_xattr_fd()`, `set_proj_id()`, `set_proj_id_recursive()`, `inode_type_can_chattr()`, flags `CHATTR_FALLBACK_BITWISE` and `CHATTR_WARN_UNSUPPORTED_FLAGS`.
- **Dependencies:** `xopenat`, `fd_reopen_condition`, `recurse_dir_at`, `BIT_FOREACH`, `ERRNO_IS_IOCTL_NOT_SUPPORTED`, logging helpers.
- **Integration role:** Used by higher-level code (e.g., EFI var handling, tmpfiles-like tooling) to set immutable/NOCOW/etc. reliably and to apply filesystem project IDs recursively.
- **Risks:** ioctl number collisions on non-regular nodes are mitigated by explicit inode-type checks; filesystems may silently ignore flags (re-read verification handles this); fallback per-bit mode can partially apply attributes and return `-ENOANO`/unsupported errors.
- **Study notes:** Return semantics matter: `0` unchanged/success no-op, `1` changed, `<0` failure; fallback path is intentionally tolerant of unsupported bits.

### `sources/base-system/systemd/src/basic/chattr-util.h`
- **Purpose:** Public API/flag surface for file-attribute operations.
- **Important symbols/config:** `CHATTR_EARLY_FL`, `CHATTR_ALL_FL`, `CHATTR_SECRET_FLAGS`, `ChattrApplyFlags`, inline `chattr_at/fd/path/secret`.
- **Dependencies:** `<linux/fs.h>` constants and `chattr_full()` implementation.
- **Integration role:** Centralizes which FS flags systemd treats as supported/meaningful and exposes convenience wrappers.
- **Risks:** `CHATTR_ALL_FL`/`CHATTR_EARLY_FL` are policy snapshots; filesystem support differs, so callers should use fallback/warn flags when appropriate.
- **Study notes:** `chattr_secret()` always enables bitwise fallback, signaling design intent for best-effort hardening.

### `sources/base-system/systemd/src/basic/cleanup-util.h`
- **Purpose:** Macro utilities for ownership transfer, trivial refcount boilerplate, and defer-like cleanup patterns.
- **Important symbols/config:** `free_and_replace_full`, `unref_and_replace_new_ref`, `DEFINE_TRIVIAL_{REF,UNREF}_FUNC*`, `DEFER_VOID_CALL`.
- **Dependencies:** foundational assert/cleanup headers.
- **Integration role:** Reused broadly to reduce lifetime-management boilerplate and enforce consistent refcount behavior.
- **Risks:** Macro-heavy API can hide side effects; requires conventional `n_ref` field layout for trivial ref/unref helpers.
- **Study notes:** `DEFER_VOID_CALL` is a minimal “defer” with no closure arguments, good for scope-exit actions.

### `sources/base-system/systemd/src/basic/compress.c`
- **Purpose:** Unified compression/decompression subsystem for blob, stream, and push-based workflows across XZ/LZ4/ZSTD/GZIP/BZIP2.
- **Important symbols/config:** `Compression` tables/string lookup, `compress_blob*`, `decompress_blob*`, `decompress_startswith*`, `compress_stream()`, `decompress_stream()`, `compressor_new/start/finish/free`, `decompressor_detect/push`, `COMPRESS_PIPE_BUFFER_SIZE`, magic detection.
- **Dependencies:** optional codec libs via runtime `dlopen` (`dlfcn-util`), `greedy_realloc`, `loop_write`, sparse write helpers, logging.
- **Integration role:** Shared low-level primitive for journals/coredumps/import paths and any fd-to-fd data pipelines.
- **Risks:** many codec-specific edge cases (size limits, partial frame behavior, older LZ4 behavior, unknown frame content sizes, corrupted-stream handling); runtime availability depends on build flags and shared libs.
- **Study notes:** Design favors capability probing at runtime and robust errno mapping; sparse output optimization is guarded by regular-file + no-`O_APPEND` checks.

### `sources/base-system/systemd/src/basic/compress.h`
- **Purpose:** Public API for compression type enum, lookup helpers, streaming contexts, blob/stream operations.
- **Important symbols/config:** `Compression` enum, `COMPRESSION_MAGIC_BYTES_MAX`, `COMPRESS_PIPE_BUFFER_SIZE`, compressor/decompressor APIs, `dlopen_*` declarations.
- **Dependencies:** `basic-forward.h` + implementation in `compress.c`.
- **Integration role:** Contract consumed by callers needing codec-agnostic operations.
- **Risks:** Consumers must handle `-EOPNOTSUPP`/`-EPROTONOSUPPORT` when codec unavailable.
- **Study notes:** `compression_from_string_harder()` preserves historical compatibility with uppercase tokens.

### `sources/base-system/systemd/src/basic/conf-files.c`
- **Purpose:** Discover, validate, mask-filter, prioritize, and optionally read configuration files across directory cascades.
- **Important symbols/config:** `ConfFile` lifecycle, `prepare_dirs()`, `conf_file_chase_and_verify()`, `conf_files_list_impl()`, list variants (`*_strv`, `*_full`, `*_at`, `*_nulstr`), `conf_files_list_with_replacement()`, `conf_file_read()`.
- **Dependencies:** path chasing/open helpers, hashmap/set, dir iteration helpers, stat validation, string/strv utils, logging.
- **Integration role:** Core infra for systemd-style config precedence (`/etc` over `/run` over `/usr...`) and masking semantics (`/dev/null`, empty files).
- **Risks:** many behavior switches via `ConfFilesFlags`; misuse can change masking/type-validation outcomes; symlink chasing policy is security-sensitive.
- **Study notes:** Returns deterministic sorted outputs by basename key and keeps rich metadata in `ConfFile` for advanced callers.

### `sources/base-system/systemd/src/basic/conf-files.h`
- **Purpose:** API and flags for config file discovery and parsing.
- **Important symbols/config:** `ConfFilesFlags`, `ConfFile` struct fields (`filename`, `result`, `original_path`, `resolved_path`, `fd`, `st`), list/read function families, `parse_line_t`.
- **Dependencies:** `sys/stat.h`, basic forward declarations.
- **Integration role:** Shared interface for units/components loading flat config or drop-in sets.
- **Risks:** Callers must choose flags carefully (`REGULAR`, `DIRECTORY`, executable checks, masking filters, root prefix handling).
- **Study notes:** `_full` variants expose `ConfFile` metadata; non-full variants return normalized path strings only.

### `sources/base-system/systemd/src/basic/confidential-virt.c`
- **Purpose:** Detect confidential virtualization technology at runtime per architecture.
- **Important symbols/config:** `detect_confidential_virtualization()`, x86 CPUID/MSR paths for SEV/SEV-ES/SEV-SNP/TDX (+ Hyper-V fallback), s390x protvirt sysfs probe, aarch64 CCA probe, thread-local cache.
- **Dependencies:** arch-specific CPU/sysfs interfaces, string-table helpers, logging, UTF-8 guard for CPUID signatures.
- **Integration role:** Feeds higher-level policy/behavior differences under confidential VMs.
- **Risks:** platform-specific probes can fail or be masked by cloud hypervisors; code intentionally degrades to `NONE`.
- **Study notes:** Caching avoids repeated expensive probes; Hyper-V fallback is key for cloud environments hiding native leaves.

### `sources/base-system/systemd/src/basic/confidential-virt.h`
- **Purpose:** Enum/API contract for confidential virtualization detection and string conversion.
- **Important symbols/config:** `ConfidentialVirtualization` enum including `_ERRNO_MAX` guard, `detect_confidential_virtualization()`, lookup declaration.
- **Dependencies:** includes fundamental header for shared constants/types.
- **Integration role:** Canonical type used by consumers checking CVM mode.
- **Risks:** enum doubles as negative errno carrier in some paths, so callers should handle `<0` robustly.
- **Study notes:** Keeps explicit `NONE` and multiple graded AMD modes (SEV vs SEV-ES vs SNP).

### `sources/base-system/systemd/src/basic/constants.h`
- **Purpose:** Central constants for default timeouts, limits, config path cascades, and fixed varlink/socket paths.
- **Important symbols/config:** `DEFAULT_*_USEC`, `CONF_PATHS*` macros, `DEFAULT_RLIMIT_MEMLOCK`, varlink path macros, `KERNEL_BASELINE_VERSION`.
- **Dependencies:** `time-util.h`.
- **Integration role:** Shared tuning defaults and canonical path constants across subsystems.
- **Risks:** Macro-level defaults have broad behavioral impact; changes are effectively ABI/policy shifts.
- **Study notes:** `CONF_PATHS_NULSTR` directly pairs with `conf_files_list_nulstr()` flow.

### `sources/base-system/systemd/src/basic/device-nodes.c`
- **Purpose:** Helpers for device node name encoding and semantic equality checks between device node paths.
- **Important symbols/config:** `allow_listed_char_for_devnode()`, `encode_devnode_name()`, `devnode_same()`.
- **Dependencies:** UTF-8 helpers, path validation, stat verification for device nodes.
- **Integration role:** Normalizes/sanitizes names and compares underlying `st_rdev` + type rather than path text.
- **Risks:** Encoding buffer sizing must account for worst-case `\xNN`; invalid paths or non-device inodes return errors.
- **Study notes:** UTF-8 multibyte sequences are preserved; disallowed bytes are escaped.

### `sources/base-system/systemd/src/basic/device-nodes.h`
- **Purpose:** Public declarations for device-node helper functions.
- **Important symbols/config:** prototypes for encoding/allowlist/sameness checks.
- **Dependencies:** basic forward types.
- **Integration role:** Shared interface for components handling device names/paths.
- **Risks:** None beyond caller-side input/path validation responsibilities.
- **Study notes:** Minimal header; logic lives entirely in `.c`.

### `sources/base-system/systemd/src/basic/devnum-util.c`
- **Purpose:** Parse/format device numbers and map between `dev_t` and canonical device paths.
- **Important symbols/config:** `parse_devnum()`, `device_path_make_major_minor()`, `device_path_make_inaccessible()`, `device_path_make_canonical()`, `device_path_parse_major_minor()`, `format_devnum()`.
- **Dependencies:** `sysmacros`, path/chase helpers, parse/string utils.
- **Integration role:** Bridges textual/device-path representations with kernel device identifiers.
- **Risks:** range checks enforce Linux major/minor constraints; canonical path chase may fail due to fs state.
- **Study notes:** Special zero-devnum handling maps to synthetic inaccessible device nodes.

### `sources/base-system/systemd/src/basic/devnum-util.h`
- **Purpose:** API and macros for device-number validation, formatting, and conversion.
- **Important symbols/config:** `DEVNUM_{MAJOR,MINOR}_MAX`, `DEVICE_{MAJOR,MINOR}_VALID`, `DEVNUM_STR_MAX`, `FORMAT_DEVNUM`, pointer-cast helpers.
- **Dependencies:** `<sys/sysmacros.h>`.
- **Integration role:** Shared compile-time/runtime validation policy for dev numbers.
- **Risks:** macros rely on GNU statement-expression style and type behavior.
- **Study notes:** Explicitly documents glibc vs kernel major/minor-width mismatch.

### `sources/base-system/systemd/src/basic/dirent-util.c`
- **Purpose:** Reliable dirent handling, especially filling missing `d_type` and filtered iteration.
- **Important symbols/config:** `dirent_ensure_type()`, `dirent_is_file*()`, `readdir_ensure_type()`, `readdir_no_dot()`.
- **Dependencies:** `xstatx_full`, path/stat helpers, hidden/backup filters.
- **Integration role:** Used by directory-scanning code that needs robust type info across filesystems.
- **Risks:** races with disappearing entries handled by retry/skip on `-ENOENT`; non-`ENOENT` propagates via `errno`.
- **Study notes:** Uses `STATX_TYPE` query to avoid full stat overhead where possible.

### `sources/base-system/systemd/src/basic/dirent-util.h`
- **Purpose:** Declarations and iteration macros for dirent operations.
- **Important symbols/config:** `FOREACH_DIRENT*` macros, `DIRENT_SIZE_MAX`, ABI asserts for `dirent`/`dirent64` compatibility, in-buffer iteration helper.
- **Dependencies:** `<dirent.h>`, path helpers.
- **Integration role:** Standardizes directory iteration patterns and assumptions across codebase.
- **Risks:** compile-time assumptions depend on `_FILE_OFFSET_BITS==64`.
- **Study notes:** macros embed hidden/backup filtering behavior (`FOREACH_DIRENT`).

### `sources/base-system/systemd/src/basic/dlfcn-util.c`
- **Purpose:** Safe/consistent runtime shared-library loading and symbol resolution with logging.
- **Important symbols/config:** `dlopen_safe()`, `dlopen_verbose()`, `dlopen_many_sym_or_warn_sentinel()`, `dlsym_many_or_warn_sentinel()`, `block_dlopen()`, `safe_dlclose()`.
- **Dependencies:** libc `dlopen/dlsym/dlclose`, errno/log helpers.
- **Integration role:** Foundation for optional codec/features loading (e.g., `compress.c`).
- **Risks:** `block_dlopen()` only affects callers using this wrapper; error handling normalizes but still depends on loader behavior.
- **Study notes:** Uses `RTLD_NOW|RTLD_NODELETE` by policy; `RTLD_NOLOAD` when blocked allows already-loaded libs only.

### `sources/base-system/systemd/src/basic/dlfcn-util.h`
- **Purpose:** API/macros for dynamic symbol loading.
- **Important symbols/config:** `DLSYM_PROTOTYPE`, `DLSYM_ARG`, `DLSYM_OPTIONAL`, `dlopen_many_sym_or_warn` wrappers.
- **Dependencies:** `<dlfcn.h>`.
- **Integration role:** Strongly-typed callsite helpers reduce repetitive symbol-string mapping.
- **Risks:** macro type-checking is compile-time only; runtime symbol mismatches still possible.
- **Study notes:** `DLSYM_OPTIONAL` preserves prior pointer value on missing symbol.

### `sources/base-system/systemd/src/basic/dns-def.h`
- **Purpose:** DNS hostname/label size constants.
- **Important symbols/config:** `DNS_LABEL_MAX`, `DNS_LABEL_ESCAPED_MAX`, `DNS_HOSTNAME_MAX`, `DNS_WIRE_FORMAT_HOSTNAME_MAX`, `DNS_N_LABELS_MAX`.
- **Dependencies:** none besides basic forward.
- **Integration role:** Shared limits for parser/serializer validation.
- **Risks:** Any mismatch with protocol assumptions would have broad validation impact.
- **Study notes:** Distinguishes text form limits vs wire-format limit.

### `sources/base-system/systemd/src/basic/efivars.c`
- **Purpose:** EFI variable read/write utilities, EFI boot detection, secure-boot mode detection.
- **Important symbols/config:** `efi_get_variable*`, `efi_set_variable*`, `is_efi_boot()`, `is_efi_secure_boot()`, `efi_get_secure_boot_mode()`, retry constants for efivarfs EINTR/rate-limit behavior.
- **Dependencies:** efivarfs path conventions, UTF-16 conversion helpers, chattr helpers for immutable flag handling, container detection, time/log utilities.
- **Integration role:** Core firmware-state integration for boot/security related components.
- **Risks:** firmware/kernel quirks handled with retries and special ENOENT mapping for uncommitted vars; writes temporarily clear immutable flag and attempt restoration; behavior gated by `ENABLE_EFI`.
- **Study notes:** defensive size caps and trailing NUL padding (3 bytes) for safe UTF-16 handling are notable.

### `sources/base-system/systemd/src/basic/efivars.h`
- **Purpose:** EFI variable constants/macros and public API, with non-EFI stubs.
- **Important symbols/config:** vendor GUID constants/macros, `EFI_*_VARIABLE_STR` helpers, attribute bits, `EFIVAR_PATH/CACHE_PATH`, `#if ENABLE_EFI` function declarations/stubs.
- **Dependencies:** `sd-id128`, fundamental efivars types (including `SecureBootMode` decode ecosystem).
- **Integration role:** Central naming/identifier source for EFI interactions.
- **Risks:** callsites must handle `-EOPNOTSUPP` when EFI disabled.
- **Study notes:** efivarfs filename convention (`<Var>-<uuid>`) is Linux API detail, not raw EFI format.

### `sources/base-system/systemd/src/basic/env-file.c`
- **Purpose:** Parse, merge, and write shell-like environment files with quoting/escaping rules and UTF-8 checks.
- **Important symbols/config:** `parse_env_file_internal()` state machine, `parse_env_file*`, `load_env_file*`, `merge_env_file()`, `write_env_file()`, `write_vconsole_conf()`, escaping helpers.
- **Dependencies:** file IO helpers, env substitution (`replace_env`), label/tmpfile atomic write helpers, UTF-8/string/strv utilities.
- **Integration role:** Used for reading config env fragments and writing persistent env-style config files safely.
- **Risks:** parser behavior around comment-line trailing backslash changed (explicit log note); merge mode enables extended variable expansion semantics.
- **Study notes:** write path uses temp file + replace + optional labeling for robustness.

### `sources/base-system/systemd/src/basic/env-file.h`
- **Purpose:** Public API for env-file parsing/loading/writing.
- **Important symbols/config:** sentinel macro wrappers, `WriteEnvFileFlags` (`WRITE_ENV_FILE_LABEL`), function declarations.
- **Dependencies:** basic forward types.
- **Integration role:** Standard entry points for consumers needing env-file parsing or generation.
- **Risks:** varargs sentinel APIs require strict call discipline.
- **Study notes:** separates parse APIs from load/merge APIs (different semantics).

### `sources/base-system/systemd/src/basic/env-util.c`
- **Purpose:** Environment-variable validation, transformation, merging, substitution, and getenv/setenv helper utilities.
- **Important symbols/config:** validators (`env_name/value/assignment_is_valid`), `replace_env_full()` state machine (+ braces/braceless/extended modes), strv env mutation helpers, `replace_env_argv()`, `getenv_*`/`setenv*` helpers.
- **Dependencies:** parsing/extract-word, strv/string/path/process/log/syslog helpers, UTF-8 checks.
- **Integration role:** Cross-cutting environment handling backbone for command execution/config expansion.
- **Risks:** subtle matching semantics (`env_match`) and duplicate-resolution behavior can affect overrides; ARG_MAX-based checks enforce strict limits.
- **Study notes:** substitution tracks unset/invalid vars optionally, useful for diagnostics.

### `sources/base-system/systemd/src/basic/env-util.h`
- **Purpose:** Public declarations/macros for environment utilities.
- **Important symbols/config:** `ENVIRONMENT_ASSIGNMENTS_MAX`, `ReplaceEnvFlags`, strv env manipulation APIs, replacement/getenv/setenv helpers.
- **Dependencies:** basic forward types.
- **Integration role:** Shared contract for environment processing across subsystems.
- **Risks:** many in-place mutators; callers must understand ownership/consumption (`*_consume`) semantics.
- **Study notes:** macro wrappers add sentinel terminators automatically for variadic helpers.

### `sources/base-system/systemd/src/basic/errno-list.c`
- **Purpose:** Map errno names to values and values to names (with libc or generated fallback).
- **Important symbols/config:** `errno_from_name()`, `errno_name_no_fallback()`, `errno_name()`, generated include `errno-from-name.inc` and optional `errno-to-name.inc`.
- **Dependencies:** gperf-generated lookup, glibc `strerrorname_np` when available.
- **Integration role:** Enables parsing/logging errno names consistently across platforms.
- **Risks:** generated tables must stay in sync with platform errno set.
- **Study notes:** `errno_name()` always returns printable output (falls back to number string).

### `sources/base-system/systemd/src/basic/errno-list.h`
- **Purpose:** API for errno name/value mapping and validation helpers.
- **Important symbols/config:** `errno_is_valid()`, `ERRNO_NAME_BUF_LEN`, `ERRNO_NAME()` macro.
- **Dependencies:** basic-forward constants (`ERRNO_MAX`, etc.).
- **Integration role:** common header for human-readable errno reporting.
- **Risks:** callers should still normalize sign conventions (`-errno` vs `errno`).
- **Study notes:** `errno_name_no_fallback()` may return `NULL`; `errno_name()` is safer for output.

### `sources/base-system/systemd/src/basic/errno-to-name.awk`
- **Purpose:** Generator script to emit C table mapping errno numbers to symbolic names.
- **Important symbols/config:** excludes aliases (`EDEADLOCK`, `EWOULDBLOCK`, `ENOTSUP`) to avoid duplicate/ambiguous entries.
- **Dependencies:** awk input from errno definitions.
- **Integration role:** build-time artifact producer for non-glibc fallback path in `errno-list.c`.
- **Risks:** depends on input format and macro availability in generation pipeline.
- **Study notes:** simple one-pass emitter with BEGIN/END framing.

### `sources/base-system/systemd/src/basic/errno-util.c`
- **Purpose:** Small errno utility: stringify error or report EOF message for `0`.
- **Important symbols/config:** `strerror_or_eof()`.
- **Dependencies:** `errno-util.h`, `strerror_r`, `ABS`.
- **Integration role:** Convenience for code paths where `0` means unexpected EOF, not success.
- **Risks:** none significant; behavior is intentionally narrow.
- **Study notes:** preserves regular strerror behavior for nonzero codes, including negative inputs via `ABS`.

