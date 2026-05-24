# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/go-winio/backuptar/strconv.go

Source group: `group-032891-b6783b5d41c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/go-winio/backuptar/doc.go`
- **Purpose:** Stub file so `go get`/package resolution works on non-Windows platforms.
- **Important symbols/configuration:** Only declares `package backuptar`.
- **Dependencies:** None.
- **Integration role:** Cross-platform packaging shim; real implementation is in Windows-gated files.
- **Risks:** Can mislead readers into assuming functional non-Windows support.
- **Study notes:** Treat as build/module plumbing only.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/go-winio/backuptar/strconv.go`
- **Purpose:** Local copy of PAX time parse/format logic to handle `LIBARCHIVE.creationtime` explicitly.
- **Important symbols/configuration:**
  - `parsePAXTime(s string) (time.Time, error)` parses `seconds.fraction`, supports negatives.
  - `formatPAXTime(ts time.Time) string` emits canonical PAX time string, including negative correction.
  - `//go:build windows`.
- **Dependencies:** `archive/tar` (`tar.ErrHeader`), `strconv`, `strings`, `fmt`, `time`.
- **Integration role:** Enables creation-time round-trip in `tar.go` via custom PAX record.
- **Risks:** Fractional precision is truncated to 9 digits; malformed inputs collapse to header error.
- **Study notes:** Negative timestamp correction logic is the key subtle behavior.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/go-winio/backuptar/tar.go`
- **Purpose:** Converts between Win32 backup streams and tar entries while preserving Windows-specific metadata.
- **Important symbols/configuration:**
  - PAX keys: `MSWINDOWS.fileattr`, `MSWINDOWS.rawsd`, `MSWINDOWS.sd`, `MSWINDOWS.mountpoint`, `MSWINDOWS.xattr.*`, `LIBARCHIVE.creationtime`.
  - Core APIs:
    - `WriteTarFileFromBackupStream`
    - `WriteBackupStreamFromTarFile`
    - `FileInfoFromHeader`
    - `BasicInfoHeader`
    - metadata helpers for SD/EA/reparse points.
  - Sparse handling via `copySparse` and explicit BackupRead behavior matrix comments.
- **Dependencies:** `archive/tar`, `io`, `encoding/base64`, `filepath`, `strconv`, `strings`, `time`, `github.com/Microsoft/go-winio`, `golang.org/x/sys/windows`.
- **Integration role:** Windows metadata bridge for tar-based archiving/restoration (ACLs, EAs, reparse points, ADS, attrs, creation time).
- **Risks:**
  - Non-seekable input can lose metadata gathered only in first-pass parsing.
  - Unknown stream IDs cause hard errors.
  - Sparse alternate data streams unsupported.
  - ADS reconstruction depends on tar entry ordering and name-prefix conventions.
  - Vendor PAX extensions reduce portability with generic/non-Windows tooling.
- **Study notes:** Read the two main conversion functions as inverse pipelines; pay attention to backward compatibility path (`rawsd` preferred, `sd` fallback).

