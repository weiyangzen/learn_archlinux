# Research: sources/base-system/coreutils/src/ioblksize.h

Source group: `group-001160-e54f79906e73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/src/install.c`
- **Purpose:** Implements GNU `install` (`ginstall`) to copy files or create directories, then enforce ownership/mode/timestamps/SELinux context.
- **Important symbols/config:** `cp_option_init`, `need_copy` (`-C` compare mode), `strip` (`-s` + `--strip-program`), `change_attributes`, `change_timestamps`, `process_dir`, SELinux flags (`--preserve-context`, `-Z`, `--context`), ownership globals (`owner_id/group_id`), mode globals (`mode/dir_mode/dir_mode_bits`).
- **Dependencies:** Heavy reuse of core copy stack (`copy.c`, `cp-hash`, `copy.h`), directory helpers (`mkancesdirs`, `mkdir-p`, `savewd`), SELinux APIs, backup/version helpers, mode parser.
- **Integration role:** `src_ginstall_SOURCES` in `local.mk`; shares core copy implementation with `cp`/`mv` behavior while adding install-specific attribute semantics.
- **Risks:** Many option interactions (`-C` vs `-s`, context preserve vs set context) and platform-dependent ownership/SELinux behavior; skipping copy under `-C` relies on multiple metadata checks plus byte compare.
- **Study notes:** Trace `main -> install_file_in_* -> copy_file -> copy()` and separately audit SELinux path (`use_default_selinux_context`, `setdefaultfilecon`, `restorecon`) for policy edge cases.

## `sources/base-system/coreutils/src/ioblksize.h`
- **Purpose:** Central heuristic for I/O buffer sizing, targeting lower syscall overhead.
- **Important symbols/config:** `IO_BUFSIZE = 256*1024`, `io_blksize(struct stat*)`, `STP_BLKSIZE`, `SYS_BUFSIZE_MAX`.
- **Dependencies:** `stat-size.h`, `sys-limits.h`, C23 `<stdbit.h>` (`stdc_leading_zeros_ull`), `IDX_MAX`.
- **Integration role:** Header-level utility used by I/O-heavy tools to choose transfer chunk sizes.
- **Risks:** Filesystem-reported block size can be misleading (notably ZFS); power-of-two adjustment is heuristic and may not match all storage stacks.
- **Study notes:** Compare callers to see where they override/use this value; validate behavior on non-regular files and large blocksize reports.

## `sources/base-system/coreutils/src/iopoll.c`
- **Purpose:** Detects broken output pipes and supports nonblocking write retry/wait logic.
- **Important symbols/config:** `iopoll_internal`, `iopoll`, `iopoll_input_ok`, `iopoll_output_ok`, `wait_for_nonblocking_write`, `write_wait`, `IOPOLL_USES_POLL` platform switch.
- **Dependencies:** `poll` or `select`, `isapipe`, `assure`, `system.h`.
- **Integration role:** Shared by streaming tools (per `local.mk`: `tail`, `tee`) for robust pipe handling.
- **Risks:** Poll/select semantic differences across OSes are explicitly worked around; correctness depends on fd type checks (`iopoll_*_ok`) and pipe assumptions.
- **Study notes:** Follow error paths around EINTR/EAGAIN and verify callers preserve `errno` expectations.

## `sources/base-system/coreutils/src/iopoll.h`
- **Purpose:** Public interface for i/o polling and nonblocking-safe writing helpers.
- **Important symbols/config:** `IOPOLL_BROKEN_OUTPUT`, `IOPOLL_ERROR`, `iopoll*` and `write_wait` prototypes.
- **Dependencies:** Requires `bool` context from includers (`system.h` etc.).
- **Integration role:** Small contract layer between `iopoll.c` and command implementations.
- **Risks:** Minimal; mainly ABI/API stability of return code meanings.
- **Study notes:** Keep constants synchronized with `iopoll.c` behavior and caller condition checks.

