# Research: sources/base-system/util-linux/include/column-list-table.h

Source group: `group-009237-cf122b5d71aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/include/Makemodule.am`
- **Purpose:** Automake manifest exporting util-linux internal headers via `dist_noinst_HEADERS`.
- **Important symbols/config:** Central header inventory; ordering implicitly documents platform/feature surface.
- **Dependencies/integration/risks/study:** Tied to autotools packaging/distribution only (not installed public ABI); drift vs `meson.build` can cause build-system skew.

### `sources/base-system/util-linux/include/all-io.h`
- **Purpose:** “Read/write all” helpers with retry loops for partial I/O and transient errors.
- **Important symbols/config:** `write_all`, `fwrite_all`, `read_all`, `read_all_alloc`, `sendfile_all`; uses `xusleep()` from `c.h`, gated by `HAVE_SENDFILE`.
- **Dependencies/integration/risks/study:** Core low-level utility for robust FD/stream I/O; fixed sleep backoff (`250ms`) and bounded retry patterns can affect latency; `read_all_alloc` realloc path should be reviewed for OOM/error handling in callers.

### `sources/base-system/util-linux/include/audit-arch.h`
- **Purpose:** Compile-time mapping from compiler target macros to Linux audit/seccomp arch constants.
- **Important symbols/config:** `SECCOMP_ARCH_NATIVE`; extensive `#elif` architecture matrix; hard `#error` on unknown target.
- **Dependencies/integration/risks/study:** Used by seccomp filter setup; fragile to new architectures/toolchain macro changes, so portability maintenance is ongoing risk.

### `sources/base-system/util-linux/include/bitops.h`
- **Purpose:** Portable byte-swap/endianness and bit/bitmap helpers.
- **Important symbols/config:** `bswap_*`, `htobe*/le*`, `cpu_to_*`, `setbit/clrbit/isset/isclr`; platform compatibility branches (`BSD`, `APPLE`, glibc headers).
- **Dependencies/integration/risks/study:** Shared by partition/filesystem parsers; macro-heavy arithmetic can double-evaluate arguments if misused; validate host endianness assumptions on non-glibc targets.

### `sources/base-system/util-linux/include/blkdev.h`
- **Purpose:** Block-device ioctl constants and block-device utility API declarations.
- **Important symbols/config:** Linux ioctl fallbacks (`BLK*`, `FIFREEZE/FITHAW`, `CDROM_GET_CAPABILITY`), `DEFAULT_SECTOR_SIZE`, SCSI type enums, `blkdev_*` API.
- **Dependencies/integration/risks/study:** Integrates kernel UAPI with util-linux disk tooling; ioctl ABI/version drift and non-Linux fallbacks are key compatibility risks.

### `sources/base-system/util-linux/include/buffer.h`
- **Purpose:** Generic growable buffer abstraction with optional encoded view and pointer bookmarks.
- **Important symbols/config:** `struct ul_buffer`, `UL_INIT_BUFFER`, `ul_buffer_*` API family.
- **Dependencies/integration/risks/study:** Used by string/formatting pipelines; ownership semantics (`refer_string` vs allocated data) and saved-pointer lifecycle are primary correctness study points.

### `sources/base-system/util-linux/include/c.h`
- **Purpose:** Foundational portability/runtime header for util-linux (types, attributes, helpers, fallbacks, error/warn wrappers).
- **Important symbols/config:** `ARRAY_SIZE`, `min/max`, `container_of`, `err/warn` fallbacks, `xusleep`, `drop_permissions`, `is_privileged_execution`, `THREAD_LOCAL`, many feature-test fallback macros.
- **Dependencies/integration/risks/study:** Included almost everywhere; macro side effects, global behavioral knobs, and fallback semantics can have repository-wide impact; any change requires broad regression testing.

### `sources/base-system/util-linux/include/c_strtod.h`
- **Purpose:** Locale-stable numeric parsing API declaration.
- **Important symbols/config:** `double c_strtod(const char*, char**)`.
- **Dependencies/integration/risks/study:** Likely paired with locale-independent parsing flows; ensure callers distinguish from locale-sensitive `strtod`.

### `sources/base-system/util-linux/include/canonicalize.h`
- **Purpose:** Path canonicalization and device-mapper name canonical helpers.
- **Important symbols/config:** `ul_canonicalize_*`, `ul_absolute_path`, inline `ul_is_relative_path`.
- **Dependencies/integration/risks/study:** Relies on `strutils.h`/`c.h`; path normalization security semantics (restricted vs unrestricted) are critical in privileged codepaths.

