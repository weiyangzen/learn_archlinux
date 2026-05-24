# Research: sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/tarheader/tarheader_windows.go

Source group: `group-027745-d25829a73153`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/tarheader/tarheader.go`

**Purpose**
- Provides a safer alternative to `archive/tar.FileInfoHeader` for chrooted/minimal environments by avoiding OS/user/group lookups that can trigger libc loading.
- Wraps `os.FileInfo` in `nosysFileInfo` to suppress system-dependent introspection and name resolution.

**Important symbols / configuration**
- `type nosysFileInfo struct { os.FileInfo }`
  - Implements `tar.FileInfoNames` (`Uname()`, `Gname()`) to return empty values and short-circuit name lookups (notably relevant for Go 1.23+ behavior referenced in comments).
- `func (fi nosysFileInfo) Sys() interface{}`
  - Only passes through `*tar.Header` from wrapped `FileInfo.Sys()`, otherwise returns `nil`; this prevents OS-specific `Sys()` payload inspection.
- `func FileInfoHeaderNoLookups(fi os.FileInfo, link string) (*tar.Header, error)`
  - Calls `tar.FileInfoHeader(nosysFileInfo{fi}, link)` then applies `sysStat(fi, hdr)` for selective, lookup-free stat population.

**Dependencies**
- Standard library: `archive/tar`, `os`.
- Internal per-platform hook: `sysStat(...)` (implemented in `_unix` / `_windows` files).

**Integration role**
- Central public entrypoint for producing tar headers in vendored `moby/go-archive`, designed to be behavior-compatible where possible but intentionally omits lookup-derived metadata.

**Risks / caveats**
- `Uname`/`Gname` intentionally left empty for native files.
- `AccessTime`/`ChangeTime` currently not populated here (explicitly documented as subject to change), which can affect reproducibility assumptions.
- Behavior differs from stdlib `FileInfoHeader` in metadata completeness for native files.

**Study notes**
- The wrapper pattern here is primarily about controlling stdlib side effects, not just data transformation.
- Returning `*tar.Header` from `Sys()` is treated as safe because it is system-independent and copied by tar logic.

---

## `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/tarheader/tarheader_unix.go`

**Purpose**
- Unix-specific implementation of `sysStat` to fill tar header UID/GID and device numbers directly from `syscall.Stat_t` without user/group name lookups.

**Important symbols / configuration**
- Build tag: `//go:build !windows`.
- `func sysStat(fi os.FileInfo, hdr *tar.Header) error`
  - Extracts `*syscall.Stat_t` from `fi.Sys()`.
  - Sets `hdr.Uid`, `hdr.Gid`.
  - For block/char devices (`unix.S_IFBLK` / `unix.S_IFCHR`), sets `hdr.Devmajor` / `hdr.Devminor` via `unix.Major/Minor`.
  - FreeBSD guard: skips device-major/minor path for non-device entries to avoid invalid `Rdev` (`-1` cast to `uint64`) encoding issues.

**Dependencies**
- Standard library: `archive/tar`, `os`, `runtime`, `syscall`.
- External: `golang.org/x/sys/unix`.

**Integration role**
- Platform backend used by `FileInfoHeaderNoLookups` to recover essential numeric metadata while preserving “no lookups” guarantees.

**Risks / caveats**
- If `fi.Sys()` is not `*syscall.Stat_t`, function is a no-op; metadata may stay partially populated.
- FreeBSD-specific handling avoids overflow/encoding issues but means less device metadata in some cases (by design).
- Depends on mode bits and `Rdev` correctness from underlying filesystem/stat implementation.

**Study notes**
- This file is the key compatibility layer balancing portability, safety, and tar fidelity on Unix.
- The FreeBSD comments are critical rationale: they document why naive `Rdev` handling is unsafe.

---

## `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/tarheader/tarheader_windows.go`

**Purpose**
- Windows-specific `sysStat` stub; intentionally does nothing.

**Important symbols / configuration**
- `func sysStat(os.FileInfo, *tar.Header) error { return nil }`

**Dependencies**
- Standard library: `archive/tar`, `os`.

**Integration role**
- Satisfies shared `FileInfoHeaderNoLookups` flow with a platform-appropriate no-op implementation.

**Risks / caveats**
- No additional Windows stat-derived header enrichment beyond what `tar.FileInfoHeader` already produces through the wrapped `nosysFileInfo` path.

**Study notes**
- Keeps cross-platform API uniform while avoiding platform-specific lookup behavior.


