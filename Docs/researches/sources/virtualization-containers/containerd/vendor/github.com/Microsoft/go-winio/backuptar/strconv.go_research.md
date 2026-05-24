# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/go-winio/backuptar/strconv.go

Source group: `group-028638-9e67af17bdbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/go-winio/backuptar/doc.go`
- **Purpose**: Placeholder file so `go get` works on non-Windows platforms for this package path.
- **Important symbols/config**: Only `package backuptar`; no runtime logic.
- **Dependencies**: None.
- **Integration role**: Keeps module/package resolution intact in cross-platform builds while real implementation is Windows-gated elsewhere.
- **Risks**: Easy to misread as “package is implemented for non-Windows”; actual functionality is absent here.
- **Study notes**: Treat this as build/distribution scaffolding, not behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/go-winio/backuptar/strconv.go`
- **Purpose**: Windows-only copy of tar PAX timestamp parsing/formatting helpers, used for manual handling of `LIBARCHIVE.creationtime`.
- **Important symbols/config**:
  - Build tag: `//go:build windows`.
  - `parsePAXTime(string) (time.Time, error)`: parses `sec.nsec`, supports negatives, normalizes/truncates to 9 ns digits, returns `tar.ErrHeader` on invalid input.
  - `formatPAXTime(time.Time) string`: emits PAX-compatible string, including negative-time correction logic.
- **Dependencies**: stdlib `archive/tar`, `strconv`, `strings`, `time`, `fmt`.
- **Integration role**: Used by tar header conversion to preserve Windows creation time via PAX record (`hdrCreationTime`).
- **Risks**:
  - Precision handling intentionally truncates beyond nanoseconds.
  - Negative timestamp edge cases are subtle; correctness relies on sign-correction math.
- **Study notes**: Compare against upstream Go `archive/tar/strconv.go` when upgrading vendored code.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/go-winio/backuptar/tar.go`
- **Purpose**: Windows-only bridge between Win32 backup streams and tar entries, preserving Windows metadata through PAX extensions.
- **Important symbols/config**:
  - Build tag: `//go:build windows`.
  - PAX keys: `MSWINDOWS.fileattr`, `MSWINDOWS.sd`, `MSWINDOWS.rawsd`, `MSWINDOWS.mountpoint`, `MSWINDOWS.xattr.*`, `LIBARCHIVE.creationtime`.
  - Core APIs:
    - `WriteTarFileFromBackupStream(...)`: backup stream -> tar (+ metadata).
    - `WriteBackupStreamFromTarFile(...)`: tar -> backup stream (+ ADS support).
    - `BasicInfoHeader(...)`, `FileInfoFromHeader(...)`: header/info mapping.
    - Metadata helpers: `SecurityDescriptorFromTarHeader`, `ExtendedAttributesFromTarHeader`, `EncodeReparsePointFromTarHeader`.
    - Sparse handling: `copySparse`, `zeroReader`.
- **Dependencies**:
  - stdlib: `archive/tar`, `io`, `path/filepath`, `encoding/base64`, `time`, `strings`, `strconv`, `fmt`.
  - external: `github.com/Microsoft/go-winio`, `golang.org/x/sys/windows`.
- **Integration role**:
  - Encodes Windows-specific filesystem semantics into portable tar streams using vendor PAX records.
  - Supports round-trip restore of security descriptor, EA, reparse points/symlink vs mount point, timestamps, and alternate data streams.
- **Risks**:
  - Non-seekable input causes partial metadata loss (notably EA) by design.
  - Sparse file behavior depends on OS BackupRead variations; logic is complex and branch-heavy.
  - Unknown stream IDs are hard errors; compatibility risk with future/rare stream types.
  - Sparse alternate data streams explicitly unsupported.
  - ADS grouping uses name-prefix matching (`hdr.Name + ":"`), sensitive to naming assumptions/order.
- **Study notes**:
  - Read long sparse-file comment carefully; it documents key OS behavior changes and why logic diverges.
  - Prefer tracing the two-pass vs one-pass path in `WriteTarFileFromBackupStream` to understand metadata completeness guarantees.
  - `MSWINDOWS.rawsd` is preferred; `MSWINDOWS.sd` retained only for backward compatibility.

