# Research: sources/virtualization-containers/containerd/internal/fsview/overlay_linux_test.go

Source group: `group-028490-54b8fcb34dd0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/internal/fsview/mount.go`
- **Purpose:** Entry point for turning a `[]mount.Mount` chain into a read-only `View` (`fs.FS` + `Close`) without performing kernel mounts.
- **Important symbols/config:** `View`, `newView` (preserves `fs.ReadLinkFS`), `FSMounts` (uses last mount as effective view), `resolveMount`, built-ins `openBind`/`openOverlay`/`openFormatMount`, template-driven `resolveOverlayValue` with funcs `source`, `mount`, `overlay`.
- **Dependencies:** `core/mount`, `errdefs`, `os.OpenRoot`, `text/template`, and `NewOverlayFS` from `overlay.go`; also plugin hooks via `registered` handlers.
- **Integration role:** Dispatch layer between mount metadata and concrete filesystem views; enables plugin mount types and `format/.../overlay` template composition across preceding mounts.
- **Risks:** Cleanup complexity (must close all partially opened layers on errors), template expression errors can surface late at execute time, `format` support is narrow (`.../overlay` only), and precedence behavior depends on option order (`upperdir` and `lowerdir` parsing).
- **Study notes:** `splitTemplateSuffix` supports `{{ mount 0 }}/sub` by applying `fs.Sub` post-template; `resolveMount` first tries handlers, then built-ins.

### `sources/virtualization-containers/containerd/internal/fsview/mount_format_test.go`
- **Purpose:** Validates `format/overlay` template semantics and error behavior.
- **Important symbols/config:** Uses `lowerdir={{ overlay 1 0 }}`, `lowerdir={{ mount 0 }}`, and unsupported mount case expecting `errdefs.ErrNotImplemented`.
- **Dependencies:** `fsview.FSMounts`, generated EROFS fixtures (`makeBaseErofs`, `makeUpper1Erofs`), `testify`.
- **Integration role:** Regression coverage for template expansion, reversed overlay ranges, and mount-index lookup in formatted mount options.
- **Risks:** Tests rely on EROFS tooling/environment from shared helpers; may skip in limited CI environments.
- **Study notes:** Confirms overlay ordering rule (leftmost lowerdir has higher priority in this implementation context).

### `sources/virtualization-containers/containerd/internal/fsview/mount_test.go`
- **Purpose:** End-to-end behavior tests for `FSMounts` across bind, EROFS, overlay composition, symlink resolution, whiteout/opaque semantics, and suffix templates.
- **Important symbols/config:** Helper builders (`makeEROFSFromTar`, `mergeEROFSLayers`, `makeBaseErofs`, `makeUpper1Erofs`, `makeUpper2Erofs`), runtime guard `skipIfNoMkfsErofs`.
- **Dependencies:** `erofsutils`, `tartest`, external `mkfs.erofs`, plugin import `_ .../plugins/mount/fsview/erofs`.
- **Integration role:** Verifies that mount->view conversion integrates with plugin handlers and overlay resolution logic under realistic layered images.
- **Risks:** High external dependency surface (`mkfs.erofs` presence/features), time-based tar metadata, and shell command reliance can cause environment-sensitive behavior.
- **Study notes:** `TestFSMountsLast` documents key contract: only the last mount is treated as the final visible view.

### `sources/virtualization-containers/containerd/internal/fsview/overlay.go`
- **Purpose:** Core overlay filesystem implementation over generic `fs.FS` layers (upper-to-lower), including symlink-aware resolution and merged directory reads.
- **Important symbols/config:** `OverlayOpaqueXattrs`, `maxSymlinks`, `overlayFS`, `resolve` (component-wise symlink resolution), `lstatDirect`/`readlinkDirect`/`openDirect`, `overlayDir.ReadDir`.
- **Dependencies:** Standard `io/fs`, `path`, `syscall`; platform-specific helpers `isOpaque`/`isWhiteout` from `overlay_linux.go` or `overlay_other.go`.
- **Integration role:** Underpins both native `overlay` mount handling and synthetic `format/.../overlay` composition; central logic for whiteout/opaque interpretation.
- **Risks:** `hasOpaqueParent` repeatedly opens parent dirs (costly on deep paths), behavior degrades if layer lacks `fs.ReadLinkFS` (`lstat` fallback follows symlink), and symlink recursion correctness depends on depth/cleaning logic.
- **Study notes:** Intermediate symlinks are resolved at overlay level, enabling cross-layer target replacement correctness (not just per-layer path walking).

