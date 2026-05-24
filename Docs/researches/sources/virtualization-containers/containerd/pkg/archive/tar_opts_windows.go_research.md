# Research: sources/virtualization-containers/containerd/pkg/archive/tar_opts_windows.go

Source group: `group-028503-ebce1ab85504`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/pkg/archive/issues_test.go`
- **Purpose:** Regression test for backward-compatibility: verifies a gzip’d tar created by older Go/containerd behavior (pre-Go 1.8 style long-name handling) can still be applied.
- **Important symbols/config:** `TestPrefixHeaderReadable`, embedded `testFile` byte blob, `WithNoSameOwner()`, root-only requirement via `testutil.RequiresRoot`.
- **Dependencies:** `compression.DecompressStream`, `Apply`, stdlib path/file checks.
- **Integration role:** Guards `Apply` + tar reader behavior against historical archive format regressions.
- **Risks/study notes:** Test relies on hardcoded archive bytes and root privileges; failures likely indicate compatibility break in decompression/header/path handling.

## `sources/virtualization-containers/containerd/pkg/archive/link_default.go`
- **Purpose:** Default hardlink implementation for non-FreeBSD builds.
- **Important symbols/config:** Build tag `!freebsd`; `link(oldname, newname)` wraps `os.Link`.
- **Dependencies:** stdlib `os`.
- **Integration role:** OS abstraction consumed by tar apply path (`createTarFile` for `tar.TypeLink`).
- **Risks/study notes:** No EINTR retry here; behavior delegated to Go runtime/syscall layer on supported OSes.

## `sources/virtualization-containers/containerd/pkg/archive/link_freebsd.go`
- **Purpose:** FreeBSD-specific hardlink implementation with EINTR handling.
- **Important symbols/config:** `link` uses `unix.Linkat` wrapped by `sys.IgnoringEINTR`; wraps errors as `os.LinkError`.
- **Dependencies:** `golang.org/x/sys/unix`, containerd `pkg/sys`.
- **Integration role:** Drops into same `createTarFile` hardlink path but with FreeBSD-safe syscall semantics.
- **Risks/study notes:** Divergent behavior from default path is intentional; useful when debugging FreeBSD-only flaky link creation.

## `sources/virtualization-containers/containerd/pkg/archive/tar.go`
- **Purpose:** Core archive diff/apply engine for OCI-layer semantics (whiteouts, hardlinks, metadata, xattrs, timestamps).
- **Important symbols/config:**  
  - Public API: `Diff`, `WriteDiff`, `Apply`.  
  - Core implementations: `writeDiffNaive`, `applyNaive`, `createTarFile`, `ChangeWriter`.  
  - OCI constants: `whiteoutPrefix`, `whiteoutOpaqueDir`, `paxSchilyXattr`.  
  - Reproducibility/time: `WithSourceDateEpoch`, timestamp truncation/bounding, whiteout timestamp fixed to Unix epoch.
- **Dependencies:** `archive/tar`, `continuity/fs` (`Changes`, `RootPath`, hardlink info), `epoch` context, `tarheader`, `moby/sys/userns`, platform helpers (`link`, `mknod`, `lchmod`, xattr helpers), logging.
- **Integration role:** Central package behavior; other OS-specific files provide syscall adapters, options files inject alternate behaviors (overlay/windows).
- **Risks:**  
  - Security-sensitive path/symlink/hardlink handling (`fs.RootPath`, `hardlinkRootPath`, `validateWhiteout`) is complex and regression-prone.  
  - Metadata application (`Lchown`, xattrs, chmod, chtimes) can fail per-FS/per-namespace.  
  - Recursive parent inclusion (`includeParents`) and hardlink bookkeeping can affect diff determinism/order.
- **Study notes:** Read in flow order: `Apply` → `applyNaive` → `createTarFile`; then `WriteDiff` → `ChangeWriter.HandleChange`. Pay close attention to whiteout conversion and hardlink inode maps.

## `sources/virtualization-containers/containerd/pkg/archive/tar_freebsd.go`
- **Purpose:** FreeBSD syscall compatibility wrappers used by archive apply/copy-up logic.
- **Important symbols/config:** FreeBSD `mknod` signature wrapper, `lsetxattrCreate` error normalization, `lchmod` via `Fchmodat(...AT_SYMLINK_NOFOLLOW)`.
- **Dependencies:** `golang.org/x/sys/unix`, stdlib `os`.
- **Integration role:** Backend for generic tar apply helpers in `tar_unix.go` / `tar.go`.
- **Risks/study notes:** Xattr behavior differs from Linux (`ENOTSUP`/`EEXIST` suppression); relevant for portability tests.

## `sources/virtualization-containers/containerd/pkg/archive/tar_linux_test.go`
- **Purpose:** Linux overlayfs-focused integration tests for diff/apply semantics.
- **Important symbols/config:** `TestOverlayApply`, `TestOverlayApplyNoParents`, `overlayDiffApplier`, usage of `OverlayConvertWhiteout` and `WithParents`.
- **Dependencies:** overlay mount utils, `mount`, `continuity/fs/fstest`, `WriteDiff`, `Apply`.
- **Integration role:** Validates real overlay stacking behavior across repeated layer applies.
- **Risks/study notes:** Root + overlayfs support required; tests can be environment-sensitive (kernel/filesystem support).

## `sources/virtualization-containers/containerd/pkg/archive/tar_mostunix.go`
- **Purpose:** Unix (excluding Windows/FreeBSD) implementations for node creation, xattr copy-up create semantics, and safe chmod.
- **Important symbols/config:** Build tag `!windows && !freebsd`; `mknod`, `lsetxattrCreate` with `XATTR_CREATE`, symlink-aware `lchmod`.
- **Dependencies:** `golang.org/x/sys/unix`, stdlib `os`.
- **Integration role:** Shared syscall layer backing generic tar extraction and xattr propagation.
- **Risks/study notes:** Ignored errors (`ENOTSUP`, `ENODATA`, `EEXIST`) are intentional for compatibility but can hide unexpected FS limitations.

## `sources/virtualization-containers/containerd/pkg/archive/tar_opts.go`
- **Purpose:** Option model for `Apply` and `WriteDiff`.
- **Important symbols/config:** `ApplyOptions`, `WriteDiffOptions`, `ApplyOpt`, `WriteDiffOpt`, `WithFilter`, `WithConvertWhiteout`, `WithNoSameOwner`, `WithParents`, `WithSourceDateEpoch`.
- **Dependencies:** `archive/tar`, `context`, `time`.
- **Integration role:** Decouples core logic from policy knobs (ownership, parent attr inheritance, whiteout conversion, reproducibility).
- **Risks/study notes:** Option interactions matter (e.g., custom whiteout converter + parents + no-same-owner).

## `sources/virtualization-containers/containerd/pkg/archive/tar_opts_linux.go`
- **Purpose:** Linux overlay-specific whiteout conversion hook.
- **Important symbols/config:** `OverlayConvertWhiteout` maps OCI whiteouts to overlayfs semantics (`trusted.overlay.opaque`, char device whiteouts).
- **Dependencies:** `golang.org/x/sys/unix`, stdlib path/os.
- **Integration role:** Passed into `Apply` via `WithConvertWhiteout` for overlay snapshot behavior.
- **Risks/study notes:** Requires privileges for `Mknod`/`Chown`; failure here breaks layer apply for deletions/opaque dirs.

## `sources/virtualization-containers/containerd/pkg/archive/tar_opts_windows.go`
- **Purpose:** Windows-specific layer import/export option hooks.
- **Important symbols/config:** `AsWindowsContainerLayer`, `AsWindowsContainerLayerPair`, `WithParentLayers`, internal `applyWindowsLayer`/`writeDiffWindowsLayers`.
- **Dependencies:** `go-winio` privilege helper, `hcsshim/ociwclayer`.
- **Integration role:** Replaces naive Unix-style apply/diff with native Windows container layer APIs.
- **Risks/study notes:** Depends on Windows privileges (`SeSecurityPrivilege`, plus caller-held backup/restore privileges).

## `sources/virtualization-containers/containerd/pkg/archive/tar_test.go`
- **Purpose:** Broad non-Windows integration/regression suite for apply/diff correctness, security edge cases, hardlinks/symlinks/whiteouts/xattrs, reproducibility.
- **Important symbols/config:**  
  - High-coverage tests: `TestBreakouts`, `TestDiffTar`, `TestSourceDateEpoch`, `TestDiffApply`, `TestApplyTar`.  
  - Helpers: `makeWriterToTarTest`, `makeDiffTarTest`, validators (`fileEntry`, `linkEntry`, `whiteoutEntry`, etc.).
- **Dependencies:** `continuity/fs/fstest`, `tartest`, external `tar` command for some flows, digest lib.
- **Integration role:** Primary safety net for the package’s security and format semantics.
- **Risks/study notes:** Some tests are OS-conditional or root-sensitive; breakout tests document expected behavior for tricky symlink/hardlink paths and whiteout validation boundaries.

## `sources/virtualization-containers/containerd/pkg/archive/tar_unix.go`
- **Purpose:** Shared Unix implementation for file ops, special device handling, xattr handling, directory metadata/xattr copy-up.
- **Important symbols/config:** `openFile`/`mkdir` enforce explicit modes post-create, `skipFile` blocks device nodes in userns, `handleTarTypeBlockCharFifo`, `setxattr` blocks `trusted.*`.
- **Dependencies:** `unix`, `continuity/fs`, `continuity/sysx`, `moby/sys/userns`.
- **Integration role:** Core platform backend used by `tar.go` on non-Windows systems.
- **Risks/study notes:** Permission/userns/xattr behavior varies strongly by FS and runtime; this file is key when apply works on one host but fails on another.

## `sources/virtualization-containers/containerd/pkg/archive/tar_windows.go`
- **Purpose:** Windows backend for generic archive routines when not using hcsshim layer mode.
- **Important symbols/config:** Windows permission normalization in `chmodTarEntry`, sequential file opens, `skipFile` for colon-containing names, xattrs unsupported.
- **Dependencies:** `moby/sys/sequential`, stdlib.
- **Integration role:** Platform-specific primitives used by common `tar.go` logic on Windows.
- **Risks/study notes:** Intentional semantic differences vs Unix (xattrs/device files/symlink chmod behavior).

## `sources/virtualization-containers/containerd/pkg/archive/time.go`
- **Purpose:** Time safety helpers for filesystem timestamp application.
- **Important symbols/config:** `minTime` (Unix epoch), runtime-derived `maxTime` based on timespec width, `boundTime`, `latestTime`.
- **Dependencies:** `syscall`, `unsafe`, `time`.
- **Integration role:** Prevents invalid timestamp syscalls during apply.
- **Risks/study notes:** Out-of-range times are clamped to epoch, which may hide original metadata but avoids hard failures.

## `sources/virtualization-containers/containerd/pkg/archive/time_unix.go`
- **Purpose:** Unix `chtimes` implementation using nanosecond syscalls and no symlink follow.
- **Important symbols/config:** `unix.UtimesNanoAt(..., AT_SYMLINK_NOFOLLOW)`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Final metadata application step for extracted entries and deferred directory timestamps.
- **Risks/study notes:** Timestamp syscall failures surface directly and can fail apply near completion.

## `sources/virtualization-containers/containerd/pkg/archive/time_windows.go`
- **Purpose:** Windows `chtimes` implementation that sets creation time from modtime.
- **Important symbols/config:** `CreateFile(FILE_WRITE_ATTRIBUTES|FILE_FLAG_BACKUP_SEMANTICS)` + `SetFileTime`.
- **Dependencies:** `golang.org/x/sys/windows`.
- **Integration role:** Windows-specific timestamp behavior for apply path.
- **Risks/study notes:** Semantics differ from Unix (creation time explicitly set, access/modify nil in call).