### `sources/base-system/util-linux/include/caputils.h`
- **Purpose:** Linux capability helper declarations and ambient-capability constants fallback.
- **Important symbols/config:** `PR_CAP_AMBIENT*` fallbacks, `cap_last_cap`, `cap_permitted_to_ambient`.
- **Dependencies/integration/risks/study:** Linux-specific privilege plumbing; ambient capability misuse can widen process privilege unexpectedly.

### `sources/base-system/util-linux/include/carefulputc.h`
- **Purpose:** Safe-ish output routines for potentially untrusted/control-heavy text (notably tty contexts).
- **Important symbols/config:** `fputs_careful`, `fputs_quoted*`, `fputs_nonblank`; uses `c_isascii`, optional wide-char branch.
- **Dependencies/integration/risks/study:** Integrates locale/wide-char behavior with escaping; mixed byte/wchar handling and width accounting merit fuzz testing for malformed multibyte input.

### `sources/base-system/util-linux/include/cctype.h`
- **Purpose:** C-locale-fixed character classification/case APIs independent of current locale.
- **Important symbols/config:** `c_is*`, `c_to*`, `c_strcasecmp`, ASCII/EBCDIC compile-time guards.
- **Dependencies/integration/risks/study:** Used where locale determinism matters (parsing/options); ensure callers choose these intentionally over `<ctype.h>` to avoid locale surprises.

### `sources/base-system/util-linux/include/closestream.h`
- **Purpose:** Safer stream close/flush helpers and stdout/stderr atexit handling.
- **Important symbols/config:** `close_stream`, `flush_standard_stream`, `close_stdout`, `close_fd`, optional `fsync` fallback.
- **Dependencies/integration/risks/study:** Hooks into error-reporting and i18n (`nls.h`); behavior around `EPIPE/EBADF` is nuanced and may mask certain failures if misunderstood.

### `sources/base-system/util-linux/include/color-names.h`
- **Purpose:** ANSI escape sequence constants + name-to-sequence API.
- **Important symbols/config:** `UL_COLOR_*`, `color_sequence_from_colorname`, `color_get_sequence`.
- **Dependencies/integration/risks/study:** Foundation for color output modules; assumes ANSI-capable terminals unless higher-level checks gate usage.

### `sources/base-system/util-linux/include/colors.h`
- **Purpose:** Runtime color policy/control (`--color`) abstraction.
- **Important symbols/config:** `enum colortmode`, `colors_init/wanted/mode`, `color_*enable/disable`, scheme helpers.
- **Dependencies/integration/risks/study:** Builds on `color-names.h`; global state means thread/reentrancy and temporary on/off toggles should be reviewed in concurrent tools.

### `sources/base-system/util-linux/include/column-list-table.h`
- **Purpose:** Helper to implement `--list-columns` output using libsmartcols.
- **Important symbols/config:** `xcolumn_list_table_new`, `xcolumn_list_table_append_line`, `CLT_COL_*`.
- **Dependencies/integration/risks/study:** Hard-fails via `err()` on allocation/data errors; JSON type mapping has conservative fallbacks (`<string>`) that may obscure type fidelity.

### `sources/base-system/util-linux/include/configs.h`
- **Purpose:** Ordered configuration-file discovery/list iteration API per uapi-group config file spec.
- **Important symbols/config:** `ul_configs_file_list`, `ul_configs_next_filename`, `ul_configs_free_list`.
- **Dependencies/integration/risks/study:** Depends on internal `list.h`; ordering correctness is behavioral contract for config precedence and should be tested carefully.

### `sources/base-system/util-linux/include/coverage.h`
- **Purpose:** Coverage-mode override of `_exit()` to force `__gcov_dump()`.
- **Important symbols/config:** macro redefinition `_exit(x) -> _coverage__exit(x)`.
- **Dependencies/integration/risks/study:** Injected with compiler `-include`; global `_exit` macro substitution can surprise code and must remain coverage-build-only.

### `sources/base-system/util-linux/include/cpuset.h`
- **Purpose:** CPU set compatibility macros and cpulist/cpumask parse/format API.
- **Important symbols/config:** fallback `CPU_*_S`/`CPU_ALLOC*`, `cpuset_ary_isset`, `cpulist_*`, `cpumask_*`.
- **Dependencies/integration/risks/study:** Bridges libc feature gaps; internal assumptions about `cpu_set_t` layout are portability-sensitive.

### `sources/base-system/util-linux/include/crc32.h`
- **Purpose:** CRC32 function declarations, including exclusion-window variant.
- **Important symbols/config:** `ul_crc32`, `ul_crc32_exclude_offset`.
- **Dependencies/integration/risks/study:** Likely used in on-disk metadata verification; exclusion semantics must match caller protocol exactly.

