# Research: sources/base-system/util-linux/lib/default_shell.c

Source group: `group-009239-643e7ac2ee5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/lib/Makemodule.am`
- **Purpose:** Automake module wiring for util-linux internal `lib/` code, test binaries, and non-installed helper archives.
- **Important symbols/config:** `EXTRA_LTLIBRARIES` (`libcommon.la`, `libcommon_logindefs.la`, `libcommon_shells.la`, `libtcolors.la`), conditional source inclusion via `if LINUX`, `HAVE_OPENAT`, `HAVE_CPU_SET_T`, `HAVE_LANGINFO_H`.
- **Dependencies:** Optional link deps `$(ECONF_LIBS)`, `$(TINFO_LIBS)`/`$(NCURSES_LIBS)`, `$(REALTIME_LIBS)`, `-lutil`.
- **Integration role:** Defines which low-level utility sources are compiled into shared internal archives and how unit-style `check_PROGRAMS` are built.
- **Risks:** Divergence risk with Meson source lists; many feature-flag branches can hide build breaks on non-Linux or minimal libc targets.
- **Study notes:** Good map of test coverage and platform gates; use as index when tracing where a `lib/*.c` file participates in build.

## FILE: `sources/base-system/util-linux/lib/blkdev.c`
- **Purpose:** Cross-platform block-device helpers (size, sector sizes, geometry, locking, CD-ROM check, zoned reporting).
- **Important symbols/config:** `blkdev_get_size`, `blkdev_get_sector_size`, `blkdev_get_physector_size`, `blkdev_is_misaligned`, `blkdev_lock`, `open_blkdev_or_file`; many ioctl feature macros (`BLKGETSIZE64`, `BLKPBSZGET`, etc.).
- **Dependencies:** `all-io.h`, `fileutils.h` (`is_same_inode`), `linux_version.h`, localization via `nls.h`; platform headers for Linux/BSD/Darwin.
- **Integration role:** Core storage introspection used by disk-facing tools and loop device stack.
- **Risks:** Fallback probe (`blkdev_find_size`) does seek/read binary search and may be slow/unreliable on special devices; many platform ifdefs create behavior variance.
- **Study notes:** Lock mode from `LOCK_BLOCK_DEVICE` env is user-visible control path; misalignment warning is non-fatal but affects UX.

## FILE: `sources/base-system/util-linux/lib/buffer.c`
- **Purpose:** Dynamic buffer utility with append/reset, saved pointers, and safe-encoded output views.
- **Important symbols/config:** `struct ul_buffer` operations: `ul_buffer_alloc_data`, `ul_buffer_append_data`, `ul_buffer_save_pointer`, `ul_buffer_get_safe_data`.
- **Dependencies:** `mbsalign.h` (`mbs_safe_encode*`, width funcs), `strutils.h`, libc memory APIs.
- **Integration role:** Generic string/data builder reused by higher-level formatting/parsing code.
- **Risks:** `ul_buffer_refer_string` transfers ownership semantics implicitly; callers must avoid double-free/use-after-free patterns.
- **Study notes:** `chunksize` growth policy controls allocation behavior; encoded cache (`encoded`) avoids repeated re-encoding cost.

## FILE: `sources/base-system/util-linux/lib/c_strtod.c`
- **Purpose:** Locale-independent decimal parsing wrapper around `strtod`.
- **Important symbols/config:** `c_strtod`, `USE_CLOCALE` path (`newlocale` + `strtod_l`/`uselocale`) and fallback `setlocale(LC_NUMERIC,"C")`.
- **Dependencies:** locale APIs (`newlocale`, `strtod_l`, `uselocale`, `setlocale`), `errno` preservation.
- **Integration role:** Ensures config/CLI numeric parsing is stable regardless of process locale.
- **Risks:** Fallback `setlocale` is process-global and not thread-safe; volatile singleton locale init is minimal synchronization.
- **Study notes:** Error behavior mirrors `strtod`; preserves original `errno` semantics around locale switching.

