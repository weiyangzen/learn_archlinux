# Research: sources/virtualization-containers/podman/pkg/machine/stdpull/local.go

Source group: `group-034757-20b99c7fc6fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/pkg/machine/stdpull/local.go`

**Purpose**
- Implements local-image pull behavior for machine disk acquisition: validate a local input file and decompress/copy it into the VM’s final disk location.

**Important symbols / configuration**
- `type StdDiskPull`: holds:
  - `inputPath *define.VMFile` (source image path)
  - `finalPath *define.VMFile` (destination disk path)
- `NewStdDiskPull(inputPath string, finalpath *define.VMFile)`: wraps raw input path via `define.NewMachineFile`.
- `(*StdDiskPull).Get()`: existence check then `compression.Decompress(...)`.

**Dependencies**
- `define.VMFile` path abstraction (`GetPath`, constructor).
- `fileutils.Exists` for source validation.
- `compression.Decompress` for “decompress if needed” behavior.
- `logrus` debug logging.

**Integration role**
- Likely one backend in a common “disk puller” flow (local source variant), parallel to URL-based puller in `url.go`.
- Delegates all format handling to `compression.Decompress`, keeping this file focused on source validation + orchestration.

**Risks / edge cases**
- No explicit validation for `finalPath` nil in constructor/use (relies on caller discipline).
- Error from `fileutils.Exists` is returned directly; caller must distinguish “missing” vs other IO errors.
- No checksum/signature verification for local input (trusts filesystem source).

**Study notes**
- `Get()` is intentionally thin; most behavior (format detection, extraction semantics, overwrite behavior) lives in `compression.Decompress` and should be studied next.

---

### `sources/virtualization-containers/podman/pkg/machine/stdpull/url.go`

**Purpose**
- Implements remote-image pull behavior: download VM image from URL into temp location, optionally keep cache, then decompress into final VM disk path.

**Important symbols / configuration**
- `type DiskFromURL`:
  - `u *url.URL` (remote source)
  - `finalPath *define.VMFile`
  - `tempLocation *define.VMFile`
  - `cache bool` (whether to retain temp artifact)
- `NewDiskFromURL(...)`:
  - Parses URL.
  - Requires existing `tempDir` (does not create it).
  - Derives temp filename from `path.Base(inputPath)` or `optionalTempFileName`.
  - Builds `tempLocation` via `AppendToNewVMFile`.
- `(*DiskFromURL).Get()`:
  - Calls `pull()`.
  - If `cache == false`, deferred cleanup via `utils.GuardedRemoveAll`.
  - Decompresses temp artifact to `finalPath`.
- `(*DiskFromURL).pull()`:
  - `os.Create(tempLocation)`, `http.Get`, status must be `200 OK`.
  - Streams body through `utils.ProgressBar(...).ProxyReader` into file via `io.Copy`.
  - Waits for progress completion (`p.Wait()`).

**Dependencies**
- Networking: `net/http`, `net/url`.
- Filesystem/path: `os`, `io/fs`, `path`, `filepath`.
- Podman internals: `define.VMFile`, `compression.Decompress`, `utils.ProgressBar`, `utils.GuardedRemoveAll`.
- Logging: `logrus`.
- Existence checks: `fileutils.Exists`.

**Integration role**
- URL counterpart to local puller; same terminal operation (`compression.Decompress`) enables shared downstream behavior regardless of source type.
- Temp-file + cache policy makes this suitable for repeated runs and user-configurable artifact retention.

**Risks / edge cases**
- Uses `http.Get` without explicit timeout/context; long hangs possible on poor networks.
- No integrity/authenticity checks (checksum/signature) after download.
- `os.Create` truncates existing temp file; collisions possible if filename reused.
- Non-`200` responses fail, but partial files from interrupted transfers may remain when `cache=true`.
- `tempDir` must pre-exist; constructor returns error rather than auto-creating.
- Filename derivation from URL path may be weak for query-based download endpoints; mitigated by `optionalTempFileName`.

**Study notes**
- Behavior around compressed formats, overwrite policy, and extraction safety depends on `compression.Decompress`.
- `utils.ProgressBar` and `GuardedRemoveAll` are key for UX/cleanup guarantees; worth reviewing for TTY behavior and path-safety constraints.