### `sources/base-system/util-linux/include/crc32c.h`
- **Purpose:** CRC32C API declarations.
- **Important symbols/config:** `crc32c`, `ul_crc32c_exclude_offset`.
- **Dependencies/integration/risks/study:** Algorithm choice matters (CRC32 vs CRC32C); verify callers do not mix families.

### `sources/base-system/util-linux/include/crc64.h`
- **Purpose:** CRC64 API declarations (ECMA, WE, incremental update).
- **Important symbols/config:** `ul_crc64_ecma`, `ul_crc64_we`, `ul_update_crc64`.
- **Dependencies/integration/risks/study:** Multiple CRC64 variants increase interoperability risk if wrong polynomial/variant is assumed.

### `sources/base-system/util-linux/include/debug.h`
- **Purpose:** Unified debug-mask framework macros/APIs for libs/tools.
- **Important symbols/config:** mask-definition macros (`UL_DEBUG_*`), init-from-env/string helpers, `ul_debug*` functions, privileged mode no-address flag.
- **Dependencies/integration/risks/study:** Heavy macro metaprogramming; incorrect prefix/mask wiring silently drops logs or leaks internals.

### `sources/base-system/util-linux/include/default_shell.h`
- **Purpose:** Resolve default shell with environment/passwd policy flags.
- **Important symbols/config:** `UL_SHELL_NOENV`, `UL_SHELL_NOPWD`, `ul_default_shell`.
- **Dependencies/integration/risks/study:** Security-sensitive defaults in login/su-like flows; flag behavior should be validated against privilege boundaries.

### `sources/base-system/util-linux/include/encode.h`
- **Purpose:** Encoding conversion API (UTF-16 BE/LE, Latin-1 to UTF-8).
- **Important symbols/config:** `ul_encode_to_utf8`, `UL_ENCODE_*`.
- **Dependencies/integration/risks/study:** Conversion length/error handling is caller-critical for truncation and buffer correctness.

### `sources/base-system/util-linux/include/env.h`
- **Purpose:** Environment sanitization and environment-list staging utilities.
- **Important symbols/config:** `sanitize_env`, `safe_getenv`, `env_list_*`, inline `xsetenv`, `ul_remove_entry`.
- **Dependencies/integration/risks/study:** Central for secure exec contexts; improper sanitization order or overwrite behavior can create privilege escalation vectors.

### `sources/base-system/util-linux/include/exec_shell.h`
- **Purpose:** Declaration for shell-exec helper.
- **Important symbols/config:** `exec_shell(void) __noreturn`.
- **Dependencies/integration/risks/study:** Integration likely with login/session tools; caller must assume no return path.

### `sources/base-system/util-linux/include/exitcodes.h`
- **Purpose:** Shared exit-code ABI constants for wrappers (`mkfs`, `fsck`, etc.).
- **Important symbols/config:** `MKFS_EX_*`, `FSCK_EX_*`, `EXIT_NOTSUPP`.
- **Dependencies/integration/risks/study:** Public behavioral contract; changing values is compatibility-breaking.

### `sources/base-system/util-linux/include/fgetwc_or_err.h`
- **Purpose:** Checked `fgetwc()` wrapper that exits on stream errors.
- **Important symbols/config:** `fgetwc_or_err`.
- **Dependencies/integration/risks/study:** Depends on `nls.h`/`widechar.h`; forces fatal behavior rather than recoverable errors.

### `sources/base-system/util-linux/include/fileeq.h`
- **Purpose:** File equality comparison framework with pluggable method (memcmp/crypto API).
- **Important symbols/config:** `struct ul_fileeq*`, `UL_FILEEQ_INTROSIZ`, `USE_FILEEQ_CRYPTOAPI`, `ul_fileeq*` API.
- **Dependencies/integration/risks/study:** On Linux may use AF_ALG; partial-intro/block strategy implies performance vs certainty tradeoffs that callers must understand.

### `sources/base-system/util-linux/include/fileutils.h`
- **Purpose:** File/FD utility layer (temp files, openat helpers, copying, descriptor management, syscall fallbacks).
- **Important symbols/config:** `xmkstemp`, `fopen_at*`, `dup_fd_cloexec`, `ul_copy_file`, `ul_close_all_fds`, inline fallbacks for `close_range/statx/copy_file_range`.
- **Dependencies/integration/risks/study:** Broadly integrated; syscall fallback paths and TOCTOU/no-link helpers are security-relevant.