## FILE: `sources/base-system/util-linux/lib/canonicalize.c`
- **Purpose:** Path canonicalization utilities plus device-mapper name normalization.
- **Important symbols/config:** `ul_canonicalize_path`, `ul_canonicalize_path_restricted`, `ul_canonicalize_dm_name_prefixed`, `ul_absolute_path`.
- **Dependencies:** `realpath`, `/sys/block/<dm>/dm/name`, `fileutils.h` (`ul_restricted_path_oper`), `pathnames.h`.
- **Integration role:** Used where tools need consistent resolved device/path names, including restricted-privilege checks.
- **Risks:** `ul_canonicalize_path` treats unreachable paths as non-error and returns duplicate input, which can hide resolution failures if caller assumes canonicality.
- **Study notes:** Restricted variant forks/drops perms via helper path op, useful for privileged binaries.

## FILE: `sources/base-system/util-linux/lib/caputils.c`
- **Purpose:** Linux capability helpers: detect last valid cap and raise ambient caps from permitted/effective set.
- **Important symbols/config:** `cap_last_cap`, `cap_last_by_procfs`, `cap_last_by_bsearch`, `cap_permitted_to_ambient`.
- **Dependencies:** `prctl`, `capget/capset`, `/proc/sys/kernel/cap_last_cap`, `procfs` validation.
- **Integration role:** Security plumbing for tools that need capability propagation across exec/fork boundaries.
- **Risks:** Hard-fail (`err(EXIT_FAILURE, ...)`) on cap syscalls; ambient promotion logic assumes Linux capability model and may terminate callers.
- **Study notes:** Procfs path is preferred and validated against runtime `test_cap(cap+1)` to avoid stale reads.

## FILE: `sources/base-system/util-linux/lib/color-names.c`
- **Purpose:** Map human color names/expressions to terminal escape sequences and normalize input.
- **Important symbols/config:** `color_sequence_from_colorname`, `color_is_sequence`, `color_get_sequence`, internal `__color_canonicalize`.
- **Dependencies:** `color-names.h` macros (`UL_COLOR_*`), `bsearch` on sorted static table.
- **Integration role:** Parsing layer feeding `colors.c` runtime color control.
- **Risks:** Name lookup requires sorted table correctness for `bsearch`; unknown symbolic names silently return NULL.
- **Study notes:** Supports escape-style mini-language (`\e`, `\n`, etc.) and raw `xx;yy` SGR forms.

## FILE: `sources/base-system/util-linux/lib/colors.c`
- **Purpose:** Global terminal color policy + scheme loading from `terminal-colors.d`.
- **Important symbols/config:** `colors_init`, `color_scheme_get_sequence`, mode enums `UL_COLORMODE_*`, score-based config selection, `NO_COLOR` handling.
- **Dependencies:** `TERM`, optional ncurses/tinfo (`setupterm`, `tigetnum`), filesystem config under user/home and `/etc`.
- **Integration role:** Central runtime switch for whether/which colors utilities output.
- **Risks:** Global singleton state (`ul_colors`) can be hard to isolate in tests; config precedence and scoring can be non-obvious.
- **Study notes:** Scoring model prefers util+term-specific files; schemes are lazily loaded and `bsearch`-sorted.

## FILE: `sources/base-system/util-linux/lib/configs.c`
- **Purpose:** Build ordered config-file lists across main files and `.d` drop-ins from `/etc`, `/run`, `/usr`.
- **Important symbols/config:** `ul_configs_file_list`, `read_dir` (`scandirat`), `config_merge_list`, `ul_configs_next_filename`.
- **Dependencies:** linked-list helpers (`list.h`), `fileutils` basename helper, feature gates `HAVE_SCANDIRAT/HAVE_OPENAT`.
- **Integration role:** Shared config-discovery routine for tools needing systemd-like layered config semantics.
- **Risks:** Duplicate handling is basename-only; same filename in different dirs can shadow unexpectedly.
- **Study notes:** Priority: main file first, then merged drop-ins (high-to-low precedence before sort/merge).

## FILE: `sources/base-system/util-linux/lib/cpuset.c`
- **Purpose:** CPU affinity set conversion/parsing utilities for cpumask and cpulist representations.
- **Important symbols/config:** `cpuset_alloc/free`, `cpulist_parse/create`, `cpumask_parse/create`, `get_max_number_of_cpus`.
- **Dependencies:** glibc CPU macros (`CPU_ALLOC`, `CPU_SET_S`), optional syscall `SYS_sched_getaffinity`.
- **Integration role:** Backend for taskset/affinity features and parser/formatter consistency across tools.
- **Risks:** Parse return codes (`0/1/2`) are nuanced; callers must distinguish syntax errors from out-of-range handling.
- **Study notes:** Supports strides (`a-b:s`) and flat list output; handles large masks by dynamic allocation.

