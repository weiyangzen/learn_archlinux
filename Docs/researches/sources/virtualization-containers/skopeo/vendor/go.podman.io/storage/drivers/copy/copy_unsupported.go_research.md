# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/copy/copy_unsupported.go

Source group: `group-037548-ed7c4c209101`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/copy/copy_linux.go`
- **Purpose:** Linux+cgo implementation of filesystem copy primitives for container storage, with fast-path data copy (`ioctl(FICLONE)`, `copy_file_range`) and metadata-preserving directory replication (ownership, mode, times, xattrs, links, special files).
- **Important symbols/configuration:** `Mode` (`Content`, `Hardlink`), `DirCopy`, `CopyRegular`, `CopyRegularToFile`, `doCopyWithFileRange`, `doCopyXattrs`; build tag `//go:build cgo`; runtime feature toggles via shared `*copyWithFileRange`/`*copyWithFileClone` booleans.
- **Copy strategy details:** `CopyRegularToFile` attempts reflink clone first, then `copy_file_range`, then buffered copy (`pools.Copy`). On `EXDEV`/`ENOSYS` it disables incompatible fast paths for subsequent files in the same run.
- **Dependencies:** `golang.org/x/sys/unix` syscalls (`CopyFileRange`, `Mknod`, `Mkfifo`, `SYS_IOCTL`), storage helpers (`idtools`, `system`, `unshare`, `pools`), plus `syscall.Stat_t` for low-level inode/device/timestamp data.
- **Integration role:** Core low-level copy path used by storage drivers (notably overlay-style workflows). `doCopyXattrs` explicitly preserves `trusted.overlay.opaque` (rootful only), which is important for overlay upper-layer semantics.
- **Risks/edge cases:** `Hardlink` mode can fail across filesystems (`os.Link` with no fallback); rootless mode skips device-node recreation (intentional but lossy); xattr copy is selective (`security.capability`, `user.*`, `trusted.overlay.opaque`) so other attrs may be dropped; `doCopyWithFileRange` does not guard against a zero-byte copy result with no error, which could theoretically stall the loop.
- **Study notes:** The `copiedFiles` map (`dev`,`ino`) preserves hardlink topology when doing content copies; directory mtimes are deferred via `dirsToSetMtimes` so later writes don’t clobber restored timestamps.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/copy/copy_unsupported.go`
- **Purpose:** Non-Linux or non-cgo fallback implementation maintaining API compatibility with reduced feature set.
- **Important symbols/configuration:** build tag `//go:build !linux || !cgo`; `Mode` only defines `Content`; `DirCopy`, `CopyRegular`, and `CopyRegularToFile` exist with same signatures as Linux version.
- **Behavior differences:** `DirCopy` and `CopyRegular` delegate to `chrootarchive.NewArchiver(nil).CopyWithTar(...)`; hardlink mode and explicit xattr-control arguments are ignored.
- **Dependencies:** standard `io`/`os` plus `go.podman.io/storage/pkg/chrootarchive`.
- **Integration role:** Provides portable fallback so callers can use a uniform `copy` package API regardless of platform/build flags.
- **Risks/edge cases:** Semantic drift from Linux path (no `Hardlink` mode, no explicit fast-path clone/range copy toggles, metadata/xattr fidelity depends on tar archiver behavior); potential performance overhead from tar-based copy.
- **Study notes:** Unused params (`fileinfo`, copy flags, mode/xattrs in `DirCopy`) are intentional for cross-platform signature stability.

