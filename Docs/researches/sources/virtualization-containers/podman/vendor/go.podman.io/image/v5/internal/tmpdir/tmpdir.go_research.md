# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/tmpdir/tmpdir.go

Source group: `group-035691-2973990766fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/tmpdir/tmpdir.go`

### Purpose
Provides centralized helpers for creating temporary files/directories intended for **large image-related artifacts**, with OS-aware defaults and optional caller override through `types.SystemContext`.

### Important symbols / configuration
- `const builtinUnixTempDirForBigFiles = "/var/tmp"`
  - Hardcoded non-Windows default for big temp data.
- `var unixTempDirForBigFiles = builtinUnixTempDirForBigFiles`
  - Build-time override point via linker flags:
  - `-ldflags '-X go.podman.io/image/v5/internal/tmpdir.unixTempDirForBigFiles=$your_path'`
- `const prefix = "container_images_"`
  - Name prefix for all temp paths created here.
- `temporaryDirectoryForBigFiles(sys *types.SystemContext) string`
  - Resolution order:
  1. `sys.BigFilesTemporaryDir` if set
  2. On Windows: `os.TempDir()`
  3. Otherwise: `unixTempDirForBigFiles`
- `CreateBigFileTemp(...)` / `MkDirBigFileTemp(...)`
  - Thin wrappers over `os.CreateTemp` and `os.MkdirTemp` using the above directory + prefix.

### Dependencies
- Standard library: `os`, `runtime`
- Internal/external API type: `go.podman.io/image/v5/types.SystemContext` (`BigFilesTemporaryDir` field)

### Integration role
This module is an internal policy point for temporary storage location during image workflows (pull/push/copy/extract paths that may spill to disk). It enforces a safer default for large files on Unix-like systems while still allowing runtime (`SystemContext`) and build-time (`ldflags`) customization.

### Risks / caveats
- If `/var/tmp` is unavailable, restricted, or low-capacity, temp creation fails at call time.
- Build-time override (`unixTempDirForBigFiles`) is global and may surprise downstream packagers if undocumented.
- `prefix+name` is caller-influenced; while `CreateTemp/MkdirTemp` ensure uniqueness, poor `name` choices may reduce readability or operational consistency.

### Study notes
- Key design choice: avoid default `/tmp` on systemd systems due to possible `tmpfs` backing (RAM pressure risk for big blobs).
- Runtime override in `SystemContext` takes precedence over all defaults; this is the primary per-operation control surface.
- Function `temporaryDirectoryForBigFiles` is unexported; public usage is via `CreateBigFileTemp` and `MkDirBigFileTemp`.

