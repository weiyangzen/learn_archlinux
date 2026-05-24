# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/archive/tarheader/tarheader_unix.go

Source group: `group-033179-8ba66e9ae468`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/archive/tarheader/tarheader.go`

- **Purpose**
  - Provides a safer alternative to `archive/tar.FileInfoHeader` for chrooted/restricted contexts by avoiding system/user/group name lookups that may trigger libc/OS queries.
  - Preserves compatibility for tar-derived `FileInfo` (`tar.Header.FileInfo()` case).

- **Important symbols / configuration**
  - `type nosysFileInfo struct { os.FileInfo }`
    - Overrides `Sys()` to only expose `*tar.Header` (system-independent) and otherwise returns `nil`.
  - `var sysStat func(fi os.FileInfo, hdr *tar.Header) error`
    - Late-bound, platform-specific augmentation hook.
  - `FileInfoHeaderNoLookups(fi os.FileInfo, link string) (*tar.Header, error)`
    - Calls `tar.FileInfoHeader` with `nosysFileInfo`.
    - Optionally applies `sysStat` for numeric OS fields without name lookups.

- **Dependencies**
  - Standard library: `archive/tar`, `os`.
  - Depends on same-package platform files (`sysStat` implementation).

- **Integration role**
  - Central API in this package; platform files only enrich it.
  - Likely used in archive/export paths where deterministic tar metadata and lookup safety are required.

- **Risks / caveats**
  - `Uname`/`Gname` intentionally left unset for native files.
  - `AccessTime`/`ChangeTime` not set here; callers needing strict zeroing must enforce it explicitly.
  - Behavior differs from direct `tar.FileInfoHeader` for native `os.Stat`/`os.Lstat` inputs.

- **Study notes**
  - Design pattern: wrap `FileInfo` to constrain `Sys()` side effects.
  - `sysStat` indirection cleanly separates cross-platform core from OS-specific metadata logic.

---

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/archive/tarheader/tarheader_unix.go`

- **Purpose**
  - Unix-specific `sysStat` implementation (`statUnix`) that fills tar header numeric ownership/device fields directly from `syscall.Stat_t`, without name lookups.

- **Important symbols / configuration**
  - Build tag: `//go:build !windows` (active on non-Windows).
  - `init()` sets `sysStat = statUnix`.
  - `statUnix(fi, hdr)`:
    - Reads `fi.Sys().(*syscall.Stat_t)`; no-op if unavailable.
    - Sets `hdr.Uid`, `hdr.Gid`.
    - For block/char devices (`S_IFBLK`/`S_IFCHR`), sets `hdr.Devmajor`, `hdr.Devminor` via `unix.Major/Minor`.
    - FreeBSD guard: skips `Rdev` handling for non-device entries to avoid invalid huge value encoding from `-1` sentinel.

- **Dependencies**
  - Stdlib: `archive/tar`, `os`, `runtime`, `syscall`.
  - External: `golang.org/x/sys/unix` for mode bits and major/minor extraction.

- **Integration role**
  - Complements `FileInfoHeaderNoLookups` with Unix metadata enrichment while preserving “no lookup” behavior.
  - Ensures tar headers still contain UID/GID and device metadata when available.

- **Risks / caveats**
  - Type assertion to `*syscall.Stat_t` may fail on unusual `FileInfo` providers; then ownership/device fields remain unset.
  - Platform edge handling (FreeBSD `Rdev=-1`) is explicit; other OS quirks rely on upstream `Stat_t` semantics.
  - Device metadata only populated when mode indicates block/char device.

- **Study notes**
  - Good example of safe metadata extraction: numeric IDs only, no passwd/group resolution.
  - FreeBSD conditional is a portability fix to prevent tar encoding failures for non-device files.