## `sources/base-system/coreutils/src/join.c`
- **Purpose:** Implements `join` for merge-joining two sorted files on selected fields.
- **Important symbols/config:** Data structs (`line`, `field`, `seq`, `outlist`), `keycmp`, `check_order`, `prjoin`, `join()`, options for field selection/output format (`-1/-2/-j/-o`), separators (`-t`, `-z`), order checking (`--check-order`/`--nocheck-order`), header mode.
- **Dependencies:** `linebuffer`, locale collation (`xmemcoll`, `hard-locale`), multibyte char helpers (`mcel`, `skipchars`), `memcasecmp`.
- **Integration role:** Standalone join utility (`src_join_SOURCES`) with shared coreutils error/option infrastructure.
- **Risks:** Sorting/order assumptions are central; multibyte + `--ignore-case` has an explicit FIXME; complex operand parsing supports legacy ambiguous forms (`-j1`, `-o` parsing).
- **Study notes:** Focus on sequence-group expansion (cartesian product for duplicate keys) and disorder warning/fatal transitions.

## `sources/base-system/coreutils/src/kill.c`
- **Purpose:** Implements `kill` for sending signals or listing signal mappings.
- **Important symbols/config:** `list_signals`, `send_signals`, compatibility parsing for `-SIGNAL` and undocumented compatibility flags (`-n`, `-L`), `operand2sig`.
- **Dependencies:** `sig2str`, `operand2sig`, libc `kill/strsignal`.
- **Integration role:** Utility binary with shared signal parsing reused by other tools (`env`, `timeout` also compile `operand2sig.c`).
- **Risks:** Option parsing is intentionally permissive/compatibility-heavy; subtle distinction between signal option and negative PID operands.
- **Study notes:** Validate edge cases around first-option parsing (`optind != 2` path) and list/table output for unknown signals.

## `sources/base-system/coreutils/src/lbracket.c`
- **Purpose:** Builds `[` command by compiling `test.c` with `LBRACKET` define.
- **Important symbols/config:** `#define LBRACKET 1`, include of `test.c`.
- **Dependencies:** Entire behavior delegated to `test.c`.
- **Integration role:** Program alias wiring; `local.mk` maps `src___SOURCES` to this file.
- **Risks:** Behavior drift is tied to `test.c` conditional paths.
- **Study notes:** Real logic review belongs in `test.c`; this file is only a build-time mode switch.

## `sources/base-system/coreutils/src/libstdbuf.c`
- **Purpose:** Preloadable shared library used by `stdbuf` to alter stdio buffering of target process streams at startup.
- **Important symbols/config:** constructor `stdbuf()`, `apply_mode`, env vars `_STDBUF_I/_STDBUF_O/_STDBUF_E`, mode grammar (`0`, `L`, numeric size), `setvbuf`.
- **Dependencies:** libc stdio and `gettext`; intentionally avoids gnulib `rpl_*` symbols.
- **Integration role:** Built as shared object (`src_libstdbuf_so_*` in `local.mk`) and injected via `LD_PRELOAD`.
- **Risks:** Libc-specific `setvbuf` quirks are documented; large buffer allocation and portability of buffering semantics are fragile.
- **Study notes:** Check runtime interaction with non-glibc libcs and verify constructor ordering assumptions in real preload flows.

## `sources/base-system/coreutils/src/link.c`
- **Purpose:** Minimal `link` utility wrapper around `link(2)`.
- **Important symbols/config:** Straight argument validation plus direct `link(old,new)`.
- **Dependencies:** standard coreutils option scaffolding (`parse_gnu_standard_options_only`), diagnostics (`quote`).
- **Integration role:** Lightweight alternative to `ln` hard-link mode.
- **Risks:** Very small surface; no advanced safety/backup logic (unlike `ln`).
- **Study notes:** Compare semantics with `ln` for overwrite and directory handling differences.

## `sources/base-system/coreutils/src/ln.c`
- **Purpose:** Full-featured `ln` for hard/symbolic links, backups, force/interactive replacement, relative symlinks.
- **Important symbols/config:** `do_link`, `atomic_link`, `convert_abs_rel`, options (`-s/-r/-f/-i/-L/-P/-n/-t/-T`), backup control, `dest_set` hardlink clobber protection.
- **Dependencies:** `force-link`, backup helpers, canonicalization/relpath, same-file checks, privilege helpers (`priv-set`), directory unlink capability checks.
- **Integration role:** Main link-management command; shares utility libs and links `relpath.c` per `local.mk`.
- **Risks:** Complex overwrite/back-up logic has many filesystem race/identity corner cases; hard-link directory restrictions and symlink dereference modes vary by platform.
- **Study notes:** Follow `main` destination-resolution path first, then `do_link` failure-recovery path; `dest_set` is key to preventing data-loss corner cases.