### `sources/virtualization-containers/containerd/internal/fsview/overlay_erofs_test.go`
- **Purpose:** Tests overlay semantics specifically with EROFS-backed filesystems and plugin-backed mount views.
- **Important symbols/config:** Direct `erofs.Open` usage, `NewOverlayFS([]fs.FS{upper, base})`, whiteout assertions via char-device metadata, and FSMounts single/multi-layer paths.
- **Dependencies:** `github.com/erofs/go-erofs`, EROFS plugin side-effect import, shared EROFS fixture helpers.
- **Integration role:** Confirms fsview overlay logic interoperates with EROFS stat/xattr behavior and plugin-provided views.
- **Risks:** Assumes whiteout materialization details from EROFS conversion; environment/toolchain differences can affect fixture generation.
- **Study notes:** Includes low-level whiteout detection check (`Rdev==0`) to validate expectations used by `isWhiteout`.

### `sources/virtualization-containers/containerd/internal/fsview/overlay_linux.go`
- **Purpose:** Linux-specific detection of opaque dirs and whiteouts using real xattrs/stat data, with plugin fallback.
- **Important symbols/config:** `getxattr` via `unix.Fgetxattr` for `*os.File`, `isOpaque` checking `"trusted.overlay.opaque"`/`"user.overlay.opaque"` equals `"y"`, `isWhiteout` char-device + `Stat_t.Rdev==0`.
- **Dependencies:** `golang.org/x/sys/unix`, `syscall`, `registered` handler hooks.
- **Integration role:** Supplies canonical overlay metadata interpretation for local files and plugin-backed files in Linux runtime.
- **Risks:** Fixed xattr buffer size (256 bytes) could truncate unusually long values; non-`*os.File` paths rely on handler support for xattrs/whiteouts.
- **Study notes:** Plugin hooks allow non-kernel filesystems (e.g., archive-backed) to emulate overlay metadata checks.

### `sources/virtualization-containers/containerd/internal/fsview/overlay_linux_test.go`
- **Purpose:** Broad behavior tests for overlay logic on Linux, including whiteouts, read-dir merging, symlink traversal, absolute symlinks, chain resolution, and dir->file replacement edge case.
- **Important symbols/config:** Uses `fstest.MapFS` for synthetic layers and real temp dirs for symlink/xattr scenarios; checks `fs.ErrNotExist` normalization.
- **Dependencies:** `fsview.FSMounts`, `mount.Mount` with `overlay` lowerdir option, `unix.Setxattr`.
- **Integration role:** Regression suite for tricky path resolution semantics and overlay compatibility expectations.
- **Risks:** Some tests are Linux/FS-feature dependent (xattr set support); comments indicate historical error-shape confusion being guarded (`not a directory` vs `ErrNotExist`).
- **Study notes:** Demonstrates design intent that cross-layer symlink targets should resolve through overlay namespace, not fixed originating layer.

### `sources/virtualization-containers/containerd/internal/fsview/overlay_other.go`
- **Purpose:** Non-Linux fallback for opaque/whiteout detection using only registered handlers.
- **Important symbols/config:** `//go:build !linux`, `getxattr`/`isOpaque`/`isWhiteout` implemented without syscall introspection.
- **Dependencies:** `registered` plugin hooks.
- **Integration role:** Keeps overlay package portable while delegating platform/filesystem specifics to external handlers.
- **Risks:** Without suitable handlers, opaque/whiteout behavior may be incomplete on non-Linux platforms.
- **Study notes:** Semantic parity with Linux path is best-effort; correctness depends on handler ecosystem.

### `sources/virtualization-containers/containerd/internal/fsview/register.go`
- **Purpose:** Extensibility registry for mount/view and metadata behavior.
- **Important symbols/config:** `FSHandler` (`HandleMount`, `Getxattr`, `IsWhiteout`), global `registered`, `Register`.
- **Dependencies:** `core/mount`, `io/fs`.
- **Integration role:** Plugin seam used by mount resolution and overlay metadata logic to support filesystems beyond built-in bind/overlay/format handling.
- **Risks:** Global mutable slice has no synchronization; registration ordering affects handler precedence in `resolveMount`.
- **Study notes:** Handler contract expects `HandleMount` to return `errdefs.ErrNotImplemented` for fallthrough, matching dispatcher logic in `mount.go`.

