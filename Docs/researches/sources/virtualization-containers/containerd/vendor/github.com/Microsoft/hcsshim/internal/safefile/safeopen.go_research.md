# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/safefile/safeopen.go

Source group: `group-028677-803a3960df69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/safefile/do.go`

- Purpose: Minimal package anchor (`package safefile`) with no symbols; likely keeps the package present across non-Windows builds while Windows functionality lives behind build tags elsewhere.
- Important symbols/configuration: None defined in this file.
- Dependencies: None imported.
- Integration role: Contributes only to package structure in vendored `hcsshim/internal/safefile`; actual behavior is implemented in platform-specific files (for this work item, `safeopen.go` with `//go:build windows`).
- Risks: Easy to misread as dead code. If callers expect safefile APIs on non-Windows builds without matching build tags, compile-time missing-symbol issues will occur outside this file.
- Study notes: Treat as structural scaffolding, not behavior.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/safefile/safeopen.go`

- Purpose: Windows-only safe filesystem operations rooted at a trusted directory handle, designed to prevent path escape/reparse-point traversal during open/link/remove/mkdir/stat workflows.
- Important symbols/configuration:
  - `//go:build windows` gates all logic to Windows.
  - `OpenRoot`: opens root path for backup-style handle access.
  - `cleanGoStringRelativePath` / `ntRelativePath`: normalize/validate relative paths (`:` rejected, absolute `\...` rejected, UTF-16 length bounded).
  - `openRelativeInternal`: core primitive using `NtCreateFile` with `OBJ_DONT_REPARSE` and sync/backup flags.
  - `OpenRelative`, `LstatRelative`, `EnsureNotReparsePointRelative`: safe open/stat/reparse validation wrappers.
  - `LinkRelative`: hard-link creation via `NtSetInformationFile(FileLinkInformationClass)` after parent checks.
  - `RemoveRelative`, `RemoveAllRelative`: deletion with `deleteOnClose`, readonly-bit fallback, recursive directory handling.
  - `MkdirRelative`, `MkdirAllRelative`: safe directory creation with per-component checks.
  - TODO note: migrate to Go 1.24 `os.Root` APIs when available.
- Dependencies:
  - Stdlib: `os`, `syscall`, `filepath`, `io`, `strings`, `errors`, `unicode/utf16`, `unsafe`.
  - Internal: `internal/longpath`, `internal/winapi`.
  - External: `github.com/Microsoft/go-winio`.
- Integration role: Provides low-level safety primitives for higher-level Windows/container filesystem mutations inside `hcsshim`, reducing symlink/junction/reparse attack surface in privileged host-path operations.
- Risks:
  - Recursive delete (`RemoveAllRelative`) uses `os.Open(filepath.Join(root.Name(), path))` for enumeration; safety relies on prior `LstatRelative` checks and race behavior handling.
  - TOCTOU windows still exist around multi-step operations (stat/open/delete races), though not fully avoidable.
  - Heavy NT native API usage (`unsafe`, manual buffers, status translation) increases maintenance and correctness burden.
  - Path sanitization intentionally forbids `:` to block ADS misuse; callers relying on ADS semantics will fail.
- Study notes:
  - Security hinge is `OBJ_DONT_REPARSE` plus selective `FILE_OPEN_REPARSE_POINT`.
  - Error wrapping is standardized with `os.PathError` / `os.LinkError`, useful for tracing call-site failures.
  - Long-path normalization (`longpath.LongAbs`) is consistently applied when constructing visible file names.

