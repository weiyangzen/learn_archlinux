# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/go-winio/pkg/fs/fs_windows.go

Source group: `group-032898-98beb0151686`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/go-winio/pkg/fs/doc.go`
- **Purpose**: Package-level declaration only; defines this package as Win32 filesystem functionality.
- **Important symbols/config**: `package fs` plus comment; no logic.
- **Dependencies**: None.
- **Integration role**: Documentation anchor for the vendored `go-winio/pkg/fs` package used by Windows-specific code paths.
- **Risks**: None in this file.
- **Study notes**: Treat as package intent statement; real behavior lives in `fs_windows.go` and `resolve.go`.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/go-winio/pkg/fs/fs_windows.go`
- **Purpose**: Exposes filesystem type detection via Win32 `GetVolumeInformation`.
- **Important symbols/config**:
  - `ErrInvalidPath`: returned when input path is not drive-letter based.
  - `GetFileSystemType(path string)`: extracts volume (`filepath.VolumeName`), requires length `== 2` (e.g., `C:`), appends `\`, then calls `windows.GetVolumeInformation`.
- **Dependencies**:
  - `golang.org/x/sys/windows` for Win32 call.
  - `github.com/Microsoft/go-winio/internal/stringbuffer` for UTF-16 buffer management.
  - `path/filepath` and `errors`.
- **Integration role**: Utility for callers needing filesystem type (`NTFS`, `ReFS`, etc.) from a path in Windows environments.
- **Risks**:
  - Intentionally rejects non-drive roots (UNC, GUID paths, extended prefixes), so callers must normalize inputs.
  - Error handling returns Win32 error directly; caller must interpret platform-specific failures.
- **Study notes**:
  - API is narrow by design: “path must start with drive letter.”
  - Buffer lifecycle is explicit (`NewWString` + `defer Free`), indicating manual Windows interop patterns in this package.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/go-winio/pkg/fs/resolve.go`
- **Purpose**: Robust Windows path canonicalization (`ResolvePath`) using handle-based resolution instead of `filepath.EvalSymlinks`.
- **Important symbols/config**:
  - Build tag: `//go:build windows` (Windows-only source).
  - `ResolvePath(path string)`: opens metadata handle, calls `GetFinalPathNameByHandle` with fallback matrix:
    - `FILE_NAME_NORMALIZED` -> fallback `FILE_NAME_OPENED` on `ERROR_ACCESS_DENIED`.
    - `VOLUME_NAME_GUID` -> fallback `VOLUME_NAME_DOS` on `ERROR_PATH_NOT_FOUND` (UNC case).
  - UNC rewrite: `\\?\UNC\server\share\...` -> `\\server\share\...` for Go compatibility.
  - `openMetadata(path string)`: `CreateFile` with `FILE_FLAG_BACKUP_SEMANTICS` so directories can be opened.
- **Dependencies**:
  - `golang.org/x/sys/windows` for handles/errors.
  - `github.com/Microsoft/go-winio/internal/fs` for Win32 flag/type wrappers and helpers (`CreateFile`, `GetFinalPathNameByHandle`).
  - Standard: `os`, `strings`, `errors`.
- **Integration role**: Core path-resolution primitive for Windows container/runtime code where symlinks, mount points, UNC shares, and normalization behavior matter.
- **Risks**:
  - UNC path munging is compatibility-driven and acknowledged as potentially imperfect in rare edge cases.
  - Resolution behavior depends on access rights and SMB semantics (normalization may fail, requiring fallback).
  - Handle-based lookup reduces string parsing issues but still returns platform-formatted paths that downstream code must expect.
- **Study notes**:
  - The embedded comments are effectively design documentation; keep them as the source of truth for fallback rationale.
  - The loop is bounded to 4 attempts (2x2 combinations), making behavior deterministic and auditable.

