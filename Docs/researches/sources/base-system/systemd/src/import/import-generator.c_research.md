# Research: sources/base-system/systemd/src/import/import-generator.c

Source group: `group-008655-f2325f128128`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/import/export-raw.c`
- Purpose: Asynchronous RAW exporter that reads a local raw image file and writes to an output fd, optionally compressed.
- Important symbols/configuration: `RawExport`, `raw_export_start()`, `raw_export_process()`, `reflink_snapshot()`, progress via `sd_notifyf("X_IMPORT_PROGRESS=...")`; fast paths when `COMPRESSION_NONE` (`reflink`, then `sendfile`).
- Dependencies: `sd-event`, compressor API, `reflink`, `sendfile`, xattr/time copy helpers.
- Integration role: Backend for CLI/D-Bus export flows; runs in event loop and reports completion through callback or `sd_event_exit`.
- Risks: Atomicity is best-effort (snapshot fallback may fail); nonblocking write/read loops rely on event scheduling; metadata copy is best-effort (errors ignored).
- Study notes: Good example of layered copy strategy: snapshot/reflink -> kernel zero-copy -> userspace compress/write loop.

## FILE: `sources/base-system/systemd/src/import/export-raw.h`
- Purpose: Public interface for raw export object lifecycle and start.
- Important symbols/configuration: `RawExport`, `RawExportFinished`, `raw_export_new()`, `raw_export_start()`, `raw_export_unref()`.
- Dependencies: `compress.h`, `shared-forward.h`.
- Integration role: Contract used by callers (`export.c`, likely daemon side too).
- Risks: Minimal; correctness depends on caller-provided fd/event lifecycle.
- Study notes: Tiny handle-based API mirroring other import/export modules.

## FILE: `sources/base-system/systemd/src/import/export-tar.c`
- Purpose: Asynchronous TAR exporter that tars a directory tree via child process, optionally compresses output stream.
- Important symbols/configuration: `TarExport`, `tar_export_start()`, `tar_export_process()`, `tar_export_finish()`, `import_fork_tar_c()`, `IMPORT_FOREIGN_UID` path via userns+mountfsd, btrfs snapshot attempt for atomic export.
- Dependencies: `sd-event`, btrfs helpers, compressor API, pidref/process helpers, import-common tar fork.
- Integration role: Backend for tar export command and import service export methods.
- Risks: Snapshot and quota probing are best-effort; child tar exit errors mapped to `-EPROTO`; foreign UID path adds mount/userns complexity.
- Study notes: Progress for tar export uses btrfs quota referenced bytes when available; otherwise no percentage output.

## FILE: `sources/base-system/systemd/src/import/export-tar.h`
- Purpose: Public interface for tar export object lifecycle and start.
- Important symbols/configuration: `TarExport`, `TarExportFinished`, `tar_export_new()`, `tar_export_start()`, `tar_export_unref()`.
- Dependencies: `compress.h`, `import-common.h`, `shared-forward.h`.
- Integration role: Shared API for CLI/daemon callers.
- Risks: None beyond caller misuse.
- Study notes: Signature includes `ImportFlags`, unlike raw export, because tar export needs UID/subvol behaviors.

## FILE: `sources/base-system/systemd/src/import/export.c`
- Purpose: CLI entrypoint for local export commands (`tar`, `raw`).
- Important symbols/configuration: `verb_export_tar`, `verb_export_raw`, `determine_compression_from_filename()`, `--format`, `--class`, `--system/--user`.
- Dependencies: image discovery (`image_find`), export backends (`export-tar`, `export-raw`), `import_allocate_event_with_signals()`.
- Integration role: User-facing wrapper that resolves image names/paths, opens output, runs exporter event loop.
- Risks: Writes to stdout for raw export without TTY guard (tar has explicit guard); compression auto-detection by filename can surprise if extension mismatches desired format.
- Study notes: `RUNTIME_SCOPE_USER` sets `IMPORT_FOREIGN_UID`, affecting tar export path behavior.

## FILE: `sources/base-system/systemd/src/import/import-common.c`
- Purpose: Shared low-level import/export helpers: tar child forking, OS-tree normalization, signal-enabled event allocation, foreign userns allocation, removal helpers.
- Important symbols/configuration: `import_fork_tar_x()`, `import_fork_tar_c()`, `import_mangle_os_tree_fd()`, `import_allocate_event_with_signals()`, `import_make_foreign_userns()`, `import_remove_tree()`.
- Dependencies: libarchive loader, namespace/capability/selinux helpers, pidref/process APIs, filesystem utilities.
- Integration role: Core substrate used by tar import/export and filesystem import paths.
- Risks: Tree mangling performs real directory rewrites/renames; foreign-UID cleanup depends on namespace setup; capability dropping and namespace calls can fail partially (some failures are logged+ignored).
- Study notes: OS-tree mangling heuristics are explicit and conservative (only single-child directory that itself is valid OS tree).

## FILE: `sources/base-system/systemd/src/import/import-common.h`
- Purpose: Shared import flags and common helper API declarations.
- Important symbols/configuration: `ImportFlags` enum with public/stable bits and private bits; masks such as `IMPORT_FLAGS_MASK_TAR`, `IMPORT_FLAGS_MASK_RAW`, and pull masks.
- Dependencies: `shared-forward.h`.
- Integration role: Central contract for all import/pull/export components.
- Risks: Public flag stability is required (“accessible via D-Bus, must stay stable”); mask misuse can enable unsupported behavior.
- Study notes: Helpful map for which operations honor which flags.

## FILE: `sources/base-system/systemd/src/import/import-fs.c`
- Purpose: CLI tool to import filesystem directory trees as images.
- Important symbols/configuration: `verb_import_fs`, options `--direct`, `--btrfs-subvol`, `--btrfs-quota`, `--sync`, progress callbacks `progress_path/progress_bytes`.
- Dependencies: btrfs snapshot/copy helpers, `copy_directory_at_full`, `install_file`, import-common tree mangling.
- Integration role: “Directory-in” import path, separate from tar/raw streaming.
- Risks: `--direct --force` can remove existing destination tree; copy is wrapped with signal blocking and interrupt handling, but still long-running/destructive.
- Study notes: Prefers btrfs snapshot/copy path with fallback flags for efficient import and progress sampling.

## FILE: `sources/base-system/systemd/src/import/import-generator.c`
- Purpose: systemd generator that turns kernel cmdline/credentials pull expressions into boot-time import service units.
- Important symbols/configuration: `parse_pull_expression()`, `Transfer`, `transfer_generate()`, cmdline keys `systemd.pull*`, credential `import.pull`, JSON payload sent via `varlinkctl ... io.systemd.Import.Pull`.
- Dependencies: proc-cmdline parser, credential decryption, EFI vars (`StubDeviceURL`), JSON builder/formatter, generator unit helpers.
- Integration role: Auto-provisions import jobs during boot/initrd without manual command invocation.
- Risks: Misconfigured expressions can schedule unexpected downloads; validation exists for URL/type/class/local name but operational policy still matters.
- Study notes: `bootorigin` rewrites remote URL from EFI `StubDeviceURL`; supports `file://` and network URLs.

