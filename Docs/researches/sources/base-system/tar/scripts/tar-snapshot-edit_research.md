# Research: sources/base-system/tar/scripts/tar-snapshot-edit

Source group: `group-009193-95ce65764898`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/tar/scripts/Makefile.am`
- Purpose: Automake recipe that generates/install backup-related shell scripts from `.in` templates.
- Important symbols/configuration: `BACKUP_LIBEXEC_SCRIPTS_LIST`, `BACKUP_SBIN_SCRIPTS_LIST`, `libexec_SCRIPTS`, `sbin_SCRIPTS`, `EXTRA_DIST`, `CLEANFILES`, and `SED_CMD` token substitutions (`@libexecdir@`, `@sysconfdir@`, package/version metadata, `@DATE_FORMAT_OK@`).
- Dependencies: Automake/Autoconf substitution variables and `sed`.
- Integration role: Build-time bridge from templates (`backup*.in`, `restore.in`, `dump-remind.in`) to runnable installed scripts.
- Risks: `sed` replacement uses comma delimiters; unusual path values containing commas could mis-substitute. Generation depends on correct configure-time `@BACKUP_*@` and `@BACKUP_SED_COND@`.
- Study notes: Trace where `@BACKUP_SED_COND@` and `@DATE_FORMAT_OK@` are defined in configure logic.

### `sources/base-system/tar/scripts/backup-specs`
- Purpose: Sample site configuration consumed by backup scripts.
- Important symbols/configuration: `ADMINISTRATOR`, `TAR`, `RSH`, `RSH_COMMAND`, `VOLNO_FILE`, `TAPE_FILE`, `BLOCKING`, `BACKUP_DIRS`, `BACKUP_FILES`, `XLIST`, `SLEEP_TIME`, optional `DUMP_REMIND_SCRIPT`.
- Dependencies: External binaries (`tar`, `ssh/rsh`, `awk`) and tape device availability.
- Integration role: Primary runtime policy/input file for `backup.sh` (`$SYSCONFDIR/backup/backup-specs`).
- Risks: Defaults assume tape workflows and specific paths; remote execution/security posture depends on `RSH`/key setup; `BACKUP_DIRS/BACKUP_FILES` formatting errors will propagate into shell parsing.
- Study notes: Compare this sample with real deployment overrides in `dirs`/`files` list files.

### `sources/base-system/tar/scripts/backup.in`
- Purpose: Main backup driver CLI; schedules and executes full/incremental backups.
- Important symbols/configuration: Option parsing for `--level`, `--time`, `--force`, `--verbose`; runtime vars `DUMP_LEVEL`, `PREV_LEVEL`, `PREV_DATE`, `LOGFILE`; hooks `DUMP_BEGIN`/`DUMP_END`.
- Dependencies: Functions from `backup.sh`, plus `tar`, `mt`, `sed`, `expr`, `tee`, `mail`, remote shell.
- Integration role: Orchestrates per-filesystem and miscellaneous-file backup, log creation, tape init/status/rewind, and administrator report email.
- Risks: Heavy unquoted word-splitting (`set - ${BACKUP_DIRS}` etc.) can break on spaces/special chars; race between log existence check and `touch`; remote command status is acknowledged as unreliable with classic `rsh`.
- Study notes: Follow incremental state flow via `level_log_name temp` and `flush_level_log`.

### `sources/base-system/tar/scripts/backup.sh.in`
- Purpose: Shared shell library for backup/restore scripts (init, config loading, command wrappers, remote/local execution).
- Important symbols/configuration: Path vars (`CONFIGPATH`, `LOGPATH`, `REMOTEBACKUPDIR`), init routines (`init_common`, `init_backup`, `init_restore`), core helpers (`backup_host`, `remote_run`, `wait_time`, `level_log_name`), tape wrapper vars (`MT_*`).
- Dependencies: Root privileges, readable config file, POSIX shell tools (`date`, `awk`, `sed`, `hostname`, `mt`, `rsh/ssh`, `mail`).
- Integration role: Central runtime contract; `backup.in`, `restore.in`, and `dump-remind.in` source this file.
- Risks: `. $CONFIGFILE` executes arbitrary shell from config; dynamic command construction (`sh -c "$CMD"`, remote invocations) is sensitive to quoting/injection issues; many path vars are unquoted.
- Study notes: `#IF_DATE_FORMAT_OK` blocks are configure-time transformed and critical for portable `now()` behavior.

