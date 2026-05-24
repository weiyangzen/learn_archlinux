# Research: sources/base-system/util-linux/misc-utils/copyfilerange.1.adoc

Source group: `group-009281-68e91803c8af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/misc-utils/.gitignore`
- **Purpose:** Ignore generated artifacts in `misc-utils` (manpages, systemd unit files, tmpfiles/sysusers files).
- **Important items:** `getopt.1`, `uuidd.*`, `lastlog2-*` entries indicate build-generated docs and service/config outputs.
- **Integration role:** Keeps source tree clean when build rules emit service/man files into this directory.
- **Risk/study note:** If generation paths change and ignore list is not updated, git status noise will reappear.

## FILE: `sources/base-system/util-linux/misc-utils/Makemodule.am`
- **Purpose:** Automake module defining how `misc-utils` binaries, tests, manpages, and generated headers are built.
- **Important symbols/config:** `BUILD_*` conditionals gate each utility; generated headers `errnos.h` and `syscalls.h`; `PATHFILES`, `tmpfiles_DATA`, `systemdsystemunit_DATA`.
- **Dependencies:** Internal libs (`libcommon.la`, `libblkid.la`, `libmount.la`, `libsmartcols.la`, etc.) plus optional system libs (`systemd`, `ncurses/tinfo`, `sqlite3`, `udev`, SELinux, pthread/realtime).
- **Integration role:** Central wiring between command sources and util-linux shared libraries/install targets.
- **Risks:** Feature matrix is large; mismatched configure flags can silently exclude tools or tests.

## FILE: `sources/base-system/util-linux/misc-utils/blkid.8.adoc`
- **Purpose:** User/admin manual for `blkid`, including lookup mode, probing mode, output formats, and config/env behavior.
- **Important config details:** Exit codes `0/2/4/8`, `--probe`, `--info`, `--match-*`, cache file behavior, `BLKID_CONF`, `BLKID_FILE`, `LIBBLKID_DEBUG`.
- **Dependencies noted:** `libblkid`, udev interactions, related tooling (`lsblk`, `findmnt`, `wipefs`).
- **Integration role:** Documents intended positioning: `blkid` as low-level/system-service oriented, with `lsblk` preferred for many user/script tasks.
- **Risk/study note:** Ambivalent-superblock behavior is security-sensitive and intentionally conservative.

## FILE: `sources/base-system/util-linux/misc-utils/blkid.c`
- **Purpose:** CLI frontend over libblkid with multiple modes: cache-based listing/search, evaluate-tag lookup, and low-level probing.
- **Important symbols/config:** output mode bitmask (`OUTPUT_*`), exit codes (`NOTFOUND=2`, `OTHER=4`, `AMBIVAL=8`), `struct blkid_control`, filters (`-u`, `-n`), JSON writer integration.
- **Dependencies:** `libblkid`, util-linux helpers (`strutils`, `optutils`, `jsonwrt`, `sysfs`, tty/nls/close/xalloc), `check_mount_point`.
- **Integration role:** Primary block metadata resolver used directly and by scripts/services; aligns behavior documented in `blkid.8`.
- **Risks:** Many mode interactions (`--probe`, `--info`, `--output`, filters) increase edge-case complexity; device-type filtering excludes unsupported nodes unless special UBI char-device mapping is detected.

## FILE: `sources/base-system/util-linux/misc-utils/cal.1.adoc`
- **Purpose:** Manual for calendar display utility with Gregorian/Julian reform controls, multi-month layouts, week numbering, and colorization.
- **Important options:** `--reform`, `--iso`, `-j`, `-w[=num]`, `-n/--months`, `-Y`, `-v`, `--color`.
- **Dependencies noted:** Locale for month/day names and first weekday; terminal-colors scheme integration.
- **Integration role:** Explains legacy-compatible behavior plus util-linux extensions (timestamp parsing, coloring, vertical mode).
- **Risk/study note:** Historical reform date defaults to British 1752; locale-specific historical reform dates are intentionally not implemented.

## FILE: `sources/base-system/util-linux/misc-utils/cal.c`
- **Purpose:** Implements `cal` rendering logic, date parsing, week calculations, reform-calendar behavior, and colored output.
- **Important symbols/config:** `struct cal_control`, `WEEK_NUM_*`, reform constants (`GB1752`, missing 11 days), `week_number()`, `day_in_week()`, `parse_reform_year()`.
- **Dependencies:** util-linux infra (`colors`, `timeutils`, `mbsalign`, `optutils`, `ttyutils`, `nls`), libc locale/time APIs.
- **Integration role:** Backend for documented `cal` modes (`-y/-Y/-3/-v/-w`, ISO/Julian/reform semantics).
- **Risks:** Calendar math around reform boundaries and ISO week edge years is subtle; high regression risk in date logic changes.