### `sources/base-system/util-linux/include/fuzz.h`
- **Purpose:** libFuzzer entrypoint declaration for fuzz targets.
- **Important symbols/config:** `LLVMFuzzerTestOneInput`.
- **Dependencies/integration/risks/study:** Minimal integration header; ensures consistent signature across fuzz harnesses.

### `sources/base-system/util-linux/include/idcache.h`
- **Purpose:** UID/GID-to-name cache structures/APIs.
- **Important symbols/config:** `struct idcache`, `struct identry`, `add_uid/gid`, `get_id`.
- **Dependencies/integration/risks/study:** Optimizes repeated identity lookups; cache invalidation/staleness and unbounded growth are potential concerns.

### `sources/base-system/util-linux/include/ismounted.h`
- **Purpose:** Mount-status query API.
- **Important symbols/config:** `MF_*` flags, `is_mounted`, `check_mount_point`.
- **Dependencies/integration/risks/study:** Consumed by mount-related tools; races with changing mount table are inherent risk.

### `sources/base-system/util-linux/include/iso9660.h`
- **Purpose:** ISO9660 numeric-field decoding helpers (both-endian formats).
- **Important symbols/config:** `isonum_721/722/723`, `731/732/733`.
- **Dependencies/integration/risks/study:** On mismatch optionally warns via `warnx`; callers should decide strictness when parsing potentially corrupted media.

### `sources/base-system/util-linux/include/jsonwrt.h`
- **Purpose:** Structured JSON writer API with pretty/compact/line modes.
- **Important symbols/config:** `struct ul_jsonwrt`, open/close/value APIs, `UL_JSON_*`, format enum.
- **Dependencies/integration/risks/study:** Shared output layer for CLI JSON modes; caller must preserve object/array nesting discipline.

### `sources/base-system/util-linux/include/linux_version.h`
- **Purpose:** Kernel version macro and runtime query declaration.
- **Important symbols/config:** `KERNEL_VERSION`, `get_linux_version`.
- **Dependencies/integration/risks/study:** Feature gating helper; runtime kernel checks should not replace robust syscall probing when possible.

### `sources/base-system/util-linux/include/list.h`
- **Purpose:** Intrusive doubly-linked list implementation with stable merge sort.
- **Important symbols/config:** `struct list_head`, add/del/iterate macros, `list_sort`.
- **Dependencies/integration/risks/study:** Core container used across modules; intrusive lists require strict ownership/lifetime discipline to avoid UAF/corruption.

### `sources/base-system/util-linux/include/logindefs.h`
- **Purpose:** Accessors and env helpers for `login.defs` settings.
- **Important symbols/config:** `getlogindefs_*`, loader hooks, `logindefs_setenv*`, `effective_access`, `get_hushlogin_status`.
- **Dependencies/integration/risks/study:** Integrates auth/session behavior with config; semantics differ across distros, so configuration parsing robustness matters.

### `sources/base-system/util-linux/include/loopdev.h`
- **Purpose:** Comprehensive loop-device API: constants, context structs, iterator, ioctl wrappers.
- **Important symbols/config:** `struct loopdev_cxt`, `loop_info64`, `loop_config`, `LOOP*` ioctls, high/low-level `loopcxt_*`.
- **Dependencies/integration/risks/study:** Deep integration with `/dev`, `/sys`, and kernel loop ABI; stale sysfs/dev state and ioctl evolution are major edge cases.

### `sources/base-system/util-linux/include/mangle.h`
- **Purpose:** Escape/unescape helpers for mtab/fstab-style octal/hex mangling.
- **Important symbols/config:** `mangle`, `unmangle*`, `unhexmangle*`, `unescape*`.
- **Dependencies/integration/risks/study:** Used where path/option strings are serialized; incorrect decoding can alter mount entries or parser behavior.

### `sources/base-system/util-linux/include/match.h`
- **Purpose:** Filesystem-type pattern matching declaration.
- **Important symbols/config:** `match_fstype`.
- **Dependencies/integration/risks/study:** Likely feeds mount/find tools; wildcard semantics should be confirmed in implementation.

### `sources/base-system/util-linux/include/mbsalign.h`
- **Purpose:** Multibyte-aware width, truncation, alignment, and safe encoding APIs.
- **Important symbols/config:** `mbsalign`, `mbs_safe_*`, alignment enum, `MBA_UNIBYTE_FALLBACK`.
- **Dependencies/integration/risks/study:** Terminal/table formatting backbone; locale and invalid-sequence behavior affects UX and robustness.