## FILE: `sources/base-system/systemd/src/import/import-pubring.pgp`
- Purpose: Binary OpenPGP keyring asset (not C source).
- Important symbols/configuration: Not inspectable as text here; filename/content indicate bundled trusted public keys (multiple distro signing identities appear embedded).
- Dependencies: Used by signature verification codepaths elsewhere (not visible in this snippet set).
- Integration role: Trust anchor material for verifying downloaded/imported artifacts.
- Risks: Key staleness/rotation and trust scope management are operational risks; binary blob changes require careful provenance review.
- Study notes: Treat as data artifact; inspect with GPG tooling (`gpg --show-keys`) during deeper audit.

## FILE: `sources/base-system/systemd/src/import/import-raw.c`
- Purpose: Asynchronous raw-image importer from fd to file/block device with decompression autodetect, sparse writes, optional QCOW2 conversion.
- Important symbols/configuration: `RawImport`, `raw_import_start/process/finish`, `raw_import_open_disk()`, `raw_import_try_reflink()`, `raw_import_maybe_convert_qcow2()`, flags `IMPORT_DIRECT/IMPORT_CONVERT_QCOW2/IMPORT_SYNC`, `offset` and `size_max`.
- Dependencies: decompressor/compressor APIs, qcow2 utils, reflink/copy helpers, install-file logic.
- Integration role: Core raw ingest engine used by CLI and service paths.
- Risks: Direct mode with offsets can overwrite regions; `size_max` overflow/path limits enforced but caller must set correctly; QCOW2 conversion only in non-direct mode.
- Study notes: Efficient path: if uncompressed regular-file-to-regular-file and no offset/limit, tries reflink before stream decode/write.