## FILE: `sources/base-system/util-linux/lib/crc32.c`
- **Purpose:** Table-driven CRC32 implementation plus variant excluding byte ranges.
- **Important symbols/config:** `ul_crc32`, `ul_crc32_exclude_offset`, static `crc32_tab`.
- **Dependencies:** `crc32.h`, standard integer types.
- **Integration role:** Lightweight checksum primitive for on-disk structures and validation paths.
- **Risks:** API intentionally does not final-xor; caller must apply algorithm-specific post-processing.
- **Study notes:** Exclude-offset API fills excluded bytes with caller-supplied value for reproducible checksums.

## FILE: `sources/base-system/util-linux/lib/crc32c.c`
- **Purpose:** Table-based CRC32C (Castagnoli) with exclude-range helper.
- **Important symbols/config:** `crc32c`, `ul_crc32c_exclude_offset`, static `crc32Table`.
- **Dependencies:** `crc32c.h`, assertions for bounds on exclude ranges.
- **Integration role:** Superblock/checksum support where CRC32C is required.
- **Risks:** Also leaves init/final xor policy to caller; misuse yields mismatched known digests.
- **Study notes:** Exclusion helper zeroes region before continuing CRC over tail.

## FILE: `sources/base-system/util-linux/lib/crc64.c`
- **Purpose:** CRC64 ECMA and CRC64-WE implementations plus incremental update.
- **Important symbols/config:** `ul_crc64_ecma`, `ul_crc64_we`, `ul_update_crc64`, `crc_tab64`.
- **Dependencies:** `crc64.h`; fixed polynomial table.
- **Integration role:** 64-bit checksum option for metadata integrity use cases.
- **Risks:** Two variants differ in init/final xor; selecting wrong variant breaks interoperability.
- **Study notes:** Byte-at-a-time table update, straightforward for streaming extension via `ul_update_crc64`.

## FILE: `sources/base-system/util-linux/lib/debug.c`
- **Purpose:** Generic debug output utilities and debug-mask parsing.
- **Important symbols/config:** `ul_debug`, `ul_debug_prefix`, `ul_debug_parse_mask`, `ul_debug_print_masks`.
- **Dependencies:** `debug.h`, environment-driven mask names from callers.
- **Integration role:** Shared diagnostics substrate used by modules like colors/loopdev/fileeq.
- **Risks:** Mask parser accepts numeric and CSV names; unknown names silently ignored.
- **Study notes:** `all` keyword maps to `UL_DEBUG_ALL`; prefix includes PID and optional object pointer.

## FILE: `sources/base-system/util-linux/lib/default_shell.c`
- **Purpose:** Resolve default shell from env/passwd with fallback.
- **Important symbols/config:** `ul_default_shell`, flags `UL_SHELL_NOENV`, `UL_SHELL_NOPWD`.
- **Dependencies:** `getenv("SHELL")`, `getpwuid(getuid())`, `_PATH_BSHELL`.
- **Integration role:** Shared shell resolution used by session/spawn helpers.
- **Risks:** Trusts `SHELL` unless blocked by flags; callers in privileged contexts should set flags appropriately.
- **Study notes:** Simple precedence: env -> passwd shell -> `/bin/sh` fallback.

## FILE: `sources/base-system/util-linux/lib/encode.c`
- **Purpose:** Convert UTF-16LE/UTF-16BE/Latin1 byte streams into UTF-8.
- **Important symbols/config:** `ul_encode_to_utf8`, encoding constants `UL_ENCODE_*`, surrogate-pair handling.
- **Dependencies:** `encode.h`, basic Unicode transformation logic.
- **Integration role:** Decoding helper for filesystem/device metadata and text normalization.
- **Risks:** Stops on output buffer pressure; caller must size `dest` and inspect returned length.
- **Study notes:** NUL code point terminates conversion early and writes terminating `\0`.

