# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/tar/export_windows.go

Source group: `group-033571-0ce1a73575cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/tar/export.go`

**Purpose**
- Implements BuildKit’s `tar` exporter instance that packages build output filesystem(s) and streams a tarball to the client session.

**Important symbols / configuration**
- `Opt{SessionManager *session.Manager}`: required runtime dependency for locating client session.
- `localExporter` / `localExporterInstance`: exporter factory + per-request instance.
- `Resolve(...)`: parses exporter attrs into `local.CreateFSOpts` via `li.opts.Load(opt)`.
- `Export(...)`: main flow.
- `Name()` returns `"exporting to client tarball"`, `Type()` returns `client.ExporterTar`.
- Epoch handling:
  - Global epoch from `epoch.ParseSource(inp, nil)` when unset.
  - Per-platform epoch fallback via `epoch.ParseSource(inp, &p)`.
- Platform/map rules:
  - If multiple refs (`inp.Refs`) exist, requires `exptypes.ExporterPlatformsKey`.
  - Rejects multi-platform export without map.
- `getDir(...)` closure:
  - Calls `local.CreateFS(...)` to build export FS.
  - Tracks cleanup callbacks in LIFO `defers`.
  - Creates synthetic directory stat (`Path` from platform ID with `/` replaced by `_`).
- Session/file transfer:
  - Looks up session caller with 5s timeout (`SessionManager.Get`).
  - Gets writer via `filesync.CopyFileWriter`.
  - Streams tar via `writeTar(...)`.
  - Reports progress with `progress.OneOff("sending tarball")`.

**Dependencies**
- BuildKit internals: `cache`, `exporter`, `exptypes`, `local`, `epoch`, `session`, `filesync`, `progress`.
- FS/tar layer: `github.com/tonistiigi/fsutil`.
- Error wrapping: `github.com/pkg/errors`.

**Integration role**
- Sits at exporter boundary between BuildKit result refs (`exporter.Source`) and client-side artifact receipt.
- Reuses local exporter FS construction (`local.CreateFS`) but changes transport format to tar stream over session filesync.

**Risks / edge cases**
- Session lookup timeout is short (5s), potentially flaky under slow/control-plane contention.
- Strict platform metadata checks can fail exports when caller omits platform mapping.
- `Path` sanitization only replaces `/`; unusual IDs could still create awkward names.
- Writer close/report path is careful, but transfer failures rely on consumer handling partial tar.

**Study notes**
- Compare with other exporters (`local`, `oci`, `containerimage`) to understand shared `exporter.Source` conventions.
- Trace `local.CreateFS` to see how attestations, timestamps, and map mode shape output tree.
- Confirm how `exptypes.ParsePlatforms` interprets metadata keys in multi-platform builds.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/tar/export_unix.go`

**Purpose**
- Unix implementation of tar writing for this exporter.

**Important symbols / configuration**
- Build tag: `//go:build !windows`.
- `writeTar(ctx, fs, w)` directly delegates to `fsutil.WriteTar`.

**Dependencies**
- `fsutil` for tar serialization.
- Standard `context`, `io`.

**Integration role**
- Platform-specific backend used by `Export(...)` in `export.go`.

**Risks / edge cases**
- No extra privilege handling; behavior depends on normal process/file access rights.

**Study notes**
- Minimal shim; main behavior differences are in Windows variant.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/tar/export_windows.go`

**Purpose**
- Windows-specific tar writer with privilege escalation wrapper for special rootfs metadata access.

**Important symbols / configuration**
- `writeTar(ctx, fs, w)` wraps `fsutil.WriteTar` in `winio.RunWithPrivileges`.
- Requests `winio.SeBackupPrivilege`.

**Dependencies**
- `github.com/Microsoft/go-winio` for privilege-scoped execution.
- `fsutil` for tar generation.

**Integration role**
- Drop-in replacement for Unix `writeTar`; ensures Windows rootfs export can read privileged metadata files.

**Risks / edge cases**
- Requires privilege availability; export may fail if token/host policy disallows `SeBackupPrivilege`.
- Privilege wrapper broadens access during tar operation, so failure/audit behavior is environment-sensitive.

**Study notes**
- If investigating Windows export failures, inspect privilege assignment and service account token rights first.