## FILE: `sources/base-system/systemd/src/import/import-raw.h`
- Purpose: Public interface for raw import object lifecycle/start.
- Important symbols/configuration: `RawImport`, `RawImportFinished`, `raw_import_new()`, `raw_import_start()`.
- Dependencies: `import-common.h`, `shared-forward.h`.
- Integration role: Consumed by CLI (`import.c`) and daemon-side logic.
- Risks: Caller must pass valid flag subset/parameters (`offset` contract enforced in implementation).
- Study notes: Start API explicitly includes `offset` and `size_max`, unlike tar import.

## FILE: `sources/base-system/systemd/src/import/import-tar.c`
- Purpose: Asynchronous tar-image importer that decompresses incoming stream and feeds tar extractor child into destination tree/subvolume.
- Important symbols/configuration: `TarImport`, `tar_import_start/process/finish`, `tar_import_fork_tar()`, flags `IMPORT_BTRFS_SUBVOL`, `IMPORT_BTRFS_QUOTA`, `IMPORT_DIRECT`, `IMPORT_FOREIGN_UID`.
- Dependencies: tar fork helper (`import_fork_tar_x`), btrfs helpers, mountfsd/userns handling, install-file, os-tree mangling.
- Integration role: Core tar ingest engine for local import and potentially daemon path.
- Risks: Complex destination setup (subvolumes/userns/mountfsd); EPIPE from child maps to child-status probing but failures can be subtle; cleanup removes temp trees.
- Study notes: Decompression detection happens before tar child creation; avoids launching extractor until format known.

## FILE: `sources/base-system/systemd/src/import/import-tar.h`
- Purpose: Public interface for tar import object lifecycle/start.
- Important symbols/configuration: `TarImport`, `TarImportFinished`, `tar_import_new()`, `tar_import_start()`.
- Dependencies: `import-common.h`, `shared-forward.h`.
- Integration role: Shared API for command/daemon call sites.
- Risks: Minimal in header itself.
- Study notes: Compact handle API consistent with raw import/export families.

## FILE: `sources/base-system/systemd/src/import/import.c`
- Purpose: CLI entrypoint for local tar/raw import from file or stdin.
- Important symbols/configuration: `verb_tar`, `verb_raw`, `normalize_local()`, `open_source()`, options for force/direct/read-only/btrfs/qcow2/sync/class/runtime, raw-only `--offset`/`--size-max`.
- Dependencies: import backends (`import-raw`, `import-tar`), image discovery/root picking, event+signal setup from import-common.
- Integration role: User-facing importer executable that orchestrates backend engines.
- Risks: Relative local paths in direct mode are rooted under chosen image root; destructive behaviors with `--force`/`--direct` depend on caller intent.
- Study notes: Environment overrides (`SYSTEMD_IMPORT_BTRFS_SUBVOL`, `..._QUOTA`, `..._SYNC`) alter defaults before argument parsing.

## FILE: `sources/base-system/systemd/src/import/importctl.c`
- Purpose: D-Bus client for import service (`org.freedesktop.import1`) covering pull/import/export/list/cancel workflows.
- Important symbols/configuration: verbs `pull-*`, `import-*`, `export-*`, `list-transfers`, `list-images`, `cancel-transfer`; `transfer_image_common()` subscribes to `Transfer` signals (`LogMessage`, `ProgressUpdate`, `TransferRemoved`).
- Dependencies: sd-bus/sd-event, polkit agent, table/json formatting, URL/OCI validators, image class helpers.
- Integration role: Main operational frontend for asynchronous managed transfers via `systemd-importd`.
- Risks: Ctrl-C intentionally detaches and leaves transfer running; class defaults must be explicit (or command errors); legacy/new DBus method fallback paths add compatibility branching.
- Study notes: Uses “Ex” methods when available for richer class/flag semantics, with fallback for older daemon APIs.