### `sources/base-system/util-linux/include/mbsedit.h`
- **Purpose:** Multibyte-aware in-place line editor state + cursor/edit operations.
- **Important symbols/config:** `struct mbs_editor`, `mbs_edit_*`, navigation enum.
- **Dependencies/integration/risks/study:** Depends on `mbsalign`/`widechar`; cursor byte-vs-cell consistency is key risk area.

### `sources/base-system/util-linux/include/md5.h`
- **Purpose:** MD5 context and function declarations.
- **Important symbols/config:** `UL_MD5Context`, `ul_MD5*`, `UL_MD5LENGTH`.
- **Dependencies/integration/risks/study:** Legacy checksum utility only; cryptographic security should not rely on MD5.

### `sources/base-system/util-linux/include/meson.build`
- **Purpose:** Meson include-directory and file list fragment.
- **Important symbols/config:** `dir_include`, `list_h`.
- **Dependencies/integration/risks/study:** Minimal meson exposure here versus large autotools header list; potential maintenance mismatch.

### `sources/base-system/util-linux/include/minix.h`
- **Purpose:** On-disk Minix filesystem struct/constants definitions.
- **Important symbols/config:** inode/superblock structs for v1/v2/v3, magic values, size/layout constants.
- **Dependencies/integration/risks/study:** Used by fs utilities/parsers; packed layout and endianness assumptions need careful validation with raw disk data.

### `sources/base-system/util-linux/include/monotonic.h`
- **Purpose:** Monotonic/boot-time utility declarations.
- **Important symbols/config:** `UL_CLOCK_MONOTONIC`, `get_boot_time`, `get_suspended_time`, `gettime_monotonic`.
- **Dependencies/integration/risks/study:** Built atop `timeutils`; monotonic-raw vs monotonic selection affects timing comparability across systems.

### `sources/base-system/util-linux/include/mountutils.h`
- **Purpose:** Linux mount API compatibility layer (new fd-based mount API + statmount/listmount helpers + FS type mapping).
- **Important symbols/config:** wrappers/fallbacks for `open_tree`, `move_mount`, `mount_setattr`, `fsopen/fsconfig/fsmount/fspick`, `ul_statmount`, `ul_listmount`, `ul_fstype_to_mounttype`.
- **Dependencies/integration/risks/study:** High kernel-version sensitivity; many conditional fallbacks and evolving struct definitions are a major maintenance hotspot.

### `sources/base-system/util-linux/include/namespace.h`
- **Purpose:** Namespace API/constant compatibility for older libcs.
- **Important symbols/config:** `CLONE_NEW*` fallbacks, `unshare`/`setns` syscall wrappers, `SIOCGSKNS`.
- **Dependencies/integration/risks/study:** Used by container/unshare tooling; missing kernel support surfaces as runtime `ENOSYS`.

### `sources/base-system/util-linux/include/netaddrq.h`
- **Purpose:** Netlink-driven address-quality ranking data structures and selection APIs.
- **Important symbols/config:** `ul_netaddrq_data/iface/ip`, rating enum, `ul_netaddrq_*bestaddr*`.
- **Dependencies/integration/risks/study:** Builds on `netlink.h` + `list.h`; interface-count limits (`UL_NL_IFACES_MAX`) and event races can affect completeness.

### `sources/base-system/util-linux/include/netlink.h`
- **Purpose:** Generic netlink message processing framework focused on rtnetlink address events.
- **Important symbols/config:** `ul_nl_data`, callbacks, return code taxonomy (`UL_NL_*`), dump/process/open APIs, `ul_nl_addr_*`.
- **Dependencies/integration/risks/study:** Asynchronous behavior and race windows are explicitly acknowledged; consumers must drain events correctly (`WOULDBLOCK` semantics).

### `sources/base-system/util-linux/include/nls.h`
- **Purpose:** Internationalization/localization abstraction with ENABLE_NLS and locale/langinfo fallbacks.
- **Important symbols/config:** `_`, `N_`, `P_` macros, `LOCALEDIR`, fallback `nl_langinfo` enums.
- **Dependencies/integration/risks/study:** Global translation macro layer used repo-wide; non-NLS fallback behavior should be tested for formatting parity.

### `sources/base-system/util-linux/include/optutils.h`
- **Purpose:** Option-processing helpers (mapping short/long opts, separator handling, exclusivity checks).
- **Important symbols/config:** `ul_get_longopt`, `ul_find_argv_separator`, `err_exclusive_options`, `ul_excl_t`.
- **Dependencies/integration/risks/study:** Integrates with `getopt_long` edge semantics; subtle `--` and required-arg handling is easy to regress.

