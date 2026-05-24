# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/local/export_windows.go

Source group: `group-033569-ba4b0e5dee56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/local/export.go`
- **Purpose**: Implements BuildKit’s `local` exporter instance lifecycle (`New`, `Resolve`, `Export`) and streams built filesystem content back to the client session directory.
- **Important symbols/config**:
  - `Opt{SessionManager}`: required to find the client session/caller.
  - `localExporterInstance.opts` (`CreateFSOpts`): parsed exporter attrs (epoch/platform split/attestation prefix).
  - `Export(...)`: main orchestration; validates platform mapping, computes epoch fallback, parallelizes per-platform export.
  - `NewProgressHandler(...)`: throttled progress writer (`rate.Every(100ms)`), emits transfer status.
- **Dependencies**:
  - BuildKit core: `cache`, `exporter`, `session`, `filesync`, `exptypes`, `epoch`, `progress`.
  - Concurrency/rate: `errgroup`, `x/time/rate`.
  - FS helpers: `fsutil`, `fstypes`.
- **Integration role**:
  - Bridges solver output refs (`inp.Ref`/`inp.Refs`) to `CreateFS(...)` and `filesync.CopyToCaller(...)`.
  - Supports multi-platform exports with optional split subdirs; otherwise enforces duplicate-path safety across platforms.
- **Risks/edge cases**:
  - Session lookup uses a 5s timeout context; slow/unavailable session can fail export early.
  - If multi-ref metadata lacks platform mapping key, export aborts.
  - Duplicate file paths across platforms fail when split disabled.
  - Per-platform goroutines share `visitedPath` map with mutex; correctness depends on walk detecting all conflicts.
- **Study notes**:
  - `UsePlatformSplit(isMap)` defaults to splitting only when exporting platform map.
  - Platform IDs are sanitized (`/` -> `_`) when used as directory names.
  - `Export` returns no result metadata (`nil,nil,nil,nil`), so this exporter is side-effect oriented (client file transfer).

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/local/export_unix.go`
- **Purpose**: Unix implementation of `fsWalk` wrapper.
- **Important symbols/config**:
  - `fsWalk(ctx, fs, s, walkFn)` directly calls `fs.Walk`.
- **Dependencies**:
  - `io/fs` `WalkDirFunc`, `github.com/tonistiigi/fsutil`.
- **Integration role**:
  - Provides platform-specific indirection used by `export.go` duplicate-path scan.
- **Risks/edge cases**:
  - No privilege elevation path; failures come directly from filesystem access constraints.
- **Study notes**:
  - Controlled by build tag `!windows`.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/local/export_windows.go`
- **Purpose**: Windows implementation of `fsWalk` with elevated privilege.
- **Important symbols/config**:
  - Wraps walk with `winio.RunWithPrivilege(winio.SeBackupPrivilege, ...)`.
- **Dependencies**:
  - `github.com/Microsoft/go-winio`, `github.com/tonistiigi/fsutil`.
- **Integration role**:
  - Same call site as Unix version, but adds Windows-specific access handling for special files.
- **Risks/edge cases**:
  - Privilege acquisition failure blocks walk.
  - Elevated privilege use is sensitive; behavior differs from Unix and may mask permission parity assumptions.
- **Study notes**:
  - Comment references BuildKit issue context (`Ref #4994`) explaining why backup privilege is needed.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/local/fs.go`
- **Purpose**: Builds the exportable filesystem view (`CreateFS`) from a ref, applying metadata transforms and optional attestation file generation/merge.
- **Important symbols/config**:
  - Exporter attrs:
    - `keyAttestationPrefix` (`attestation-prefix`)
    - `keyPlatformSplit` (`platform-split`)
  - `CreateFSOpts`:
    - `Epoch` (mtime normalization)
    - `AttestationPrefix`
    - `PlatformSplit` override + `UsePlatformSplit(isMap)` defaulting behavior.
  - `Load(opt)` parses known attrs and returns unrecognized attrs map.
  - `CreateFS(...)`:
    - Mounts ref (or temp dir for nil ref), wraps with `fsutil.NewFilterFS`.
    - UID/GID remap via `IdentityMapping.ToContainer`.
    - Applies epoch mtime normalization.
    - Filters/unbundles attestations, builds in-toto statements, merges them via `staticfs.NewMergeFS`.
- **Dependencies**:
  - BuildKit internals: `cache`, `snapshot`, `session`, `attestation`, `result`, `epoch`, `staticfs`.
  - Provenance formats: `in-toto`, OCI digest.
  - FS libs: `fsutil`, `fstypes`, Go `io/fs`.
- **Integration role**:
  - Core data-shaping layer used by `export.go` before transfer.
  - Ensures exported tree has deterministic ownership/time behavior (subject to idmap/epoch settings) and embeds attestation artifacts.
- **Risks/edge cases**:
  - ID remap failures exclude files (`MapResultExclude`), potentially surprising omissions.
  - Attestation filename collisions error out (including platform-suffixed naming path).
  - `ref == nil` uses temp dir; cleanup correctness matters to avoid leaks.
  - Full file hashing walk for attestation subjects can be expensive on large outputs.
- **Study notes**:
  - `addPlatformToFilename` only when multi-platform map export is flattened (map + split disabled), preventing attestation filename clashes.
  - Attestation files default to mode `0600`, with modtime from epoch if set, else `defaultTime`.

