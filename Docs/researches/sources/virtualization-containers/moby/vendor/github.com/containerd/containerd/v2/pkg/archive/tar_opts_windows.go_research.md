# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/archive/tar_opts_windows.go

Source group: `group-033177-6b05707df7fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/archive/link_default.go`
- **Purpose**: Non-FreeBSD implementation of internal `link(oldname, newname)` wrapper.
- **Important symbols/config**: Build tag `//go:build !freebsd`; `link` delegates to `os.Link`.
- **Dependencies**: Go stdlib `os`.
- **Integration role**: Used by tar apply path when handling hardlink entries (`tar.TypeLink`) in `createTarFile`.
- **Risks**: Behavior inherits platform defaults from `os.Link`; no EINTR retry logic here.
- **Study notes**: This file is part of a per-OS shim pattern; compare with FreeBSD variant for syscall nuances.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/archive/link_freebsd.go`
- **Purpose**: FreeBSD-specific hardlink creation with EINTR-safe syscall behavior.
- **Important symbols/config**: `link` uses `sys.IgnoringEINTR` + `unix.Linkat`; wraps errors as `*os.LinkError`.
- **Dependencies**: `github.com/containerd/containerd/v2/pkg/sys`, `golang.org/x/sys/unix`, stdlib `os`.
- **Integration role**: Same logical integration point as default `link`, but with robust syscall handling on FreeBSD.
- **Risks**: If `Linkat` semantics differ from expectations under special mounts/jails, hardlink apply may fail.
- **Study notes**: Good example of preserving stdlib-style error surface while using lower-level syscalls.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/archive/tar.go`
- **Purpose**: Core OCI-layer tar diff/apply engine (streaming diff generation, whiteout handling, extraction).
- **Important symbols/config**:
- `Diff`/`WriteDiff` orchestrate diff stream generation.
- `Apply`/`applyNaive` orchestrate tar application.
- Whiteout constants: `whiteoutPrefix`, `whiteoutMetaPrefix`, `whiteoutOpaqueDir`.
- Reproducibility: `SourceDateEpoch` integration and timestamp truncation.
- `ChangeWriter` tracks inode/hardlink behavior and emits tar headers/body.
- Path safety helpers: `fs.RootPath`, `hardlinkRootPath`, `validateWhiteout`.
- **Dependencies**: `archive/tar`, `context`, `os/path/filepath/syscall/time`, `containerd/continuity/fs`, `containerd/log`, `containerd/pkg/archive/tarheader`, `containerd/pkg/epoch`, `moby/sys/userns`.
- **Integration role**: Central archive abstraction used by container snapshot/layer lifecycle; encodes OCI whiteout semantics and cross-platform hooks (`createTarFile`, xattr/chown/lchmod/chtimes paths).
- **Risks**:
- Whiteout and path validation bugs can become layer breakout/security issues.
- Ownership/xattr application can fail under userns or restricted FS.
- `applyNaive` is order-sensitive for metadata (handles dir mtimes later; whiteout opq handling uses unpacked-path tracking).
- `copyBuffered(context.TODO(), ...)` in `HandleChange` ignores cancellation during file copy to tar.
- **Study notes**:
- Read with `tar_unix.go`/`tar_windows.go` side-by-side to see platform hook behavior.
- Focus on `includeParents` recursion and inode maps (`inodeSrc`, `inodeRefs`) for hardlink correctness.
- Whiteout policy changed in v2 comments: whiteout timestamps fixed to Unix epoch zero.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/archive/tar_freebsd.go`
- **Purpose**: FreeBSD-specific implementations for node creation, xattr-create semantics, and symlink-aware chmod.
- **Important symbols/config**:
- `mknod` signature adapts to FreeBSD `unix.Mknod`.
- `lsetxattrCreate` ignores `ENOTSUP`/`EEXIST`.
- `lchmod` uses `Fchmodat(..., AT_SYMLINK_NOFOLLOW)`.
- **Dependencies**: `golang.org/x/sys/unix`, stdlib `os`.
- **Integration role**: Backend hooks called from generic tar apply/copy-up logic.
- **Risks**: xattr behavior intentionally lossy on unsupported/existing attrs; may hide metadata drift.
- **Study notes**: Compare with `tar_mostunix.go` to understand FreeBSD-specific syscall signatures/flags.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/archive/tar_mostunix.go`
- **Purpose**: Shared Unix (excluding Windows/FreeBSD) implementations of `mknod`, xattr-create, and `lchmod`.
- **Important symbols/config**:
- Build tag `//go:build !windows && !freebsd`.
- `lsetxattrCreate` uses `unix.XATTR_CREATE`; ignores `ENOTSUP`/`ENODATA`/`EEXIST`.
- `lchmod` skips symlink chmod.
- **Dependencies**: `golang.org/x/sys/unix`, stdlib `os`.
- **Integration role**: Platform shim used by generic archive logic on Linux and similar OSes.
- **Risks**: Ignored xattr errors can mask expected metadata copy-up outcomes.
- **Study notes**: This file plus `tar_unix.go` define most Linux behavior for archive apply.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/archive/tar_opts.go`
- **Purpose**: Option model for diff/apply customization.
- **Important symbols/config**:
- `ApplyOptions`: `Filter`, `ConvertWhiteout`, `Parents`, `NoSameOwner`, internal `applyFunc`.
- `WriteDiffOptions`: `ParentLayers`, internal `writeDiffFunc`, `SourceDateEpoch`.
- Option constructors: `WithFilter`, `WithConvertWhiteout`, `WithNoSameOwner`, `WithParents`, `WithSourceDateEpoch`.
- **Dependencies**: `archive/tar`, `context`, `io`, `time`.
- **Integration role**: Extensibility point for OS-specific and caller-specific behavior injection.
- **Risks**: Misconfigured custom callbacks can bypass expected safety/compatibility behavior.
- **Study notes**: Internal function pointers (`applyFunc`, `writeDiffFunc`) are key for Windows specialization.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/archive/tar_opts_linux.go`
- **Purpose**: Linux overlayfs-specific whiteout conversion logic.
- **Important symbols/config**:
- `OverlayConvertWhiteout`:
- `.wh..wh..opq` -> set `trusted.overlay.opaque=y` on dir.
- `.wh.<name>` -> create char device at original path then `chown`.
- **Dependencies**: `golang.org/x/sys/unix`, stdlib `os/path/filepath/strings`, `archive/tar`.
- **Integration role**: Optional `ConvertWhiteout` for applying OCI layers onto overlay-style semantics.
- **Risks**:
- Requires privileges for `mknod`/`chown`; failures common in unprivileged contexts.
- Relies on trusted xattr namespace availability.
- **Study notes**: This is a policy bridge between OCI whiteout files and overlayfs runtime representation.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/archive/tar_opts_windows.go`
- **Purpose**: Windows layer import/export specializations and option wiring.
- **Important symbols/config**:
- `applyWindowsLayer` uses `winio.RunWithPrivileges` + `ociwclayer.ImportLayerFromTar`.
- `AsWindowsContainerLayer`, `AsWindowsContainerLayerPair`, `WithParentLayers`.
- `writeDiffWindowsLayers` uses `ociwclayer.ExportLayerToTar`.
- **Dependencies**: `github.com/Microsoft/go-winio`, `github.com/Microsoft/hcsshim/pkg/ociwclayer`, `context`, `io`.
- **Integration role**: Replaces naive tar diff/apply with Windows container-layer APIs when opted in.
- **Risks**: Strong privilege requirements (`SeSecurityPrivilege`, backup/restore privileges); failures can be environment/policy-driven.
- **Study notes**: Parent-layer handling is mandatory context for Windows diff export correctness.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/archive/tar_unix.go`
- **Purpose**: Unix-side low-level file/xattr/device/time helpers used by generic tar engine.
- **Important symbols/config**:
- Permission/device helpers: `chmodTarEntry`, `setHeaderForSpecialDevice`, `handleTarTypeBlockCharFifo`.
- FS primitives: `open`, `openFile` (explicit `Chmod`), `mkdir` (post-create `Chmod`).
- Safety/compat: `skipFile` blocks device creation in userns.
- Xattr helpers: `getxattr`, `setxattr` (blocks `trusted.*`), `copyUpXAttrs`.
- Metadata propagation: `copyDirInfo`.
- **Dependencies**: `golang.org/x/sys/unix`, `containerd/continuity/fs`, `containerd/continuity/sysx`, `moby/sys/userns`, stdlib `syscall/runtime`.
- **Integration role**: Platform backend for `tar.go` operations on non-Windows.
- **Risks**:
- Metadata ops are privilege/filesystem dependent (chown/xattr/utimes).
- `setxattr` deliberately rejects `trusted.*`, affecting full-fidelity restores by design.
- FreeBSD `Rdev` edge case handled explicitly to avoid invalid tar headers.
- **Study notes**: Critical for understanding what “apply” really preserves vs intentionally drops on Unix.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/archive/tar_windows.go`
- **Purpose**: Windows-specific helper behavior for generic tar paths.
- **Important symbols/config**:
- `chmodTarEntry` normalizes perms to executable `0755`-style.
- `open`/`openFile` use `moby/sys/sequential` for sequential access optimization.
- `skipFile` ignores names containing `:`.
- Many Unix concepts are no-op/unsupported (`setxattr`, special devices, `lchmod`, xattr copy-up).
- **Dependencies**: `github.com/moby/sys/sequential`, stdlib `archive/tar/errors/fmt/os/strings`.
- **Integration role**: Enables limited generic tar behavior on Windows; full layer semantics typically use `tar_opts_windows.go` path.
- **Risks**:
- Ignoring colon-named files can silently diverge from Linux archive expectations.
- Xattr unsupported by design.
- **Study notes**: Distinguish this helper layer from Windows container-layer API path (which is preferred for real Windows images).

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/archive/time.go`
- **Purpose**: Time bounds and normalization utilities to avoid invalid timestamp syscalls.
- **Important symbols/config**:
- `minTime = Unix(0,0)`.
- `maxTime` computed from `syscall.Timespec.Nsec` width (32-bit vs 64-bit environment).
- `boundTime`, `latestTime`.
- **Dependencies**: `syscall`, `time`, `unsafe`.
- **Integration role**: Used before file time application to keep values syscall-safe and reproducible.
- **Risks**: Out-of-range timestamps are clamped to epoch zero, potentially surprising metadata result.
- **Study notes**: Works with per-OS `chtimes` implementations; prevents overflow-style failures.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/archive/time_unix.go`
- **Purpose**: Unix implementation of `chtimes` without following symlinks.
- **Important symbols/config**: `unix.UtimesNanoAt(..., AT_SYMLINK_NOFOLLOW)` with atime/mtime timespecs.
- **Dependencies**: `golang.org/x/sys/unix`, `time`, `fmt`.
- **Integration role**: Final metadata step for extracted files/dirs in Unix apply path.
- **Risks**: Filesystem or privilege constraints can cause metadata-application failures late in extraction.
- **Study notes**: Symlink no-follow behavior is important for archive safety and correctness.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/archive/time_windows.go`
- **Purpose**: Windows `chtimes` implementation that sets creation time from provided `mtime`.
- **Important symbols/config**:
- Opens file with `FILE_WRITE_ATTRIBUTES` + `FILE_FLAG_BACKUP_SEMANTICS`.
- Calls `windows.SetFileTime` with creation time populated (`mtime`), others nil.
- **Dependencies**: `golang.org/x/sys/windows`, `time`.
- **Integration role**: Windows-side time application backend for archive extraction.
- **Risks**: Semantics differ from Unix (creation-time-focused), so cross-platform timestamp parity is not exact.
- **Study notes**: Comment documents intentional behavior; useful when diagnosing Windows layer timestamp differences.