## FILE: `sources/base-system/util-linux/misc-utils/copyfilerange.1.adoc`
- **Purpose:** Manual for byte-range copying via `copy_file_range(2)`, including sparse/reflink use cases.
- **Important options:** positional ranges `src_off:dst_off:length`, `-r/--ranges` file input, `-v/--verbose`.
- **Dependencies noted:** Same-filesystem and filesystem capability constraints inherited from kernel syscall.
- **Integration role:** Exposes low-level copy primitive in scriptable CLI form with multiple range operations.
- **Risk/study note:** Clarifies kernel caveats; user expectations around cross-filesystem copies must be managed.

## FILE: `sources/base-system/util-linux/misc-utils/copyfilerange.c`
- **Purpose:** Parses range specs and executes iterative `copy_file_range()` operations on source/destination descriptors.
- **Important symbols/config:** `struct rangeitem`, `parse_range()`, `handle_range_files()`, fallback include `fileutils.h` for missing syscall support.
- **Dependencies:** util-linux parsing/helpers (`strtosize`, whitespace trim, xalloc, nls), kernel `copy_file_range`.
- **Integration role:** New misc utility (2025) complementing file-manipulation tools with reflink/sparse-aware transfers.
- **Risks:** Destination opened without truncation (`O_WRONLY|O_CREAT`) can preserve stale trailing data; range parsing is strict and exits on empty lines in range files.

## FILE: `sources/base-system/util-linux/misc-utils/enosys.1.adoc`
- **Purpose:** Manual for running a command under seccomp rules that force selected syscalls/ioctls to fail (default `ENOSYS`/`ENOTTY`).
- **Important options:** `-s/--syscall`, `-i/--ioctl`, `-l`, `-m`, `-d/--dump[=file]`.
- **Dependencies noted:** Requires platform seccomp functionality.
- **Integration role:** Testing tool for compatibility/fallback behavior against missing kernel features.
- **Risk/study note:** Behavior is intentionally intrusive; should be used in controlled test scenarios.

## FILE: `sources/base-system/util-linux/misc-utils/enosys.c`
- **Purpose:** Builds a BPF seccomp program at runtime, optionally dumps it, otherwise applies it then `execvp()` target command.
- **Important symbols/config:** generated `syscalls[]`/`errnos[]` from `syscalls.h` and `errnos.h`; `parse_block()` supports `name[:errno]`; `blocking_execve` special-case logic.
- **Dependencies:** linux seccomp/audit headers, `prctl`, util-linux seccomp helpers, list utilities, generated headers.
- **Integration role:** Consumes build-generated syscall/errno tables from `Makemodule.am`; acts as syscall-failure injection harness.
- **Risks:** BPF program size bounded by `BPF_MAXINSNS`; arch/ABI details (argument splitting, endianness) are correctness-critical.

## FILE: `sources/base-system/util-linux/misc-utils/exch.1.adoc`
- **Purpose:** Manual for atomic pathname exchange using `renameat2(..., RENAME_EXCHANGE)`.
- **Important behavior:** Two-path swap operation, minimal interface, standard help/version.
- **Dependencies noted:** Kernel/syscall support for `renameat2`.
- **Integration role:** Small wrapper utility exposing atomic exchange primitive to shell users.
- **Risk/study note:** Unsupported kernels return failure (`ENOSYS` path).

## FILE: `sources/base-system/util-linux/misc-utils/exch.c`
- **Purpose:** Implements `exch` CLI with libc `renameat2` or direct syscall fallback.
- **Important symbols/config:** `rename_exchange()` wrapper; compile-time guards `HAVE_RENAMEAT2` / `SYS_renameat2`.
- **Dependencies:** util-linux core helpers (`c.h`, `nls`) and kernel rename semantics.
- **Integration role:** Lightweight misc utility; no internal library coupling beyond common CLI boilerplate.
- **Risks:** Platform support variability; only argument count and syscall result are validated.

