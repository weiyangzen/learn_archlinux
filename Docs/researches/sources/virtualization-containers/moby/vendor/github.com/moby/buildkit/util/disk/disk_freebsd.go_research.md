# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/disk/disk_freebsd.go

Source group: `group-033659-8cf2f31428fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/disk/disk.go`
- **Purpose:** Defines the shared result type for disk capacity queries.
- **Important symbols/config:** `type DiskStat { Total, Free, Available int64 }` (bytes expected by platform implementations).
- **Dependencies:** None.
- **Integration role:** Common contract returned by `GetDiskStat(...)` across OS-specific files.
- **Risks:** Field semantics must stay consistent across platforms (`Free` vs `Available` differ by OS/filesystem policy).
- **Study notes:** This file is intentionally tiny; behavior lives in per-OS files selected by build tags.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/disk/disk_freebsd.go`
- **Purpose:** FreeBSD implementation of `GetDiskStat`.
- **Important symbols/config:** Build tag `//go:build freebsd`; `syscall.Statfs`; computes bytes via `Bsize * Blocks/Bfree/Bavail`.
- **Dependencies:** `syscall`, `github.com/pkg/errors`.
- **Integration role:** Supplies FreeBSD-specific backend while preserving package-level API.
- **Risks:** `Bavail` semantics exclude reserved blocks; callers must choose `Free` vs `Available` intentionally.
- **Study notes:** Error wrapping includes the probed path, useful for diagnostics.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/disk/disk_netbsd.go`
- **Purpose:** NetBSD implementation of `GetDiskStat`.
- **Important symbols/config:** Build tag `//go:build netbsd`; `unix.Statvfs`; uses `Frsize` (fundamental block size) for byte conversion.
- **Dependencies:** `golang.org/x/sys/unix`, `github.com/pkg/errors`.
- **Integration role:** NetBSD backend with `Statvfs` ABI instead of `Statfs`.
- **Risks:** `Frsize` vs other block-size fields is platform-sensitive; changing this can silently skew byte totals.
- **Study notes:** Uses x/sys rather than `syscall`, matching modern Go portability patterns.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/disk/disk_openbsd.go`
- **Purpose:** OpenBSD implementation of `GetDiskStat`.
- **Important symbols/config:** Build tag `//go:build openbsd`; `syscall.Statfs`; OpenBSD field names `F_bsize`, `F_blocks`, `F_bfree`, `F_bavail`.
- **Dependencies:** `syscall`, `github.com/pkg/errors`.
- **Integration role:** OpenBSD backend with struct-field mapping specific to OpenBSD syscall ABI.
- **Risks:** Wrong field mapping would compile-break or misreport; current mapping is explicit and clear.
- **Study notes:** Mirrors logic of other BSD/Unix variants, only struct field names differ.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/disk/disk_unix.go`
- **Purpose:** Default Unix implementation for non-Windows and non-{FreeBSD,NetBSD,OpenBSD}.
- **Important symbols/config:** Build tag `//go:build !windows && !freebsd && !netbsd && !openbsd`; `syscall.Statfs`; `Bsize`-based byte math.
- **Dependencies:** `syscall`, `github.com/pkg/errors`.
- **Integration role:** Catch-all backend (e.g., Linux and other supported Unix targets).
- **Risks:** Broad build tag scope means behavior changes here affect many OS targets.
- **Study notes:** Central path for most container-host environments (especially Linux).

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/disk/disk_windows.go`
- **Purpose:** Windows implementation of `GetDiskStat`.
- **Important symbols/config:** Build tag `//go:build windows`; `windows.UTF16FromString`; `windows.GetDiskFreeSpaceEx`; maps:
  - `Total = totalBytes`
  - `Free = totalFreeBytes`
  - `Available = freeAvailableBytes`
- **Dependencies:** `golang.org/x/sys/windows`, `github.com/pkg/errors`.
- **Integration role:** Windows backend using Win32 API semantics for user-available vs total free space.
- **Risks:** `root` must be a valid Windows path for `GetDiskFreeSpaceEx`; semantic difference between `totalFreeBytes` and `freeAvailableBytes` is important for quota-aware behavior.
- **Study notes:** Avoids `syscall` directly and uses x/sys wrappers, consistent with modern Go Windows interop.