### `sources/base-system/util-linux/include/pager.h`
- **Purpose:** Pager lifecycle and policy interface for CLI output.
- **Important symbols/config:** `enum ul_pagermode`, `pager_open*`, `pager_close`, `pager_is_enabled`.
- **Dependencies/integration/risks/study:** User experience and non-interactive mode behavior depend on correct mode gating.

### `sources/base-system/util-linux/include/partx.h`
- **Purpose:** Helpers for `BLKPG` partition add/delete/resize ioctls.
- **Important symbols/config:** `INIT_BLKPG_PARTITION`, `partx_*_partition` inline wrappers.
- **Dependencies/integration/risks/study:** Linux ioctl ABI wrapper; sector-to-byte shift (`<<9`) assumes 512-byte sector units for API arguments.

### `sources/base-system/util-linux/include/path.h`
- **Purpose:** Rich path context abstraction for relative-to-root/prefix file operations with typed read/write helpers.
- **Important symbols/config:** `struct path_cxt`, `ul_path_*` API family, dialect hooks, ENOENT redirect hook.
- **Dependencies/integration/risks/study:** Central abstraction used by procfs/sysfs and others; many wrappers reduce boilerplate but can hide errno/path-resolution subtleties.

### `sources/base-system/util-linux/include/pathnames.h`
- **Purpose:** Centralized filesystem path constants used across util-linux tools.
- **Important symbols/config:** `_PATH_*` macros for proc/sys/dev/etc, default PATH policies, distro-configurable pieces.
- **Dependencies/integration/risks/study:** Hardcoded defaults interact with build-time flags (`USE_USRDIR_PATHS_ONLY`, vendor dir); path policy changes have broad behavioral impact.

### `sources/base-system/util-linux/include/pidfd-utils.h`
- **Purpose:** pidfd syscall/ioctl compatibility wrappers and validation helpers.
- **Important symbols/config:** fallback wrappers for `pidfd_open/getfd/send_signal`, pidfs ioctl constants, `ul_get_valid_pidfd*`, `USE_PIDFD_INO_SUPPORT`.
- **Dependencies/integration/risks/study:** Strongly kernel-version dependent (new pidfs ioctls); robust fallback-to-`ENOSYS` behavior is key for portability.

### `sources/base-system/util-linux/include/pidutils.h`
- **Purpose:** PID string parsing with optional pidfd inode parsing/flags.
- **Important symbols/config:** `ul_parse_pid_str`, `UL_PID_ZERO`, `UL_PID_NEGATIVE`.
- **Dependencies/integration/risks/study:** Input validation boundary for process-targeting commands; parsing ambiguity/security should be audited in callers.

### `sources/base-system/util-linux/include/plymouth-ctrl.h`
- **Purpose:** Protocol constants and command API for communicating with `plymouthd`.
- **Important symbols/config:** magic command bytes (`MAGIC_*`), `PLYMOUTH_SOCKET_PATH`, `plymouth_command`.
- **Dependencies/integration/risks/study:** Tight coupling to plymouth protocol framing; incompatible daemon versions can break behavior.

### `sources/base-system/util-linux/include/procfs.h`
- **Purpose:** `/proc` process inspection helpers built on `path_cxt`.
- **Important symbols/config:** process getters (`cmdline`, `stat`, `syscall`, cwd/root/exe), iterators for tids/fds, dirent filters.
- **Dependencies/integration/risks/study:** Runtime race with process exit and procfs mutability is expected; callers should handle transient failures gracefully.

### `sources/base-system/util-linux/include/pt-bsd.h`
- **Purpose:** BSD disklabel structures/constants and filesystem type enums.
- **Important symbols/config:** `struct bsd_disklabel`, `BSD_*` magic/type/tag constants.
- **Dependencies/integration/risks/study:** Packed on-disk structs with architecture-specific offsets; parser correctness depends on exact layout/endian interpretation.

### `sources/base-system/util-linux/include/pt-dasd.h`
- **Purpose:** IBM DASD label/format structs, constants, and EBCDIC translation table.
- **Important symbols/config:** `dasd_*` structs, format IDs, magic strings (`VOL1/LNX1/CMS1` in EBCDIC), `dasd_ebcdic_to_ascii`.
- **Dependencies/integration/risks/study:** Specialized storage format support; packed structures and conversion tables are high-risk for subtle parsing bugs.