## FILE: `sources/base-system/util-linux/misc-utils/fadvise.1.adoc`
- **Purpose:** Manual for issuing `posix_fadvise(2)` hints to a file or fd.
- **Important options:** `-a/--advice`, `-o/--offset`, `-l/--length`, `-d/--fd`.
- **Dependencies noted:** Advice semantics delegated to kernel/filesystem.
- **Integration role:** Script-friendly wrapper for page-cache behavior hints.
- **Risk/study note:** Advice is non-binding; users may overestimate deterministic effects.

## FILE: `sources/base-system/util-linux/misc-utils/fadvise.c`
- **Purpose:** Parses advice/range input, opens file or uses provided fd, calls `posix_fadvise`.
- **Important symbols/config:** static advice map (`normal`, `sequential`, `random`, `noreuse`, `willneeded`, `dontneed`), returns success/failure by syscall return.
- **Dependencies:** util-linux parse/error helpers and libc `posix_fadvise`.
- **Integration role:** Minimal syscall wrapper consistent with util-linux option/help conventions.
- **Risks:** Advice keyword set is strict; invalid advice is fatal. No advanced validation of fd suitability beyond syscall response.

## FILE: `sources/base-system/util-linux/misc-utils/fincore.1.adoc`
- **Purpose:** Manual for reporting resident/cached file pages and related cache statistics.
- **Important options:** output shaping (`-o`, `--output-all`, `-J`, `-r`, `-n`), totals (`-c`), recursion (`-R`), syscall selection (`-C/--cachestat`).
- **Dependencies noted:** prefers `cachestat(2)`, falls back to `mincore(2)` unless forced.
- **Integration role:** Exposes memory residency diagnostics with script-friendly table/JSON output.
- **Risk/study note:** Default columns may change; docs explicitly advise fixed `--output` for stable automation.

## FILE: `sources/base-system/util-linux/misc-utils/fincore.c`
- **Purpose:** Collects cache residency stats per file/block-device and prints via libsmartcols.
- **Important symbols/config:** `struct fincore_control/state`, column registry (`infos[]`), fallback inline `cachestat` syscall definition, `mincore_fd()` windowed mapping.
- **Dependencies:** `libsmartcols`, optional `fts` recursion, blkdev size ioctl helper, util-linux formatting/parsing.
- **Integration role:** One of the richer misc-utils in data collection + structured output.
- **Risks:** Behavior diverges between `cachestat` and `mincore`; recursion/build features are compile-time dependent; output-column expansion increases compatibility surface.

## FILE: `sources/base-system/util-linux/misc-utils/findfs.8.adoc`
- **Purpose:** Manual for resolving `LABEL/UUID/PARTUUID/PARTLABEL` to device path.
- **Important behavior:** Accepts one `TAG=value`; if not in tag format, input is passed through unchanged (per doc).
- **Dependencies noted:** libblkid tag resolution.
- **Integration role:** Thin compatibility/admin helper adjacent to `blkid`/`lsblk`.
- **Risk/study note:** Exit codes are distinct (`0/1/2`) and used by scripts.

## FILE: `sources/base-system/util-linux/misc-utils/findfs.c`
- **Purpose:** Very small CLI around `blkid_evaluate_tag`.
- **Important symbols/config:** custom exit codes (`SUCCESS=0`, `NOT_FOUND=1`, `USAGE=2`), strict `argc == 2` check.
- **Dependencies:** libblkid + util-linux common i18n/error helpers.
- **Integration role:** Dedicated tag resolver binary, simpler than full `blkid`.
- **Risks:** Implementation expects exact usage; non-tag passthrough mentioned in manpage appears to depend on libblkid behavior.

## FILE: `sources/base-system/util-linux/misc-utils/findmnt-verify.c`
- **Purpose:** Verification engine for `findmnt --verify`, checking mount table correctness/usability.
- **Important symbols/config:** `verify_context`, warning/error emitters, checks for target/source/fstype/order/passno/swap options, supported-filesystem discovery from `/proc/filesystems` and modules metadata.
- **Dependencies:** `libmount`, `libblkid`, util-linux match/path helpers, optional systemd mtime check.
- **Integration role:** Called from `findmnt.c` to produce diagnostics and summary counts.
- **Risks:** Heuristic checks may warn on legitimate setups; relies on runtime system visibility/permissions and can report “cannot detect” when device access is restricted.

