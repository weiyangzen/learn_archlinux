# Research: sources/base-system/util-linux/misc-utils/uuidd-tmpfiles.conf.in

Source group: `group-009283-99ba3004c994`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/misc-utils/namei.c`
- **Purpose:** Implements `namei(1)` path decomposition, metadata display, and optional symlink following/mountpoint detection.
- **Important symbols/config:** `struct namei`; flags `NAMEI_*`; `add_namei()`, `follow_symlinks()`, `print_namei()`; `MAXSYMLINKS`; optional SELinux via `HAVE_LIBSELINUX`.
- **Dependencies/integration:** Uses util-linux helpers (`idcache`, `xstrmode`, i18n, xalloc) and POSIX syscalls (`lstat`, `readlink`, `stat`); wired to CLI options `-m/-o/-x/-n/-v/-Z`.
- **Risks/study notes:** Symlink expansion is list-splicing and can grow quickly; truncation risk if `readlink()` hits `PATH_MAX`; mountpoint heuristic (`st_dev`/`st_ino`) should be validated on unusual filesystems.

## `sources/base-system/util-linux/misc-utils/pipesz.1.adoc`
- **Purpose:** Man page for `pipesz(1)` describing pipe/FIFO buffer inspection and resizing.
- **Important symbols/config:** Documents `--get`, `--set`, `--file`, `--fd`, `--check`, `--quiet`, `--verbose`, defaults from `/proc/sys/fs/pipe-max-size`.
- **Dependencies/integration:** Ties behavior to kernel `fcntl(F_GETPIPE_SZ/F_SETPIPE_SZ)` and `ioctl(FIONREAD)`; examples explain pipeline usage.
- **Risks/study notes:** Semantics are intentionally lenient unless `--check`; keep docs synchronized with default stdin/stdout special-cases in `pipesz.c`.

## `sources/base-system/util-linux/misc-utils/pipesz.c`
- **Purpose:** CLI utility to set/get pipe buffer sizes on FDs/files and optionally exec a command.
- **Important symbols/config:** Global opts (`opt_get`, `opt_size`, `opt_check`, etc.); macros `check/checkx`; operations `do_get()`, `do_set()`, `set_size_default()`.
- **Dependencies/integration:** Uses util-linux parsing/usage helpers plus kernel interfaces `fcntl`, `ioctl(FIONREAD)`, and `/proc/sys/fs/pipe-max-size`.
- **Risks/study notes:** `open(path, O_RDONLY)` on FIFOs may block; default “continue on errors” is good for pipelines but can hide failures unless `--check`/`--verbose`.

## `sources/base-system/util-linux/misc-utils/rename.1.adoc`
- **Purpose:** Man page for util-linux `rename` (substring replacement in filenames, plus symlink/copy modes).
- **Important symbols/config:** Options `--all`, `--last`, `--symlink`, `--copy`, overwrite controls (`-o/-i/-n`), explicit warning section, exit status contract.
- **Dependencies/integration:** Specifies behavior implemented in `rename.c`, including edge cases (empty substring, `/` in patterns, tty interactive mode).
- **Risks/study notes:** Safety depends on user-selected overwrite guards; docs correctly emphasize destructive potential and backups.

## `sources/base-system/util-linux/misc-utils/rename.c`
- **Purpose:** Implements `rename(1)` with replace-first/all/last behavior, symlink-target mode, and copy mode.
- **Important symbols/config:** `string_replace()`, `find_initial_replace()`, `do_file()`, `do_symlink()`, `do_copy()`, `ask()`; globals `all`, `last`, `tty_cbreak`; exit codes incl. partial-success.
- **Dependencies/integration:** Uses util-linux helpers (`ul_basename`, `ul_copy_file`, `rpmatch`, `err_exclusive_options`) and filesystem syscalls (`lstat`, `rename`, `symlink`, `unlink`).
- **Risks/study notes:** Complex edge handling around empty `from`, interactive prompts, and symlink behavior; copy mode preserves permission bits only (not ownership/timestamps/xattrs) by design.

## `sources/base-system/util-linux/misc-utils/test_uuidd.c`
- **Purpose:** Stress test for UUID uniqueness across many processes/threads using shared memory.
- **Important symbols/config:** Tunables `nprocesses`, `nthreads`, `nobjects`, `loglev`; shared `object_t`; workflow `allocate_segment()` → fork → thread UUID generation → sort/duplicate check.
- **Dependencies/integration:** Uses libuuid (`uuid_generate_time`, `uuid_compare`) plus SysV SHM and pthreads; intended to validate `uuidd`/libuuid runtime behavior.
- **Risks/study notes:** Very large SHM footprint; heavy concurrency; indexing logic (`obj->idx = th->index + i`) looks suspicious for intended absolute index reporting and is worth auditing.

## `sources/base-system/util-linux/misc-utils/uuidd-sysusers.conf.in`
- **Purpose:** systemd-sysusers template to create `uuidd` service account.
- **Important symbols/config:** `u@SYSTEMD_USER_LOCK@ uuidd ... @localstatedir@/lib/libuuid`.
- **Dependencies/integration:** Installed by packaging/build system; consumed by `systemd-sysusers` to provision daemon user/home-like state path.
- **Risks/study notes:** Token substitution correctness (`@...@`) is essential; mismatch breaks service ownership expectations.

## `sources/base-system/util-linux/misc-utils/uuidd-tmpfiles.conf.in`
- **Purpose:** systemd-tmpfiles template to create runtime/state directories for `uuidd`.
- **Important symbols/config:** Creates `@runstatedir@/uuidd` and `@localstatedir@/lib/libuuid` with mode `2775`, owner/group `uuidd`.
- **Dependencies/integration:** Aligns with daemon socket/pid/clock state paths and unit sandbox permissions.
- **Risks/study notes:** Directory modes and ownership must match service hardening and libuuid write requirements.

## `sources/base-system/util-linux/misc-utils/uuidd.8.adoc`
- **Purpose:** Man page for `uuidd(8)` daemon and client/test modes.
- **Important symbols/config:** Describes `--cont-clock`, socket activation, kill/test options, timeout, pid/socket path options.
- **Dependencies/integration:** Documents interplay with libuuid and systemd socket activation model.
- **Risks/study notes:** `--cont-clock` range and units are subtle; keep doc aligned with parser behavior in `uuidd.c`.

## `sources/base-system/util-linux/misc-utils/uuidd.c`
- **Purpose:** Combined UUID daemon server and client utility implementing local AF_UNIX protocol.
- **Important symbols/config:** Context structs `uuidd_cxt_t`, `uuidd_options_t`; protocol ops (`UUIDD_OP_*`); `call_daemon()`, `server_loop()`, `create_socket()`, `parse_cont_clock()`.
- **Dependencies/integration:** Depends on libuuid internals (`__uuid_generate_time_cont`, `__uuid_generate_random`), util-linux helpers, signalfd/poll, optional systemd `sd_listen_fds`.
- **Risks/study notes:** Critical IPC codepath; review response packing/unpacking carefully (bulk reply copy direction in `call_daemon()` appears error-prone); host-endian binary protocol is local-only but tightly coupled.

## `sources/base-system/util-linux/misc-utils/uuidd.rc.in`
- **Purpose:** SysV init script template for starting/stopping `uuidd`.
- **Important symbols/config:** Sets daemon path, run/state dirs, pidfile, and `start|stop|status|restart` actions.
- **Dependencies/integration:** Legacy init integration; manually ensures directories and ownership before daemon start.
- **Risks/study notes:** Coexists with systemd units; distro packaging should avoid conflicting service managers.

## `sources/base-system/util-linux/misc-utils/uuidd.service.in`
- **Purpose:** systemd service unit template for `uuidd` daemon process.
- **Important symbols/config:** `ExecStart ... --socket-activation --cont-clock`; `User/Group=uuidd`; hardening directives (`ProtectSystem=strict`, `MemoryDenyWriteExecute`, syscall filter).
- **Dependencies/integration:** Requires `uuidd.socket`; relies on tmpfiles/sysusers for writable state path.
- **Risks/study notes:** Hardening is strict; any future path changes need matching `ReadWritePaths`.

## `sources/base-system/util-linux/misc-utils/uuidd.socket.in`
- **Purpose:** systemd socket unit template activating `uuidd` on demand.
- **Important symbols/config:** `ListenStream=@runstatedir@/uuidd/request`.
- **Dependencies/integration:** Paired with `uuidd.service` (`Requires=`/`Also=`), and with libuuid’s expected socket path.
- **Risks/study notes:** Socket path must stay consistent with compiled libuuid defaults or client calls fail.

## `sources/base-system/util-linux/misc-utils/uuidgen.1.adoc`
- **Purpose:** Man page for `uuidgen(1)` covering random/time/hash UUID generation.
- **Important symbols/config:** Options for v1/v4/v6/v7 and hash modes (`--md5/--sha1` + `--namespace` + `--name`), plus `--count` and `--hex`.
- **Dependencies/integration:** Documents libuuid behavior and namespace alias support (`@dns/@url/@oid/@x500`).
- **Risks/study notes:** Hash mode requires strict option combinations; doc includes RFC placeholders (`RFC XXXX`) that may need cleanup.

## `sources/base-system/util-linux/misc-utils/uuidgen.c`
- **Purpose:** Implements `uuidgen` CLI and validation for all supported generation modes.
- **Important symbols/config:** `do_type`, `count`, `unhex()`, namespace/name checks, `uuid_get_template()`, `uuid_generate_*` family including v6/v7.
- **Dependencies/integration:** libuuid API + util-linux option exclusivity framework and i18n.
- **Risks/study notes:** Option matrix is strict and mostly enforced well; `--hex` parsing rejects odd-length/invalid hex; count only meaningful for non-hash generation semantics.

## `sources/base-system/util-linux/misc-utils/uuidparse.1.adoc`
- **Purpose:** Man page for `uuidparse(1)` table/JSON parser of UUID variant/type/time metadata.
- **Important symbols/config:** Output controls `--json`, `--raw`, `--noheadings`, `--output`.
- **Dependencies/integration:** Maps to smartcols-backed output in `uuidparse.c`.
- **Risks/study notes:** Terminology must track newly supported UUID types (v6/v7/vendor) as implementation evolves.

## `sources/base-system/util-linux/misc-utils/uuidparse.c`
- **Purpose:** Parses UUIDs from args/stdin, decodes variant/type/timestamp, and prints via libsmartcols.
- **Important symbols/config:** Column enums/metadata, `fill_table_row()`, `column_name_to_id()`, `print_output()`, control flags for JSON/raw/headings.
- **Dependencies/integration:** libuuid (`uuid_parse`, `uuid_variant`, `uuid_type`, `uuid_time`) + libsmartcols formatting.
- **Risks/study notes:** Uses static `libscols_line *ln` in row filler (works single-threaded but unnecessary static); input parsing via `scanf` is minimalistic and whitespace-delimited only.

## `sources/base-system/util-linux/misc-utils/waitpid.1.adoc`
- **Purpose:** Man page for `waitpid(1)` utility that waits on arbitrary non-child processes.
- **Important symbols/config:** PID or `PID:inode`, timeout, allow-already-exited, count-limited waiting, exit code `3` for timeout.
- **Dependencies/integration:** Documents pidfd-based behavior and relation to `getino(1)`.
- **Risks/study notes:** `-c` vs `-e` interaction is constrained (also enforced in code).

## `sources/base-system/util-linux/misc-utils/waitpid.c`
- **Purpose:** Waits for process termination using pidfds + epoll + optional timerfd timeout.
- **Important symbols/config:** `process_info`, `waitpid_control`, `open_pidfds_or_err()`, `add_listeners()`, `wait_for_exits()`, `TIMEOUT_SOCKET_IDX`.
- **Dependencies/integration:** Linux pidfd utilities (`pidfd_open`, inode validation helpers), `epoll`, `timerfd`, util-linux parsers.
- **Risks/study notes:** Kernel feature dependency is explicit (`err_nosys` paths); skipped exited PIDs with `-e` reduce active listeners, so `-c` semantics rely on active set after filtering.

## `sources/base-system/util-linux/misc-utils/whereis.1.adoc`
- **Purpose:** Man page for `whereis(1)` command/source/man locator.
- **Important symbols/config:** Search masks (`-b/-m/-s`), unusual mode `-u`, custom path lists `-B/-M/-S` with required `-f`, glob mode `-g`, effective-path listing `-l`.
- **Dependencies/integration:** Explains hardcoded paths plus `$PATH`/`$MANPATH` influence.
- **Risks/study notes:** Cumulative/resettable mask behavior is nontrivial and should stay aligned with manual parser logic in code.

## `sources/base-system/util-linux/misc-utils/whereis.c`
- **Purpose:** Implements `whereis` with custom directory list construction and filename matching.
- **Important symbols/config:** `wh_dirlist`, type masks (`BIN_DIR`, `MAN_DIR`, `SRC_DIR`), static path tables, `lookup()`, `filename_equal()`, custom argv parser.
- **Dependencies/integration:** Uses canonicalization and debug framework; optional `fnmatch` for glob mode.
- **Risks/study notes:** Manual option parsing is more fragile than `getopt_long`; matching rules are legacy and nuanced (manpage compression suffix stripping, `s.` source prefixes).

## `sources/base-system/util-linux/misc-utils/wipefs.8.adoc`
- **Purpose:** Man page for `wipefs(8)` listing/erasing filesystem/RAID/PT signatures.
- **Important symbols/config:** `--all`, `--offset`, `--types`, `--backup`, `--force`, `--lock`, output controls (`--json`, `--output`, `--parsable`).
- **Dependencies/integration:** Describes libblkid-visible signatures and partition table reread behavior.
- **Risks/study notes:** Destructive operation; docs correctly warn about nested PT handling and recommend explicit output columns for scripts.

## `sources/base-system/util-linux/misc-utils/wipefs.c`
- **Purpose:** Implements signature discovery and optional erasure on block devices/files using libblkid probes.
- **Important symbols/config:** `wipe_desc`, `wipe_control`, probe pipeline (`new_probe()`, `get_desc_for_probe()`, `read_offsets()`, `do_wipe()`), output via libsmartcols.
- **Dependencies/integration:** libblkid for signature metadata/wipe operations, blkdev locking, optional `BLKRRPART` ioctl reread, util-linux parsing helpers.
- **Risks/study notes:** High-impact destructive path; force/locking semantics are critical; multi-signature scanning uses hide/step-back logic that is subtle and worth regression tests around filtered wipes (`-t`/`-o`).

