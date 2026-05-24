# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/tmpdir/tmpdir.go

Source group: `group-037501-979e2bd93945`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/tmpdir/tmpdir.go`

**Purpose**
- Centralizes temp-file/temp-dir creation for large image-related data.
- Avoids default `/tmp` on non-Windows systems (often `tmpfs` under systemd), preferring `/var/tmp` for better suitability for big files.
- Allows per-call override through `types.SystemContext.BigFilesTemporaryDir`.

**Important symbols / configuration**
- `const builtinUnixTempDirForBigFiles = "/var/tmp"`: hardcoded non-Windows default.
- `var unixTempDirForBigFiles = builtinUnixTempDirForBigFiles`: mutable indirection for build-time override via `-ldflags -X ...`.
- `const prefix = "container_images_"`: prefix for all temp paths created here.
- `temporaryDirectoryForBigFiles(sys *types.SystemContext) string`:
  - Priority order:
    1. `sys.BigFilesTemporaryDir` (if set)
    2. `os.TempDir()` on Windows
    3. `unixTempDirForBigFiles` on non-Windows
- `CreateBigFileTemp(...)` and `MkDirBigFileTemp(...)`: wrappers over `os.CreateTemp` / `os.MkdirTemp` using the selected base directory.

**Dependencies**
- Standard library: `os`, `runtime`.
- External type: `go.podman.io/image/v5/types.SystemContext`.

**Integration role**
- Small utility layer used by higher-level image code paths that need disk-backed temporary storage for large artifacts.
- Encapsulates platform policy and naming conventions so callers don’t duplicate temp-dir logic.

**Risks / caveats**
- If `/var/tmp` is missing, unwritable, or capacity-limited, temp creation fails.
- Build-time override (`-X`) can redirect storage to unsuitable locations if misconfigured.
- Caller-provided `BigFilesTemporaryDir` is trusted as-is (no validation here).
- Prefix is generic; uniqueness relies on `os.CreateTemp`/`os.MkdirTemp` randomization.

**Study notes**
- This file is policy-focused, not lifecycle-focused: cleanup responsibility is with callers.
- Comment says `TemporaryDirectoryForBigFiles`, but function is unexported `temporaryDirectoryForBigFiles` (implementation matches intent).

