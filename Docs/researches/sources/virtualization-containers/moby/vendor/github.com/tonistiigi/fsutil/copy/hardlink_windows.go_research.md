# Research: sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/copy/hardlink_windows.go

Source group: `group-034038-093ac17c67f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `copy.go`
- **Purpose:** Core recursive copy engine with `cp -a`-like semantics (metadata, links, devices, xattrs, filtering, wildcard expansion).
- **Important symbols/config:** `Copy`, `CopyInfo`, `Opt` helpers (`WithChown`, include/exclude, xattr handler, wildcard, mode/modeStr, `AlwaysReplaceExistingDestPaths`), `copier.copy`, `prepareTargetDir`, `copyDirectory`, `removeTargetIfNeeded`, `fixCreatedParentDirs`.
- **Dependencies:** `containerd/continuity/fs` (`RootPath`), `moby/patternmatcher`, `tonistiigi/dchapes-mode` for symbolic mode parsing, `tonistiigi/fsutil` change notifications, stdlib `os/filepath/context`.
- **Integration role:** Entry point used by higher-level fs sync/copy flows; delegates platform-specific metadata/data copy to OS-tagged files.
- **Risks:** Explicitly marked unsafe outside containerized environments; symlink/path traversal complexity; `os.RemoveAll` when replacement enabled; wildcard walk cost; include/exclude logic can be subtle with negation patterns; TOCTOU between stat/create operations.
- **Study notes:** Understand ordering: resolve target -> mkdir parents -> optional wildcard expansion -> per-source `copy`; pattern checks happen before `Lstat` to avoid Windows access errors.

### `copy_darwin.go`
- **Purpose:** macOS file data copy implementation with fast clone fallback.
- **Important symbols/config:** `copyFile` tries `unix.Clonefileat(..., CLONE_NOFOLLOW)` then falls back to buffered copy; `mknod`.
- **Dependencies:** `golang.org/x/sys/unix`, `io.CopyBuffer`, shared `bufferPool`.
- **Integration role:** Darwin-specific backend for regular-file content copy/device creation.
- **Risks:** Clone fallback only on selected errors (`EINVAL`, `EXDEV`); other clone errors abort.
- **Study notes:** Good performance path on APFS via clone (copy-on-write semantics).

### `copy_freebsd.go`
- **Purpose:** FreeBSD regular-file and device-node copy primitives.
- **Important symbols/config:** `copyFile` buffered stream copy; `mknod` signature uses `uint64(rDev)`.
- **Dependencies:** `x/sys/unix`, shared `bufferPool`.
- **Integration role:** Supplies FreeBSD implementations consumed by generic copy logic.
- **Risks:** No kernel accelerated copy path; large copies depend on userspace throughput.
- **Study notes:** Compare `mknod` signature differences vs Linux/OpenBSD.

### `copy_linux.go`
- **Purpose:** Linux metadata/timestamp handling plus optimized file content copy.
- **Important symbols/config:** `copyFileInfo`, `copyFileTimestamp`, `copyFileContent` using `unix.CopyFileRange` with fallback to `io.CopyBuffer`; honors `modeSet`/`mode` and suid/sgid/sticky bits.
- **Dependencies:** `syscall.Stat_t`, `x/sys/unix`, shared `Chown/Utimes` helpers.
- **Integration role:** Main Linux backend for ownership/mode/time propagation and efficient data copy.
- **Risks:** `CopyFileRange` behavior varies by fs/kernel; fallback only on first-call specific errors; assumes `fi.Sys().(*syscall.Stat_t)` type.
- **Study notes:** Hardlink preservation is handled in `copy.go`; this file focuses on per-node metadata/data operations.

### `copy_nowindows.go`
- **Purpose:** Non-Windows xattr and device-node copy helpers.
- **Important symbols/config:** `copyXAttrs` (`LListxattr/LGetxattr/LSetxattr`), `copyDevice` (uses `Stat_t.Rdev`, masks `S_IFSOCK`).
- **Dependencies:** `containerd/continuity/sysx`, `syscall`, shared `mknod`.
- **Integration role:** Enables metadata fidelity on Unix-like systems.
- **Risks:** xattr copy may fail per key; behavior depends on `XAttrErrorHandler`; device copy may be privilege-sensitive.
- **Study notes:** Socket nodes are converted to stub via mode masking.

### `copy_otherbsd.go`
- **Purpose:** OpenBSD/NetBSD file copy and `mknod` primitives.
- **Important symbols/config:** Buffered `copyFileContent`; `mknod`.
- **Dependencies:** `x/sys/unix`, shared `bufferPool`.
- **Integration role:** Platform backend for non-FreeBSD BSD variants.
- **Risks:** Userspace copy only; no clone/range optimization.
- **Study notes:** Pairs with `copy_unix.go` for metadata operations on these OSes.

### `copy_unix.go`
- **Purpose:** Shared metadata/timestamp copy for Solaris/Darwin/*BSD.
- **Important symbols/config:** `copyFileInfo`, `copyFileTimestamp`, `getUIDGID`; mode override logic mirrors Linux path.
- **Dependencies:** `syscall.Stat_t`, `x/sys/unix`, `StatAtime/StatMtime` abstraction.
- **Integration role:** Common Unix metadata implementation excluding Linux.
- **Risks:** Relies on correct per-OS `Stat*` implementations; symlink chmod intentionally skipped.
- **Study notes:** Build tags partition responsibilities cleanly: this + per-OS file-data copy files.

### `copy_windows.go`
- **Purpose:** Windows-specific metadata copy, ACL/owner handling, and file content copy.
- **Important symbols/config:** `copyFileInfo` rejects non-octal `ModeStr`; gets source owner/DACL (`GetNamedSecurityInfo`), either applies custom `chown` or clones security info with elevated privileges; `copyXAttrs` no-op; `copyDevice` unsupported.
- **Dependencies:** `golang.org/x/sys/windows`, `Microsoft/go-winio`, `io.CopyBuffer`.
- **Integration role:** Windows backend for ownership/security semantics where Unix uid/gid/xattr/device concepts differ.
- **Risks:** Privilege escalation requirements (`SeRestorePrivilege`, `SeTakeOwnershipPrivilege`) can fail; ACL propagation errors may block copy; limited feature parity (no devices/xattrs).
- **Study notes:** `getUIDGID` is stubbed `(0,0)`; ownership uses SID in `User`.

### `hardlink.go`
- **Purpose:** Hardlink tracking to preserve link relationships during copy.
- **Important symbols/config:** `GetLinkInfo` public wrapper; `getLinkSource` maintains `inode -> first path` map.
- **Dependencies:** Platform-specific `getLinkInfo`.
- **Integration role:** Used in copy flow before file content duplication; creates hardlinks instead of duplicate copies when possible.
- **Risks:** Correctness depends on inode identity scope and traversal order.
- **Study notes:** If first encounter stores path, subsequent encounters link to it.

### `hardlink_unix.go`
- **Purpose:** Unix hardlink detection implementation.
- **Important symbols/config:** `getLinkInfo` returns inode + `s.Nlink > 1` and excludes directories.
- **Dependencies:** `syscall.Stat_t`.
- **Integration role:** Supplies inode identity for hardlink preservation.
- **Risks:** Requires `fi.Sys()` to be `*syscall.Stat_t`.
- **Study notes:** Directory links are intentionally ignored.

### `hardlink_windows.go`
- **Purpose:** Windows fallback hardlink detection.
- **Important symbols/config:** `getLinkInfo` always returns `(0,false)`.
- **Dependencies:** none beyond `os.FileInfo` type.
- **Integration role:** Disables hardlink preservation logic on Windows in this vendor version.
- **Risks:** Hardlinked files are copied as independent files.
- **Study notes:** Simplifies behavior but loses dedup fidelity.

### `mkdir.go`
- **Purpose:** Custom recursive mkdir with ownership/time application and created-dir tracking.
- **Important symbols/config:** `MkdirAll(path, perm, user, tm)` returns `[]createdDirs` for deferred timestamp fixup.
- **Dependencies:** shared `fixRootDirectory`, `Chown`, `Utimes`; stdlib `os/syscall`.
- **Integration role:** Used before and during copy to prepare destinations and later restore parent dir mtimes.
- **Risks:** Recursive path handling must avoid malformed roots; partial creation can leave side effects if later steps fail.
- **Study notes:** Forked from `os.MkdirAll` but extended for metadata policy.

### `mkdir_unix.go`
- **Purpose:** Unix implementations of root-fix, utime, and chown helpers.
- **Important symbols/config:** `Utimes` uses `unix.UtimesNanoAt(..., AT_SYMLINK_NOFOLLOW)`; `Chown` uses `os.Lchown`.
- **Dependencies:** `x/sys/unix`, `pkg/errors`.
- **Integration role:** Backend for mkdir/copy metadata operations on non-Windows.
- **Risks:** Requires permissions/capabilities for `Lchown`; symlink timestamp behavior platform-dependent.
- **Study notes:** `fixRootDirectory` no-op on Unix.

### `mkdir_windows.go`
- **Purpose:** Windows path/timestamp/ownership helpers for mkdir/copy paths.
- **Important symbols/config:** `fixRootDirectory` adjusts `\\?\c:` root; `Utimes` avoids symlink timestamp writes; `Chown` resolves SID (default container admin SID), builds ACL, applies via `SetNamedSecurityInfo` under privileges.
- **Dependencies:** `windows`, `go-winio`, `syscall`.
- **Integration role:** Provides Windows-specific ownership semantics for created dirs/files.
- **Risks:** SID conversion/ACL creation/privilege operations are failure points; default SID assumption is container-centric.
- **Study notes:** `Chown` sets both owner and DACL, not just owner metadata.

### `stat_bsd.go`
- **Purpose:** BSD-compatible stat timestamp field adapters (Darwin/FreeBSD/NetBSD).
- **Important symbols/config:** `StatAtime -> Atimespec`, `StatMtime -> Mtimespec`.
- **Dependencies:** `syscall.Stat_t`.
- **Integration role:** Normalizes timestamp extraction for `copyFileTimestamp`.
- **Risks:** Build-tag correctness is critical; wrong field mapping breaks time preservation.
- **Study notes:** Simple but central to cross-platform timestamp fidelity.

### `stat_openbsd.go`
- **Purpose:** OpenBSD timestamp adapter.
- **Important symbols/config:** `StatAtime -> Atim`, `StatMtime -> Mtim`.
- **Dependencies:** `syscall.Stat_t`.
- **Integration role:** OpenBSD-specific variant of stat abstraction.
- **Risks:** Same mapping sensitivity as other stat adapters.
- **Study notes:** Separate file exists due to struct field naming differences.

### `stat_sysv.go`
- **Purpose:** Linux/DragonFly/Solaris timestamp adapter.
- **Important symbols/config:** `StatAtime -> Atim`, `StatMtime -> Mtim`.
- **Dependencies:** `syscall.Stat_t`.
- **Integration role:** Shared timestamp abstraction for SysV-style stat fields.
- **Risks:** Kernel/ABI mismatches would impact timestamp copying.
- **Study notes:** Keeps `copy_*` metadata code OS-agnostic via tiny indirection.

