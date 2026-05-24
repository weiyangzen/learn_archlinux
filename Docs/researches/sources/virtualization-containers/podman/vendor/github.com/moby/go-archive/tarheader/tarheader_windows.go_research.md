# Research: sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/tarheader/tarheader_windows.go

Source group: `group-035333-071772f77ba4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/tarheader/tarheader.go`

- **Purpose**
  - Provides `FileInfoHeaderNoLookups`, a safer alternative to `archive/tar.FileInfoHeader` for environments like `chroot`, avoiding libc/user/group lookups.
  - Wraps `os.FileInfo` with `nosysFileInfo` to suppress system-dependent introspection during tar header generation.

- **Important symbols / configuration**
  - `type nosysFileInfo struct { os.FileInfo }`: wrapper to control `Sys`, `Uname`, `Gname`.
  - `var _ tar.FileInfoNames = (*nosysFileInfo)(nil)`: compile-time interface assertion.
  - `Uname()` / `Gname()` return empty values to prevent username/groupname resolution.
  - `Sys()` only passes through when underlying `Sys()` is `*tar.Header`; otherwise returns `nil`.
  - `FileInfoHeaderNoLookups(fi, link)`:
    1. Calls `tar.FileInfoHeader(nosysFileInfo{fi}, link)`.
    2. Applies `sysStat(fi, hdr)` for platform-safe numeric stat fields.

- **Dependencies**
  - Standard library: `archive/tar`, `os`.
  - Relies on platform-specific `sysStat` implementations in sibling files.

- **Integration role**
  - Core entrypoint used by archive creation paths needing deterministic/no-lookup behavior.
  - Bridges generic tar header creation with OS-specific stat enrichment.

- **Risks / edge cases**
  - Intentionally leaves `Uname`/`Gname` unset for native files.
  - `AccessTime`/`ChangeTime` are explicitly noted as not yet populated; future behavior may change.
  - Behavior differs from plain `tar.FileInfoHeader` for native filesystem metadata.

- **Study notes**
  - Key design is “no lookup by construction”: interface implementation + controlled `Sys()` shape.
  - Go version note references `tar.FileInfoNames` behavior (Go 1.23+), important for compatibility reasoning.

---

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/tarheader/tarheader_unix.go`

- **Purpose**
  - Unix implementation of `sysStat` that fills tar header numeric ownership/device metadata without OS lookups.

- **Important symbols / configuration**
  - Build tag: `//go:build !windows`.
  - `sysStat(fi os.FileInfo, hdr *tar.Header) error`:
    - Extracts `*syscall.Stat_t` from `fi.Sys()`.
    - Sets `hdr.Uid`, `hdr.Gid`.
    - For block/char devices, sets `hdr.Devmajor`, `hdr.Devminor` via `unix.Major/Minor`.
  - FreeBSD guard:
    - Skips non-device `Rdev` handling due to `-1`/overflow encoding issue on regular files.

- **Dependencies**
  - Standard library: `archive/tar`, `os`, `runtime`, `syscall`.
  - External: `golang.org/x/sys/unix` for mode constants and major/minor extraction.

- **Integration role**
  - Called by `FileInfoHeaderNoLookups` to restore essential numeric Unix metadata after lookup-free base header creation.

- **Risks / edge cases**
  - If `fi.Sys()` is not `*syscall.Stat_t`, metadata enrichment is skipped silently.
  - Device major/minor only set for block/char modes; other special cases depend on upstream tar behavior.
  - FreeBSD-specific branch prevents invalid tar values but may produce less metadata in non-device cases.

- **Study notes**
  - This file is the main correctness path for preserving ownership/device fidelity in rootfs/container archive workflows.
  - Good target for platform regression tests (Linux vs FreeBSD behavior).

---

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/tarheader/tarheader_windows.go`

- **Purpose**
  - Windows `sysStat` stub; performs no system-dependent enrichment.

- **Important symbols / configuration**
  - `sysStat(os.FileInfo, *tar.Header) error { return nil }`.

- **Dependencies**
  - Standard library only: `archive/tar`, `os`.

- **Integration role**
  - Satisfies cross-platform API parity for `FileInfoHeaderNoLookups` while avoiding unsupported Unix stat semantics.

- **Risks / edge cases**
  - No UID/GID/device metadata population on Windows by design; downstream consumers must not assume Unix fields.

- **Study notes**
  - Confirms intentional minimal behavior on Windows; platform divergence is explicit and isolated.