### `sources/base-system/util-linux/include/pt-gpt-partnames.h`
- **Purpose:** Data include file enumerating GPT type GUID to human-readable name mappings.
- **Important symbols/config:** Repeated `DEF_GUID(guid, N_(name))` entries (expects macro defined by includer).
- **Dependencies/integration/risks/study:** Not standalone C header logic; correctness depends on including context and up-to-date GUID catalog maintenance.

### `sources/base-system/util-linux/include/pt-mbr-partnames.h`
- **Purpose:** Data include file mapping MBR partition type byte to localized name.
- **Important symbols/config:** initializer entries `{0xNN, N_("...")}` terminated by `{0, NULL}`.
- **Dependencies/integration/risks/study:** Also includer-context-driven; historical partition-type ambiguity can limit diagnostic precision.

### `sources/base-system/util-linux/include/pt-mbr.h`
- **Purpose:** MBR partition entry struct, helpers, and canonical type enum list.
- **Important symbols/config:** `struct dos_partition`, CHS/LBA getters/setters, magic/id helpers, `MBR_*_PARTITION` enum.
- **Dependencies/integration/risks/study:** CHS sync logic and legacy semantics are error-prone; packed raw-sector parsing demands careful bounds checks.

### `sources/base-system/util-linux/include/pt-sgi.h`
- **Purpose:** SGI disklabel definitions and checksum helper.
- **Important symbols/config:** `struct sgi_disklabel`, partition/volume structs, `SGI_LABEL_MAGIC`, `sgi_pt_checksum`.
- **Dependencies/integration/risks/study:** Endianness conversion in checksum path is critical; packed structs tie directly to on-disk binary layout.

### `sources/base-system/util-linux/include/pt-sun.h`
- **Purpose:** Sun disklabel/VTOC structs, tags/flags, checksum helper.
- **Important symbols/config:** `struct sun_disklabel`, `SUN_TAG_*`, `SUN_FLAG_*`, `sun_pt_checksum`.
- **Dependencies/integration/risks/study:** Legacy format handling with fixed partition count; xor checksum algorithm must match firmware/kernel expectations.

### `sources/base-system/util-linux/include/pty-session.h`
- **Purpose:** PTY session orchestration API with signal-driven callbacks and buffered child I/O.
- **Important symbols/config:** `struct ul_pty`, callback table (`child_wait`, `log_signal`, etc.), setup/proxy/cleanup APIs.
- **Dependencies/integration/risks/study:** Integrates `pty`, `signalfd`, termios, polling; async signal/process lifecycle handling is complex and race-prone.

### `sources/base-system/util-linux/include/pwdutils.h`
- **Purpose:** passwd/group lookup helpers with allocation-friendly wrappers.
- **Important symbols/config:** `xgetpwuid`, `xgetuserpw`, `xgetgroup`, `ul_getgrp_str`, `ul_getuserpw_str`.
- **Dependencies/integration/risks/study:** Used in identity-resolution paths; NSS latency/failure modes and memory ownership conventions matter.

### `sources/base-system/util-linux/include/randutils.h`
- **Purpose:** Random-byte acquisition API with source reporting and fallback hierarchy.
- **Important symbols/config:** `ul_random_src_t`, `ul_random_get_bytes`, `ul_random_tell_source`.
- **Dependencies/integration/risks/study:** Security-sensitive consumers should verify they reject/handle `UL_RAND_WEAK` appropriately.

### `sources/base-system/util-linux/include/rpmatch.h`
- **Purpose:** `rpmatch` compatibility fallback and normalized return constants.
- **Important symbols/config:** fallback macro implementation, `RPMATCH_*`.
- **Dependencies/integration/risks/study:** Fallback only checks leading `y/n` ASCII; locale-aware affirmative/negative strings are not covered.

### `sources/base-system/util-linux/include/seccomp.h`
- **Purpose:** Helper to install seccomp filter with speculative-execution allow flag when available.
- **Important symbols/config:** `ul_set_seccomp_filter_spec_allow`.
- **Dependencies/integration/risks/study:** Tries raw `seccomp` syscall then falls back to `prctl`; behavior differs by kernel capability and may silently drop SPEC_ALLOW feature.

### `sources/base-system/util-linux/include/selinux-utils.h`
- **Purpose:** SELinux helper API declarations for context and access operations.
- **Important symbols/config:** `ul_setfscreatecon_from_file`, `ul_selinux_has_access`, `ul_selinux_get_default_context`.
- **Dependencies/integration/risks/study:** Security policy integration points; callers must handle “SELinux absent/disabled” and policy lookup failures safely.