## FILE: `sources/base-system/util-linux/lib/env.c`
- **Purpose:** Environment sanitization, safe getenv wrappers, and env-list import/export helpers.
- **Important symbols/config:** `sanitize_env`, `safe_getenv`, `env_list_*`, forbidden prefixes (`LD_`, `PATH`, etc.) and noslash list (`LANG`, `LC_`).
- **Dependencies:** `environ`, privilege checks (`is_privileged_execution`, `PR_GET_DUMPABLE`), `/proc/<pid>/environ` reader via fd.
- **Integration role:** Security hardening for setuid/privileged execution paths.
- **Risks:** Sanitization policy is strict and can remove expected vars; list restoration is explicit and caller-managed.
- **Study notes:** `safe_getenv` mirrors glibc secure_getenv behavior with additional privilege/dumpable checks.

## FILE: `sources/base-system/util-linux/lib/exec_shell.c`
- **Purpose:** Execute login-style shell and never return.
- **Important symbols/config:** `exec_shell`, builds `arg0` as `-<basename(shell)>`, calls `execl`.
- **Dependencies:** `ul_default_shell`, `xalloc` helpers (`xstrdup`, `xasprintf`), `errexec`.
- **Integration role:** Utility entrypoint for commands that drop user into shell.
- **Risks:** Hard exits on exec failure; no cleanup path.
- **Study notes:** Uses shell basename for login-shell behavior convention.

## FILE: `sources/base-system/util-linux/lib/fileeq.c`
- **Purpose:** Efficient file-content equivalence engine with pluggable methods (memcmp/hash digests).
- **Important symbols/config:** `ul_fileeq_init`, `ul_fileeq_set_size`, `ul_fileeq`, `ul_fileeq_data_*`, optional AF_ALG crypto methods.
- **Dependencies:** `all-io`, optional Linux crypto API (`AF_ALG`, `sendfile`), debug framework.
- **Integration role:** Dedup/comparison backend optimized for many/large file sets with intro caching and block digest caching.
- **Risks:** Complexity around fd reuse/cache and EOF state; crypto path Linux-specific and runtime-optional.
- **Study notes:** Block 0 is always intro bytes; method fallback to memcmp is built into test program usage pattern.

## FILE: `sources/base-system/util-linux/lib/fileutils.c`
- **Purpose:** Misc filesystem/process fd utilities (temp files, fd duplication, copying, mkdir -p, reopen, basename, safe openat).
- **Important symbols/config:** `xmkstemp`, `dup_fd_cloexec`, `ul_close_all_fds`, `ul_copy_file`, `ul_restricted_path_oper`, `fopen_at_no_link`.
- **Dependencies:** `/proc/self/fd`, `sendfile`, fork/pipe/wait, openat/fstat/ftruncate.
- **Integration role:** Foundational helpers reused across many lib modules.
- **Risks:** `ul_restricted_path_oper` forks and communicates via pipe; callers must handle potential errno transformations and child timing.
- **Study notes:** `fopen_at_no_link` protects against symlink/hardlink races by combining `O_NOFOLLOW` + `st_nlink` check.

## FILE: `sources/base-system/util-linux/lib/idcache.c`
- **Purpose:** Cache UID/GID-to-name mappings with display-width tracking.
- **Important symbols/config:** `new_idcache`, `add_uid`, `add_gid`, `get_id`, `free_idcache`.
- **Dependencies:** `getpwuid`, `getgrgid`, optional widechar width evaluation.
- **Integration role:** Avoid repeated NSS lookups and support aligned tabular output.
- **Risks:** Cache lifetime is process-local and unbounded unless explicitly freed.
- **Study notes:** Falls back to numeric string when name invalid/unprintable.

## FILE: `sources/base-system/util-linux/lib/ismounted.c`
- **Purpose:** Determine whether a device/file is mounted, swap, root, readonly, or busy.
- **Important symbols/config:** `check_mount_point`, `is_mounted`, mntent/getmntinfo backends, swap scan via `/proc/swaps`.
- **Dependencies:** mount table sources (`/proc/mounts`, `/etc/mtab`), `loopdev` helper for loop-backed comparisons.
- **Integration role:** Safety checks before fs operations (format, fsck, etc.).
- **Risks:** Mount state can race and differ by platform; legacy `mtab` inconsistencies handled but still imperfect.
- **Study notes:** Linux busy check uses `open(...O_EXCL|O_NONBLOCK)` on block device for extra signal.

