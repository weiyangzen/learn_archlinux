# Research: sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/tarheader/tarheader_windows.go

Source group: `group-033722-afa23c2fe7c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/tarheader/tarheader.go`

- **Purpose**
  - Provides `FileInfoHeaderNoLookups`, a safer alternative to `archive/tar.FileInfoHeader` that avoids OS/user/group lookup side effects (important for chrooted/minimal environments and avoiding glibc-triggered lookups).

- **Important symbols / configuration**
  - `nosysFileInfo` wraps `os.FileInfo` and intentionally masks system-dependent behavior.
  - Compile-time assertion: `var _ tar.FileInfoNames = (*nosysFileInfo)(nil)` ensures Go 1.23+ name-lookup bypass path is used.
  - `Uname()` / `Gname()` return empty values to prevent username/groupname resolution.
  - `Sys()` only passes through `*tar.Header`; otherwise returns `nil` to avoid OS-specific introspection.
  - `FileInfoHeaderNoLookups(fi, link)`:
    - calls `tar.FileInfoHeader(nosysFileInfo{fi}, link)`
    - then applies platform-specific `sysStat(fi, hdr)` adjustments.

- **Dependencies**
  - Standard library: `archive/tar`, `os`.
  - Relies on same-package `sysStat` (platform split via build constraints in sibling files).

- **Integration role**
  - Sits as a compatibility/safety shim around stdlib tar header generation.
  - Lets callers keep tar metadata creation behavior close to stdlib while stripping lookup-heavy fields.

- **Risks / caveats**
  - `Uname`/`Gname` intentionally unset for native files; consumers expecting those fields may need post-processing.
  - `AccessTime`/`ChangeTime` are documented as not set currently; future behavior may change, so callers needing strict zeroing should explicitly zero.
  - Behavior differs depending on whether `fi` came from `tar.Header.FileInfo()` vs native `os.Stat`/`os.Lstat`.

- **Study notes**
  - This file’s key design is “delegate as much as possible to stdlib, but neutralize lookup paths.”
  - The Go issue reference (`50102`) is central to why `tar.FileInfoNames` is implemented.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/tarheader/tarheader_unix.go`

- **Purpose**
  - Unix-specific `sysStat` fills system-derived numeric metadata (`Uid`, `Gid`, device major/minor) into tar headers without triggering name lookups.

- **Important symbols / configuration**
  - Build tag: `//go:build !windows`.
  - `sysStat(fi, hdr)`:
    - Extracts `*syscall.Stat_t` from `fi.Sys()`.
    - Sets `hdr.Uid`, `hdr.Gid`.
    - Sets `hdr.Devmajor`, `hdr.Devminor` only for block/char devices (`S_IFBLK`/`S_IFCHR`).
  - FreeBSD guard:
    - Skips device-number handling for non-device file types due to `Rdev=-1` behavior and tar encoding constraints.

- **Dependencies**
  - Standard lib: `archive/tar`, `os`, `runtime`, `syscall`.
  - External: `golang.org/x/sys/unix` for mode constants and `Major/Minor` helpers.

- **Integration role**
  - Complements `FileInfoHeaderNoLookups` by restoring safe numeric fields after lookup-avoiding wrapper behavior.
  - Preserves useful ownership/device metadata without reintroducing libc/userdb resolution.

- **Risks / caveats**
  - If `fi.Sys()` is not `*syscall.Stat_t`, function silently no-ops; metadata may be incomplete.
  - FreeBSD-specific branch prevents invalid device encoding but implies OS-conditional header differences.
  - Device metadata only meaningful for special files; regular-file expectations must account for that.

- **Study notes**
  - This file is the main “safe metadata recovery” path for Unix.
  - The FreeBSD/ZFS comments document a subtle portability trap worth preserving in downstream forks.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/tarheader/tarheader_windows.go`

- **Purpose**
  - Windows implementation of `sysStat`; explicitly no-op.

- **Important symbols / configuration**
  - `sysStat(os.FileInfo, *tar.Header) error { return nil }`.

- **Dependencies**
  - Standard library only: `archive/tar`, `os`.

- **Integration role**
  - Satisfies platform split for `sysStat` so shared code can call it uniformly.
  - Ensures lookup-avoidance flow compiles and behaves predictably on Windows.

- **Risks / caveats**
  - No Windows-specific ownership/device enrichment is performed; header fields stay at defaults unless already present from earlier steps.

- **Study notes**
  - Minimal by design: avoids accidental platform-specific lookup behavior and keeps parity with safety goals.

