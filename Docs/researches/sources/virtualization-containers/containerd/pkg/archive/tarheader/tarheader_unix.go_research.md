# Research: sources/virtualization-containers/containerd/pkg/archive/tarheader/tarheader_unix.go

Source group: `group-028505-7d2b0b0b5bf2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/pkg/archive/tarheader/tarheader.go`

**Purpose**
- Provides `FileInfoHeaderNoLookups`, a safer wrapper around `archive/tar.FileInfoHeader` that avoids system/user/group lookups that can be unsafe in chrooted contexts.
- Introduces a `nosysFileInfo` wrapper to control what `Sys()` exposes during header creation.

**Important symbols / configuration**
- `type nosysFileInfo struct { os.FileInfo }`:
  - Overrides `Sys() any` to return only `*tar.Header` (if present), otherwise `nil`.
  - Prevents `tar.FileInfoHeader` from introspecting host-specific `Sys` data and triggering OS/glibc lookup paths.
- `var sysStat func(fi os.FileInfo, hdr *tar.Header) error`:
  - Optional platform hook injected by OS-specific files.
- `func FileInfoHeaderNoLookups(fi os.FileInfo, link string) (*tar.Header, error)`:
  - Calls `tar.FileInfoHeader(nosysFileInfo{fi}, link)`.
  - Applies `sysStat` if available to fill selected system-dependent fields without lookups.

**Dependencies**
- Standard library: `archive/tar`, `os`.
- Build-time dependency on sibling OS-specific implementations that assign `sysStat`.

**Integration role**
- Core entry point for archive code that needs tar headers while minimizing environment-dependent behavior.
- Provides consistent behavior for `fi` originating from `tar.Header.FileInfo()`, and constrained behavior for native filesystem `FileInfo`.

**Risks / edge cases**
- `Uname`/`Gname` intentionally not populated for native file infos.
- `AccessTime`/`ChangeTime` currently not populated (explicitly documented as subject to change).
- Behavior depends on whether `sysStat` is set by platform file; missing hook yields only baseline tar header fields.

**Study notes**
- This file establishes the package contract: “no lookups by default, optional safe stat enrichment.”
- Good place to verify compatibility assumptions if downstream code expects owner names or non-zero extra timestamps.

---

### FILE: `sources/virtualization-containers/containerd/pkg/archive/tarheader/tarheader_unix.go`

**Purpose**
- Unix implementation of `sysStat` (`init() { sysStat = statUnix }`) to enrich tar headers with UID/GID and device major/minor without lookup calls.

**Important symbols / configuration**
- Build tag: `//go:build !windows` (applies to Unix-like targets).
- `func statUnix(fi os.FileInfo, hdr *tar.Header) error`:
  - Reads `fi.Sys().(*syscall.Stat_t)`; no-op if type assertion fails.
  - Sets:
    - `hdr.Uid = int(s.Uid)`
    - `hdr.Gid = int(s.Gid)`
  - For block/char devices (`unix.S_IFBLK` / `unix.S_IFCHR`), sets:
    - `hdr.Devmajor = int64(unix.Major(uint64(s.Rdev)))`
    - `hdr.Devminor = int64(unix.Minor(uint64(s.Rdev)))`
  - FreeBSD guard: skips non-device `Rdev` handling due to `-1`/overflow-style encoding behavior.

**Dependencies**
- Standard library: `archive/tar`, `os`, `runtime`, `syscall`.
- External: `golang.org/x/sys/unix` for mode constants and major/minor helpers.

**Integration role**
- Plugs into the generic `FileInfoHeaderNoLookups` flow via `sysStat`.
- Supplies numeric ownership/device metadata while preserving the no-name-lookup design.

**Risks / edge cases**
- Requires `fi.Sys()` to be `*syscall.Stat_t`; otherwise header enrichment silently skipped.
- UID/GID cast to `int`; theoretically architecture-width-sensitive for extreme values.
- Platform-specific FreeBSD behavior intentionally bypasses some `Rdev` usage to avoid tar-encoding-invalid values.

**Study notes**
- This is the key Unix behavior delta versus base tar header generation.
- If debugging missing device metadata, first check file type bits and `fi.Sys()` concrete type.