### `sources/base-system/util-linux/include/sha1.h`
- **Purpose:** SHA-1 context/function declarations.
- **Important symbols/config:** `UL_SHA1_CTX`, `ul_SHA1*`, `UL_SHA1LENGTH`.
- **Dependencies/integration/risks/study:** Legacy hash; appropriate for compatibility/checksums, not modern cryptographic integrity guarantees.

### `sources/base-system/util-linux/include/sha256.h`
- **Purpose:** SHA-256 helper declaration.
- **Important symbols/config:** `ul_SHA256`, `UL_SHA256LENGTH`.
- **Dependencies/integration/risks/study:** Simple interface; caller provides fixed-size output buffer.

### `sources/base-system/util-linux/include/shells.h`
- **Purpose:** Shell-list querying/printing API, optionally via libeconf.
- **Important symbols/config:** `print_shells`, `is_known_shell`, optional `open_etc_shells`.
- **Dependencies/integration/risks/study:** Behavior may vary with libeconf/vendor config integration; impacts login/shell-validation utilities.

### `sources/base-system/util-linux/include/signames.h`
- **Purpose:** Signal name/number conversion API.
- **Important symbols/config:** `signame_to_signum`, `signum_to_signame`, indexed enumeration helper.
- **Dependencies/integration/risks/study:** Cross-platform signal set differences may limit one-to-one mapping.

### `sources/base-system/util-linux/include/statfs_magic.h`
- **Purpose:** Consolidated filesystem `statfs.f_type` magic constants and comparison helper.
- **Important symbols/config:** `STATFS_*_MAGIC` set, `F_TYPE_EQUAL`.
- **Dependencies/integration/risks/study:** Linux ecosystem has incomplete/fragmented documentation; list maintenance is ongoing and stale constants can misclassify FS types.

### `sources/base-system/util-linux/include/strutils.h`
- **Purpose:** Large string/number/time parsing and string-manipulation utility API collection.
- **Important symbols/config:** numeric parsers (`ul_strto*`, `str2*num_or_err`), whitespace/path helpers, append/concat/split APIs, size-humanization, option-string parsing.
- **Dependencies/integration/risks/study:** Very broad dependency surface across repo; mixed “return error” vs “*_or_err exits” semantics require careful caller discipline.

### `sources/base-system/util-linux/include/strv.h`
- **Purpose:** `char**` vector utility API (ownership-aware list ops).
- **Important symbols/config:** `ul_strv_*` allocation/extend/push/remove/join/split/reverse, iteration macros.
- **Dependencies/integration/risks/study:** Common glue for argument/env-style lists; ownership-transfer functions (`consume/push`) are easy misuse points.

### `sources/base-system/util-linux/include/swapheader.h`
- **Purpose:** On-disk Linux swap v1 header layout/constants.
- **Important symbols/config:** `SWAP_SIGNATURE`, UUID/label sizes, `struct swap_header_v1_2`.
- **Dependencies/integration/risks/study:** Binary layout critical for mkswap/swapon tooling; any packing/alignment mismatch is fatal.

### `sources/base-system/util-linux/include/swapprober.h`
- **Purpose:** Swap probing API declaration via libblkid.
- **Important symbols/config:** `blkid_probe get_swap_prober(const char *devname)`.
- **Dependencies/integration/risks/study:** Thin integration point with blkid probing stack; caller owns probe lifecycle details.

### `sources/base-system/util-linux/include/sysfs.h`
- **Purpose:** Sysfs-backed block/char device discovery and attribute-access APIs.
- **Important symbols/config:** `sysfs_devname_*` converters, `struct sysfs_blkdev`, extensive `sysfs_blkdev_*` and devno/name mapping helpers, byteorder/address-bit queries.
- **Dependencies/integration/risks/study:** Strong dependency on sysfs layout conventions; runtime races and distro/kernel differences in sysfs topology are key risk factors.

### `sources/base-system/util-linux/include/timer.h`
- **Purpose:** Timer abstraction hiding POSIX timer vs legacy `setitimer` fallback.
- **Important symbols/config:** `struct ul_timer` dual layout, `setup_timer`, `cancel_timer`.
- **Dependencies/integration/risks/study:** Signal-delivery behavior differs between backends; timeout handler expectations should be tested on both codepaths.

### `sources/base-system/util-linux/include/timeutils.h`
- **Purpose:** Time unit constants, timestamp parsing/formatting, and conversion helpers.
- **Important symbols/config:** `usec_t/nsec_t`, `ISO_*` flags, `strtime*_iso`, relative formatting, `timeval_to_usec`, `timespec_to_usec`.
- **Dependencies/integration/risks/study:** Widely reused for CLI timestamp output; formatting flags and timezone handling are common interoperability/test-focus areas.

