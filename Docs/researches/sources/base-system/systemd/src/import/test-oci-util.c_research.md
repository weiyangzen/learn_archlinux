# Research: sources/base-system/systemd/src/import/test-oci-util.c

Source group: `group-008657-2732a04564f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `pull-tar.c`
- **Purpose**: Implements asynchronous TAR image pull workflow for `systemd-import` (download, optional verification assets, extraction/finalization, optional local clone and `.nspawn` settings handling).
- **Important symbols/config**:
  - `TarPull` state object: owns event loop/curl glue, jobs (`tar/checksum/signature/settings`), paths, userns/tree fds, tar child pid, progress ratelimit.
  - `TarProgress` + `tar_pull_report_progress()`: aggregates multi-job progress and emits `sd_notify("X_IMPORT_PROGRESS=...")`.
  - `tar_pull_start()`: validates mode combinations, creates jobs, configures checksum behavior, starts all jobs.
  - `tar_pull_job_on_finished()`: main completion gate; verifies, waits for tar child, mangles tree, installs final image/settings, makes local copy.
  - `tar_pull_job_on_open_disk_tar()/..._settings()`: prepare destination fd(s), including foreign-UID path via `mountfsd`.
- **Dependencies**:
  - Pull framework: `pull-job`, `pull-common`, verification helpers.
  - Runtime/event/network: `sd-event`, `curl-util`, `sd-daemon`.
  - Filesystem/image ops: `install_file`, `btrfs-util`, `copy`, `rm-rf`, `import_*` helpers, `mountfsd` varlink path for foreign UID.
- **Integration role**: Core TAR backend used by CLI/import service to materialize image trees with policy flags (`IMPORT_DIRECT`, `IMPORT_PULL_SETTINGS`, `IMPORT_FOREIGN_UID`, `IMPORT_PULL_KEEP_DOWNLOAD`, `IMPORT_SYNC`, etc.).
- **Risks**:
  - Complex flag matrix; subtle invalid combinations or behavior drift likely.
  - Error-path complexity around temp paths, pid lifecycle, and optional jobs.
  - Foreign UID + `mountfsd` path has higher operational fragility.
  - Progress weighting is heuristic (not byte-accurate) and may confuse UX expectations.
- **Study notes**:
  - Trace lifecycle by callbacks: `start -> on_open_disk -> on_progress -> on_finished`.
  - Compare direct vs non-direct mode branches carefully.
  - Focus on idempotency path (`etag_exists`) and settings synchronization semantics.

### `pull-tar.h`
- **Purpose**: Public interface for TAR puller.
- **Important symbols/config**:
  - Opaque `TarPull`.
  - Callback type `TarPullFinished(TarPull*, int error, void*)`.
  - API: `tar_pull_new()`, `tar_pull_start()`, `tar_pull_unref()`.
- **Dependencies**: `import-common.h`, `import-util.h`, shared forward decls.
- **Integration role**: Contract consumed by `pull.c` and potentially import daemon paths.
- **Risks**: Minimal here; correctness depends on caller respecting flag/verify constraints in `tar_pull_start`.
- **Study notes**: Header intentionally small; semantics live in `pull-tar.c`.

### `pull.c`
- **Purpose**: CLI frontend/dispatcher for image pulling commands (`tar`, `raw`, `oci`), option/env parsing, defaults, and event-loop execution.
- **Important symbols/config**:
  - Global defaults: `arg_verify=IMPORT_VERIFY_SIGNATURE`; `arg_import_flags` enables settings/roothash/verity/btrfs/sync by default.
  - `normalize_local()`: validates target naming/path rules by mode.
  - `verb_tar()/verb_raw()/verb_oci()`: construct pull objects, start pulls, run `sd_event_loop`.
  - `parse_argv()`: large policy surface for flags (`--direct`, `--verify`, `--keep-download`, class/scope, offsets, etc.) and inter-option constraints.
  - `parse_env()`: env overrides for btrfs/sync knobs.
- **Dependencies**: option parser/verbs framework, image discovery/utilities, three backend pullers (`pull-tar/raw/oci`), event/signals.
- **Integration role**: User-facing orchestration layer mapping CLI policy to backend flag masks (`IMPORT_PULL_FLAGS_MASK_*`).
- **Risks**:
  - Many coupled switches; regression risk in validation logic.
  - Behavior differs by image class/runtime scope (`IMPORT_FOREIGN_UID`, auto settings/keep-download).
  - Literal checksum mode disables associated downloads; easy to misconfigure if changed.
- **Study notes**:
  - Read `parse_argv()` as authoritative behavior spec.
  - Track how defaults are mutated by class/scope and `--direct`.

### `qcow2-util.c`
- **Purpose**: Detects QCOW2 and converts QCOW2 images to raw by parsing metadata/tables and copying/decompressing clusters.
- **Important symbols/config**:
  - `Header` layout + macros (`HEADER_*`) define parsed fields and derived geometry.
  - `verify_header()`: strict format guards (magic/version, cluster bits, unsupported encryption/features).
  - `normalize_offset()`: interprets L1/L2 entries, hole/zero/compressed semantics.
  - `copy_cluster()` and `decompress_cluster()`: data-path operations.
  - `qcow2_convert()`: full conversion loop over L1/L2 tables; pre-sizes raw output.
  - `qcow2_detect()`: magic check.
- **Dependencies**: endian helpers, zlib raw decompression wrapper, copy/reflink utility.
- **Integration role**: Backend utility for pull/import flows that optionally convert QCOW2 to raw.
- **Risks**:
  - Malformed image handling is critical; many bounds/size assumptions.
  - Only versions 2/3, no encryption, no incompatible feature bits: unsupported images fail hard.
  - Full-file random I/O and per-cluster ops may be slow on large images.
- **Study notes**:
  - Validate offset/size math against QCOW2 spec when modifying.
  - Compression path uses `wbits=-12`; preserve compatibility carefully.

### `qcow2-util.h`
- **Purpose**: Public declarations for QCOW2 helpers.
- **Important symbols/config**: `qcow2_detect(int fd)`, `qcow2_convert(int qcow2_fd, int raw_fd)`.
- **Dependencies**: none beyond standard inclusion.
- **Integration role**: Small API surface used by tests and import pipeline.
- **Risks**: None in header itself.
- **Study notes**: Keep API stable; semantics are error-code based (`<0` errno-style).

### `test-oci-util.c`
- **Purpose**: Unit test for URL escaping behavior used by OCI utilities.
- **Important symbols/config**:
  - `test_urlescape_one()` helper.
  - `TEST(urlescape)` cases include null/empty/control chars/UTF-8.
- **Dependencies**: `tests.h`, `oci-util.h`.
- **Integration role**: Guards escaping correctness for OCI URL/path construction.
- **Risks**: Narrow scope; does not cover full OCI parsing/transport paths.
- **Study notes**: Useful as character-encoding expectations reference.

### `test-qcow2.c`
- **Purpose**: Simple CLI-style test harness for `qcow2_convert`.
- **Important symbols/config**:
  - Requires exactly two args: source qcow2 and destination raw.
  - Opens files, invokes converter, logs failure.
- **Dependencies**: `qcow2-util`, logging/test helpers, fd utilities.
- **Integration role**: Manual/integration verification tool for converter behavior.
- **Risks**: Minimal assertions; primarily success/failure, no content verification.
- **Study notes**: Pair with known fixtures and checksum comparisons for stronger validation.

### `test-tar.c`
- **Purpose**: Test harness for tar create/extract wrappers (`tar_c`, `tar_x`) with SELinux flag.
- **Important symbols/config**:
  - Mode args: `-c <output> <input-dir>` or `-x <input-tar> <output-dir>`.
  - Dynamically loads libarchive via `dlopen_libarchive`.
  - Uses `TAR_SELINUX`.
- **Dependencies**: `tar-util`, `libarchive-util`, logging/main/test utilities.
- **Integration role**: Validates archive wrapper plumbing and basic filesystem interactions.
- **Risks**:
  - Not a deep semantic test (permissions/xattrs/content roundtrip not explicitly checked here).
  - Depends on runtime libarchive availability.
- **Study notes**: Good smoke test entrypoint; extend with fixture-based roundtrip checks for stronger coverage.