### `sources/base-system/tar/scripts/dump-remind.in`
- Purpose: Example `--info-script` helper to notify humans when a new tape volume is needed.
- Important symbols/configuration: Sources `backup.sh`, builds recipient list via `finger` parsing, sends two `sendmail` notifications around manual tape change prompt.
- Dependencies: `sendmail`, `finger`, terminal interaction, tar-provided environment (e.g., `TAR_VOLUME`), site mail setup.
- Integration role: Optional operator-in-the-loop notification hook referenced by `DUMP_REMIND_SCRIPT`.
- Risks: Highly site-specific parsing (GNU finger output assumptions); interactive `read` can block unattended runs; likely brittle invocation of `MT_REWIND`/`MT_OFFLINE` without explicit device argument.
- Study notes: Treat as template, not production-ready default.

### `sources/base-system/tar/scripts/restore.in`
- Purpose: Restore driver CLI that replays available backup levels for matching filesystems/files.
- Important symbols/configuration: `RESTORE_ALL`, `DUMP_LEVEL`, `PATTERN`, `restore_fs`, `restore_files`, and restore hooks `RESTORE_BEGIN`/`RESTORE_END`.
- Dependencies: `backup.sh` library, `tar` extraction path via `backup_host`, remote shell, `tee`.
- Integration role: Uses level log files to discover and apply incremental chain from selected level upward.
- Risks: Pattern handling uses shell `case` semantics (not regex despite `|` assembly), so matching behavior may surprise users; unquoted expansions in loops and command args can mis-handle whitespace/globs.
- Study notes: Verify restore correctness by inspecting how `LABEL` and `--listed` state are paired per level.

### `sources/base-system/tar/scripts/tar-snapshot-edit`
- Purpose: Perl maintenance tool for tar incremental snapshot files: inspect device IDs, replace device mappings, or validate field ranges.
- Important symbols/configuration: Snapshot parsers/writers for versions 0/1/2 (`read_incr_db_*`, `write_incr_db_*`), `-r` replacement (`interpret_dev`), `-c` checker (`choose_architecture`, `validate_integer_field`, `check_field_values`), optional backup `-b`.
- Dependencies: Perl with `Getopt::Std` and `Config`.
- Integration role: Operational repair/diagnostic utility for listed-incremental metadata portability issues.
- Risks: Architecture range table is limited/hardcoded; wrong `-a` selection can produce false diagnostics. `MAJ:MIN` conversion (`major*256+minor`) is simplistic for modern device encodings.
- Study notes: Useful companion to `tar --show-snapshot-field-ranges` for cross-host migrations.

### `sources/base-system/tar/scripts/tarcat`
- Purpose: Concatenate GNU tar multi-volume archives into one stream/file.
- Important symbols/configuration: `dump_type()` reads tar typeflag from 512-byte headers; skip logic for PAX (`g/x`) and multi-volume markers (`V`, `M`).
- Dependencies: `dd`, `tr`, `cut`, `cat`.
- Integration role: Post-processing utility to stitch split volumes before downstream extraction/analysis.
- Risks: Skip heuristics are format-fragile (script itself notes long-name failure risk); minimal input validation; behavior depends on expected header layout.
- Study notes: Good for controlled archival sets; validate output with `tar -tf` afterward.

### `sources/base-system/tar/scripts/xsparse.c`
- Purpose: Standalone utility to expand condensed sparse-file payloads extracted from GNU tar archives.
- Important symbols/configuration: Sparse map model (`struct sp_array`), header/map parsers (`read_xheader`, `read_map`, `get_var`), expander (`expand_sparse`), CLI flags `-n`, `-v`, `-x`.
- Dependencies: POSIX file APIs (`open`, `lseek`, `ftruncate`, `write`, `stat`) and GNU sparse xheader conventions (`GNU.sparse.*`).
- Integration role: Recovery tool when sparse files are extracted in condensed form, especially with PAX sparse formats.
- Risks: `get_var` realloc strategy leaks prior buffer pointers across iterations; dry-run path still calls `close(ofd)` with `ofd == -1`, which appears to be an error path hazard; strict parsing means malformed metadata aborts early.
- Study notes: Core correctness hinges on sparse map consistency (`numblocks`, `offset`, `numbytes`) and version handling (`major/minor`).

