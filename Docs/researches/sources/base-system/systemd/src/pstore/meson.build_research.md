# Research: sources/base-system/systemd/src/pstore/meson.build

Source group: `group-008777-ef283269217c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/pstore/meson.build`

- **Purpose**: Conditionally builds and installs the `systemd-pstore` helper within systemd when pstore support is enabled.
- **Build gate**: `if conf.get('ENABLE_PSTORE') != 1` then `subdir_done()`; this completely skips this subtree when feature is off.
- **Important symbols**:
  - `executables += [ libexec_template + { ... } ]` registers a libexec-style binary.
  - Binary name: `systemd-pstore`.
  - Source set: `pstore.c`.
- **Dependencies declared**: compile/link flags for compression libs: `liblz4_cflags`, `libxz_cflags`, `libzstd_cflags`.
- **Install behavior**: when `install_sysconfdir_samples` is true, installs `pstore.conf` into `pkgconfigfiledir` (sample/default config distribution path in systemd packaging flow).
- **Integration role**: ties runtime utility and config sample into systemd’s feature-flagged build system.
- **Risks / gotchas**:
  - Feature silently absent when `ENABLE_PSTORE` is off.
  - Dependency flag availability (`lz4/xz/zstd`) must match top-level detection logic.
- **Study notes**: confirm where `ENABLE_PSTORE` and `install_sysconfdir_samples` are set in higher-level meson files to understand distro/packaging defaults.

---

### `sources/base-system/systemd/src/pstore/pstore.c`

- **Purpose**: Reads kernel pstore crash logs from a source dir (default `/sys/fs/pstore`), logs them to journal, optionally archives them to disk (`/var/lib/systemd/pstore`), and optionally removes originals.
- **Core configuration state**:
  - `arg_storage` (`none|external|journal`), default `external`.
  - `arg_unlink` default `true`.
  - `arg_sourcedir`, `arg_archivedir` defaults above; overridable by exactly two CLI args.
  - Config file parsed via `config_parse_standard_file_with_dropins("systemd/pstore.conf", ...)`.
- **Important symbols / flow**:
  - `PStoreStorage` enum + lookup table/parser macros.
  - `PStoreEntry` / `PStoreList`: in-memory file metadata+contents.
  - `list_files()`: reads all entries with `read_full_virtual_file`.
  - `process_dmesg_files()`: reconstructs chunked dmesg streams by filename conventions:
    - EFI: `dmesg-efi-...` and `dmesg-efi_pstore-...`
    - ERST: `dmesg-erst-...`
  - `move_file()`: journal send (`sd_journal_sendv`), optional archival copy (`copy_file_atomic`), optional unlink.
  - `append_dmesg()`: appends chunk payload to `dmesg.txt` in computed archive subdir.
  - `run()`: parse args/config, early exit on `storage=none`, list/sort/process/move leftovers.
- **Dependencies**:
  - systemd internals: config parser, logging, file utils, sorting, memory helpers, string helpers.
  - `sd-journal` API for journal emission.
  - POSIX filesystem APIs (`opendir`, `open`, `write`, `unlink`).
- **Integration role**: acts as the pstore ingestion/retention bridge between kernel persistent crash storage, systemd journal, and optional long-term file archive.
- **Risks / edge cases**:
  - Parse errors in config are intentionally ignored (`(void) parse_config()`), so bad config may degrade silently.
  - Many per-file failures are logged and skipped; partial ingestion is possible.
  - `write()` in `append_dmesg()` checks short write and errors, but no retry loop.
  - Filename-pattern logic is backend-specific; unknown naming patterns fall back to generic handling.
  - If `arg_unlink=true` and archival copy fails, unlink is not reached in that path; but successful journal-only mode can still delete source entries by design.
- **Study notes**:
  - Trace how/when `systemd-pstore` is invoked (service unit/timer path not shown here).
  - Cross-check `pstore.conf(5)` and related unit files for operational timing and permissions.
  - Validate expected directory ownership/mode for `/var/lib/systemd/pstore` in packaging/runtime setup.

---

### `sources/base-system/systemd/src/pstore/pstore.conf`

- **Purpose**: Sample/default configuration for `systemd-pstore`; documents override model and compile-time defaults.
- **Important configuration keys** (`[PStore]`):
  - `Storage=external` (commented default in sample).
  - `Unlink=yes` (commented default in sample).
- **Override mechanism documented**:
  - Main file plus drop-ins under `/etc/systemd/pstore.conf.d/`.
  - Inspection command: `systemd-analyze cat-config systemd/pstore.conf`.
- **Integration role**: runtime policy input consumed by `parse_config()` in `pstore.c`.
- **Risks / gotchas**:
  - Sample is fully commented; effective behavior depends on built-in defaults unless admin sets values.
  - Misconfiguration may be tolerated without hard failure because parser errors are ignored by caller.
- **Study notes**: consult `pstore.conf(5)` for exact semantics of `Storage` modes and data-retention implications (`journal` vs `external` vs `none`).