## `sources/base-system/coreutils/src/local.mk`
- **Purpose:** Core Automake fragment defining source lists, binaries, per-program link libs, generated files, and maintenance checks for coreutils `src/`.
- **Important symbols/config:** program lists include `cu-progs.mk`; shared `LDADD`; per-target `*_SOURCES` and `*_LDADD`; generated artifacts (`version.*`, `coreutils.h`, `speedlist.h`, `primes.h`, `crctab.c`, filesystem magic headers); single-binary rules; `transform` rule for `ginstall`/`libstdbuf`.
- **Dependencies:** Autoconf substitutions (`@bin_PROGRAMS@`, feature libs), scripts (`dcgen`, `extract-magic`, `speedgen`), build compiler variables (`BUILD_CC`).
- **Integration role:** Central build orchestration connecting all listed source files into installable and internal binaries.
- **Risks:** High coupling; conditional libs/features can silently alter link/runtime behavior; generated-file rules depend on host tooling capabilities.
- **Study notes:** For any runtime behavior question, map utility to `*_SOURCES` and `*_LDADD` here first to understand compiled code path and optional libs.

## `sources/base-system/coreutils/src/logname.c`
- **Purpose:** Implements `logname` to print current login name.
- **Important symbols/config:** Uses `getlogin()` only (explicit POSIX note against fallback techniques).
- **Dependencies:** coreutils standard option parsing/diagnostics.
- **Integration role:** Small standalone command.
- **Risks:** `getlogin()` can fail in non-session/daemonized/container contexts; behavior is intentionally strict.
- **Study notes:** If investigating user-identity discrepancies, compare with `id`/`whoami` which use different identity sources.

## `sources/base-system/coreutils/src/longlong.h`
- **Purpose:** Large portability layer (from GMP) providing low-level multiword arithmetic macros and bit-ops across many architectures/compilers.
- **Important symbols/config:** Core macros `umul_ppmm`, `udiv_qrnnd`, `add_ssaaaa`, `sub_ddmmss`, `count_leading_zeros`, `count_trailing_zeros`; numerous arch-specific asm branches; generic C fallbacks.
- **Dependencies:** Requires caller-provided type macros (`UWtype`, `UDWtype`, etc.); optional GMP-native helper symbols (`mpn_*`).
- **Integration role:** Performance-critical arithmetic backend used by components needing efficient wide-integer operations.
- **Risks:** Extremely architecture/compiler-sensitive; macro side effects, inline asm constraints, and conditional feature macros can be brittle.
- **Study notes:** Treat as imported low-level substrate: review only active preprocessor path for target architecture instead of whole file.

## `sources/base-system/coreutils/src/ls-dir.c`
- **Purpose:** Selects `ls` runtime mode for `dir` variant.
- **Important symbols/config:** `enum ls_modes ls_mode = LS_MULTI_COL`.
- **Dependencies:** `ls.h` and shared `ls.c` logic.
- **Integration role:** One of the multi-binary frontends (`dir`) built from same core `ls` engine.
- **Risks:** Minimal; behavior depends on shared `ls` implementation.
- **Study notes:** Mode constants in these tiny wrappers determine default output style only.

## `sources/base-system/coreutils/src/ls-ls.c`
- **Purpose:** Selects normal `ls` runtime mode.
- **Important symbols/config:** `ls_mode = LS_LS`.
- **Dependencies:** `ls.h`/shared `ls` core.
- **Integration role:** Main `ls` frontend mode selector.
- **Risks:** Minimal standalone risk.
- **Study notes:** Compare with `ls-dir.c`/`ls-vdir.c` to see how one codebase exposes multiple command personalities.

## `sources/base-system/coreutils/src/ls-vdir.c`
- **Purpose:** Selects `vdir` runtime mode (long-format default).
- **Important symbols/config:** `ls_mode = LS_LONG_FORMAT`.
- **Dependencies:** `ls.h`/shared `ls` core.
- **Integration role:** `vdir` frontend alias of `ls` internals.
- **Risks:** Minimal in wrapper itself.
- **Study notes:** Useful pattern for program aliases: mode globals + shared implementation.