## FILE: `sources/base-system/util-linux/lib/jsonwrt.c`
- **Purpose:** Streaming JSON writer with pretty/compact/line modes and safe escaping.
- **Important symbols/config:** `ul_jsonwrt_*` open/close/value APIs, `enum ul_json_format`, internal escape/quote function.
- **Dependencies:** stdio, `cctype` helpers for locale-stable case conversion.
- **Integration role:** Shared JSON output backend for commands exposing machine-readable output.
- **Risks:** Stateful writer (`indent`, `after_close`) requires balanced open/close calls; misuse can produce invalid JSON.
- **Study notes:** Escaping covers control chars robustly; compact mode has custom newline rule at certain nesting depth.

## FILE: `sources/base-system/util-linux/lib/langinfo.c`
- **Purpose:** Fallback `nl_langinfo` data provider for systems lacking native langinfo.
- **Important symbols/config:** `langinfo_fallback(nl_item)` with hardcoded locale strings.
- **Dependencies:** `nls.h` enum/item compatibility.
- **Integration role:** Portability shim to keep locale-dependent formatting APIs usable.
- **Risks:** Hardcoded English/ISO-8859-1 values may mismatch actual runtime locale expectations.
- **Study notes:** Compiled only when `HAVE_LANGINFO_H` is absent.

## FILE: `sources/base-system/util-linux/lib/linux_version.c`
- **Purpose:** Parse and cache kernel version as `KERNEL_VERSION(x,y,z)`.
- **Important symbols/config:** `get_linux_version`, static cache `kver`.
- **Dependencies:** `uname`, `sscanf` over `uts.release`.
- **Integration role:** Runtime capability gating in Linux-specific modules (e.g., loopdev behavior decisions).
- **Risks:** Nonstandard kernel release strings can degrade to `0`; consumers must handle unknown version.
- **Study notes:** Once cached, avoids repeated syscall/parsing overhead.

## FILE: `sources/base-system/util-linux/lib/logindefs.c`
- **Purpose:** Read/query `login.defs` style configuration (string/num/bool), with optional libeconf backend.
- **Important symbols/config:** `getlogindefs_str/num/bool`, `logindefs_load_file`, `logindefs_setenv(_path)`, `get_hushlogin_status`.
- **Dependencies:** Two backend modes: internal parser vs `libeconf`; syslog for parse/load warnings.
- **Integration role:** Shared policy/config source for login/session-related tools and environment setup.
- **Risks:** Dual implementation paths can diverge semantically; global static state and loader hook affect test isolation.
- **Study notes:** Supports shadow-utils compatibility syntax for env vars (`NAME NAME=value`).

## FILE: `sources/base-system/util-linux/lib/loopdev.c`
- **Purpose:** Comprehensive Linux loop-device management library (discover, query, attach/detach, configure).
- **Important symbols/config:** `loopcxt_*` context API, iterator (`loopcxt_next`), setup (`loopcxt_setup_device`), ioctl wrappers, control device support.
- **Dependencies:** Linux loop ioctls/sysfs, `blkdev`, `sysfs`, `canonicalize`, `linux_version`, debug infra.
- **Integration role:** Core backend for `losetup`-class functionality and any loop-backed workflows.
- **Risks:** Large stateful module with many kernel-version/feature fallbacks; race handling (autoclear/udev timing) is subtle.
- **Study notes:** Prefers `LOOP_CONFIGURE` on newer kernels; falls back to legacy `LOOP_SET_FD` + status path.

