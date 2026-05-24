# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/safefile/safeopen.go

Source group: `group-032924-f86deff67b46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/safefile/do.go`

### Purpose
Minimal package anchor for `safefile` in this file fragment.

### Important symbols / configuration
- Only contains:
  - `package safefile`

### Dependencies
- None shown in this fragment.

### Integration role
- Likely a placeholder/shared file so package compiles across build targets or to host helpers in other variants.
- No executable logic in the provided snippet.

### Risks
- No direct runtime risk from this file alone.
- Missing context: behavior is entirely defined by other files in the package.

### Study notes
- Treat this file as structural; focus analysis effort on sibling files (`safeopen.go` and other package files).


## FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/safefile/safeopen.go`

### Purpose
Windows-only safe filesystem operations relative to a trusted root handle, designed to prevent reparse-point/symlink traversal attacks during open/create/delete/link/stat flows.

### Important symbols / configuration
- Build constraint: `//go:build windows`
- Core primitives:
  - `OpenRoot(path)` opens root directory with backup semantics.
  - `openRelativeInternal(...)` central NT open path using:
    - `OBJ_DONT_REPARSE` (in `ObjectAttributes`)
    - optional flags like `FILE_OPEN_REPARSE_POINT`, `FILE_DIRECTORY_FILE`
  - Public safe APIs built on it:
    - `OpenRelative`, `LinkRelative`, `RemoveRelative`, `RemoveAllRelative`
    - `MkdirRelative`, `MkdirAllRelative`
    - `LstatRelative`, `EnsureNotReparsePointRelative`
- Path sanitation:
  - `cleanGoStringRelativePath` rejects `:` and absolute-style leading `\`
  - `ntRelativePath` validates UTF-16 path length (`<= 32767`)
- Deletion/link internals:
  - `deleteOnClose` via `NtSetInformationFile(FileDispositionInformationEx)`
  - `clearReadOnly` retry path for readonly files
  - Hard-link creation via `NtSetInformationFile(FileLinkInformationClass)`

### Dependencies
- Go stdlib: `os`, `filepath`, `syscall`, `io`, `strings`, `unicode/utf16`, `unsafe`
- Internal hcsshim: `internal/longpath`, `internal/winapi`
- External Windows helper: `github.com/Microsoft/go-winio`

### Integration role
- Security boundary helper for callers that must constrain all file operations under a trusted root directory handle.
- Used to avoid unsafe path-based operations that can be redirected by reparse points.
- Provides safer equivalents to common file APIs with Windows-native NT syscalls.

### Risks
- Heavy reliance on low-level NT APIs and `unsafe`; correctness depends on exact flag/structure handling.
- `RemoveAllRelative` recurses and uses `os.Open(filepath.Join(root.Name(), path))`; safety relies on prior `LstatRelative` checks and no reparse-point directory.
- TOCTOU/race windows still exist in concurrent filesystem mutation scenarios (some handled as benign, e.g., not-exist races).
- Long/complex Windows path semantics and ADS (`:`) rejection may break edge-case valid paths by design.

### Study notes
- Key security concept: combine root-handle-relative opens + `OBJ_DONT_REPARSE` to block traversal through reparse points.
- Understand when `FILE_OPEN_REPARSE_POINT` is intentionally set (operate on link itself) vs omitted (resolve target with reparse protection).
- TODO indicates future migration to Go `os.Root` APIs (when available) could simplify/standardize this pattern.