## FILE: `sources/base-system/util-linux/misc-utils/findmnt.8.adoc`
- **Purpose:** Comprehensive manual for querying mounted filesystems/fstab/mtab with filters, output modes, and polling.
- **Important options:** data source selectors (`--kernel`, `--fstab`, `--mtab`, `--tab-file`, `--task`), filters (`-S/-T/-t/-O/-Q`), output controls (`-o`, `-J`, `-P`, `-r`, `--tree`), `--verify`, `--poll`.
- **Dependencies noted:** libmount, libsmartcols behavior, optional experimental `listmount` syscall path.
- **Integration role:** Canonical user interface for mount table introspection in util-linux.
- **Risk/study note:** Default output is explicitly unstable for scripts; fixed column selection is recommended.

## FILE: `sources/base-system/util-linux/misc-utils/findmnt.c`
- **Purpose:** Main implementation of `findmnt`: parse options/filters, load mount tables, format output, verify, or poll for changes.
- **Important symbols/config:** large flag matrix (`FL_*`), column registry (`infos[]`), filter match plumbing, multiple table backends (`fstab/mtab/mountinfo/listmount`), poll diff engine.
- **Dependencies:** `libmount`, `libsmartcols`, `libblkid`, optional `libudev`, many util-linux helpers.
- **Integration role:** Central orchestration point; delegates verification to `findmnt-verify.c`.
- **Risks:** High combinatorial complexity in option interactions; subtle behavior around source/target swapping and tree/list mode auto-switching can surprise users and regress easily.

## FILE: `sources/base-system/util-linux/misc-utils/findmnt.h`
- **Purpose:** Shared interface for `findmnt` units.
- **Important symbols/config:** `FL_*` bit flags, `struct findmnt`, declarations for `is_listall_mode`, `get_next_fs`, `verify_table`.
- **Dependencies:** `libmount`/`libsmartcols` types via included usage context.
- **Integration role:** Contract between `findmnt.c` and `findmnt-verify.c`.
- **Risk/study note:** Flag additions must stay synchronized with parsing logic and behavior checks in both translation units.

## FILE: `sources/base-system/util-linux/misc-utils/getino.1.adoc`
- **Purpose:** Manual for printing inode IDs tied to pidfd or process namespaces.
- **Important options:** namespace selectors (`--pidfs`, `--*ns`), `-p/--print-pid`, PID or `PID:inode` input format.
- **Dependencies noted:** pidfs/pidfd kernel support, namespace ioctl support.
- **Integration role:** Utility for race-resistant process addressing (`PID:inode` workflows like `kill`).
- **Risk/study note:** Explicitly kernel-version-sensitive (pidfs introduction noted).

## FILE: `sources/base-system/util-linux/misc-utils/getino.c`
- **Purpose:** Parses PID specs and prints inode for pidfd or requested namespace fd.
- **Important symbols/config:** `getino_context`, operation enum (`GETINO_*`), namespace ioctl map (`ns_info[]`), exclusivity checks for namespace mode flags.
- **Dependencies:** util-linux pidfd/pid parsing helpers (`pidfd-utils.h`, `pidutils.h`, `strutils.h`, `optutils.h`), ioctl constants.
- **Integration role:** Newer misc tool (2025) leveraging pidfd infrastructure in util-linux.
- **Risks:** Hard dependency on kernel support for requested ioctls; failures are fatal per-item rather than soft warnings.

## FILE: `sources/base-system/util-linux/misc-utils/getopt-example.bash`
- **Purpose:** Demonstration script showing robust `getopt(1)` usage in Bash with short/long options and optional args.
- **Important symbols/config:** `getopt -o 'ab:c::' --long 'a-long,b-long:,c-long::'`, `eval set -- "$TEMP"`, quoted `"$@"`.
- **Dependencies:** GNU `getopt` behavior and Bash semantics.
- **Integration role:** Installed example data for users learning util-linux `getopt`.
- **Risk/study note:** Uses `eval`; correctness depends on keeping quoting exactly as shown.

## FILE: `sources/base-system/util-linux/misc-utils/getopt-example.tcsh`
- **Purpose:** tcsh equivalent of getopt example, demonstrating safe argument preservation and parsing loop.
- **Important symbols/config:** `getopt -s tcsh ...`, list handling with `argv:q`, `eval set argv=\($temp:q\)`.
- **Dependencies:** tcsh-specific quoting/list semantics plus GNU `getopt`.
- **Integration role:** Companion example for non-Bash shell users.
- **Risk/study note:** Subtle tcsh quoting behavior is the main learning point; small edits can break argument fidelity.