## FILE: `sources/base-system/util-linux/lib/mangle.c`
- **Purpose:** Escape/unescape helpers for fstab/mtab-style octal and hex sequences.
- **Important symbols/config:** `mangle`, `unmangle_to_buffer`, `unhexmangle_to_buffer`, `unescape_to_buffer`, `unmangle`.
- **Dependencies:** C ctype/string functions.
- **Integration role:** Normalizes path/option fields that encode spaces/control chars.
- **Risks:** `unmangle` tokenizes up to whitespace; callers parsing full lines must track returned end pointer.
- **Study notes:** Uses `\ooo` convention for unwanted chars (`space`, `tab`, `newline`, `\`).

## FILE: `sources/base-system/util-linux/lib/match.c`
- **Purpose:** Filesystem-type pattern matcher with `no` negation semantics.
- **Important symbols/config:** `match_fstype(type, pattern)`.
- **Dependencies:** `c_strncasecmp` and comma token scanning.
- **Integration role:** Shared filter logic for mount/selection command options.
- **Risks:** Negation rules (`no` prefix global and per-item) are nontrivial; misuse can invert intent.
- **Study notes:** Case-insensitive matching over comma-separated tokens.

## FILE: `sources/base-system/util-linux/lib/mbsalign.c`
- **Purpose:** Multibyte-safe width measurement, encoding, truncation, and alignment/padding utilities.
- **Important symbols/config:** `mbs_width/nwidth`, `mbs_safe_encode*`, `mbsalign(_with_padding)`, `mbs_truncate`.
- **Dependencies:** widechar APIs when available (`mbrtowc`, `wcwidth`), fallback unibyte path.
- **Integration role:** Text rendering foundation for aligned terminal output in multilingual/ANSI contexts.
- **Risks:** Locale-dependent widechar behavior; invalid sequences fallback logic can affect displayed width.
- **Study notes:** Explicitly skips ANSI escape sequences in width counting and supports hex-escaping unsafe bytes.

## FILE: `sources/base-system/util-linux/lib/mbsedit.c`
- **Purpose:** Minimal multibyte string editor abstraction (cursor move/insert/delete/backspace).
- **Important symbols/config:** `mbs_new_edit`, `mbs_edit_goto`, `mbs_edit_insert`, `mbs_edit_delete`, `mbs_edit_backspace`.
- **Dependencies:** `mbsalign` safe width, widechar conversion APIs.
- **Integration role:** Interactive line-editing style helper in terminal-facing components.
- **Risks:** Buffer limits handled in bytes vs cells; mixed-width chars require careful caller assumptions.
- **Study notes:** Maintains both byte cursor and cell cursor, recalculates current width after mutations.

## FILE: `sources/base-system/util-linux/lib/md5.c`
- **Purpose:** Public-domain MD5 implementation (init/update/final + transform).
- **Important symbols/config:** `ul_MD5Init`, `ul_MD5Update`, `ul_MD5Final`, `ul_MD5Transform`.
- **Dependencies:** `md5.h`, endian handling via `byteReverse`.
- **Integration role:** Legacy hash support where MD5 compatibility is still needed.
- **Risks:** Cryptographically weak for security use; suitable mainly for compatibility/non-adversarial integrity checks.
- **Study notes:** API is classic streaming digest interface; final clears context memory.

## FILE: `sources/base-system/util-linux/lib/meson.build`
- **Purpose:** Meson build definition for the same library/test components represented in Automake.
- **Important symbols/config:** `lib_common_sources`, conditional adds (`LINUX`, `HAVE_*`), static libraries `common`, `common_logindefs`, `common_shells`, `tcolors`.
- **Dependencies:** `lib_econf`, `curses_libs`, include dirs and feature map `conf`.
- **Integration role:** Modern build-system counterpart; source-of-truth for Meson builds.
- **Risks:** Potential drift from `Makemodule.am` can produce backend-specific compile/link behavior differences.
- **Study notes:** Explicitly keeps some files as `files()` handles (e.g., `md5_c`, `idcache_c`) for reuse in other targets.

## FILE: `sources/base-system/util-linux/lib/monotonic.c`
- **Purpose:** Monotonic/boot-time timing helpers with platform fallbacks.
- **Important symbols/config:** `get_boot_time`, `get_suspended_time`, `gettime_monotonic`.
- **Dependencies:** `clock_gettime` (`CLOCK_BOOTTIME`, `CLOCK_MONOTONIC`), optional `sysinfo`, timeval/timespec conversions from `c.h`.
- **Integration role:** Timebase utilities for uptime/suspend-aware calculations and timeout logic.
- **Risks:** Fallback precision differs (`sysinfo` seconds granularity); feature availability varies by libc/kernel.
- **Study notes:** Kept outside `libcommon` due to historical `-lrt` linkage concerns.

