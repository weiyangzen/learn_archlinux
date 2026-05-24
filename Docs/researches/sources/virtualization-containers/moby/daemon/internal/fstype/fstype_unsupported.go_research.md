# Research: sources/virtualization-containers/moby/daemon/internal/fstype/fstype_unsupported.go

Source group: `group-032454-3406dd743618`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/internal/fstype/fstype.go`

**Purpose**
- Defines the filesystem “magic number” type (`FsMagic`), known constants, name mapping, and exported API `GetFSMagic`.

**Important symbols / configuration**
- `type FsMagic uint32`: canonical type for filesystem IDs.
- `FsMagic*` constants: hardcoded magic values for many filesystems (`aufs`, `btrfs`, `ext`, `overlay`, `xfs`, `zfs`, etc.).
- `FsMagicUnsupported`: sentinel for platforms where detection is unavailable.
- `var FsNames map[FsMagic]string`: lookup from magic to human-readable name.
- `GetFSMagic(rootpath string) (FsMagic, error)`: public entry point delegating to platform-specific `getFSMagic`.

**Dependencies**
- No direct imports in this file; depends on same-package platform implementations of `getFSMagic`.

**Integration role**
- Acts as the cross-platform contract layer: callers use one API, while OS-specific files provide implementation.
- Centralizes filesystem ID taxonomy and name normalization used by daemon internals.

**Risks**
- `FsNames` is not exhaustive for every possible kernel filesystem type; unknown IDs require fallback handling by callers.
- Name choices are coarse in places (e.g., `extfs` instead of ext2/3/4 differentiation), which may limit precision.
- Constant correctness is critical; incorrect magic values would misclassify backing storage.

**Study notes**
- This file is the semantic core; platform files only provide detection mechanics.
- Good place to extend when adding support for new filesystem types or user-facing names.

---

### `sources/virtualization-containers/moby/daemon/internal/fstype/fstype_linux.go`

**Purpose**
- Linux implementation of filesystem detection via `statfs`.

**Important symbols / configuration**
- `getFSMagic(rootpath string) (FsMagic, error)`:
  - calls `unix.Statfs(rootpath, &buf)`
  - returns `FsMagic(buf.Type)` on success
  - returns `(0, err)` on failure

**Dependencies**
- `golang.org/x/sys/unix` for `Statfs` and `Statfs_t`.

**Integration role**
- Provides the actual runtime detection path used by `GetFSMagic` on Linux builds.

**Risks**
- Returns raw magic even if not in `FsNames`; callers must handle unknown values safely.
- Path accessibility/permissions/missing path errors bubble up directly.
- Cast assumes compatibility with `uint32` representation; generally true for Linux FS magic usage but still a type-boundary point.

**Study notes**
- Error behavior differs from unsupported platforms: Linux returns real syscall errors, not `FsMagicUnsupported`.
- Detection is path-based; result reflects filesystem mounted at `rootpath`.

---

### `sources/virtualization-containers/moby/daemon/internal/fstype/fstype_unsupported.go`

**Purpose**
- Non-Linux fallback implementation for builds where filesystem magic detection is not supported.

**Important symbols / configuration**
- Build tag: `//go:build !linux`.
- `getFSMagic(rootpath string) (FsMagic, error)` always returns `(FsMagicUnsupported, nil)`.

**Dependencies**
- None beyond package-local symbols.

**Integration role**
- Ensures API compatibility across platforms without surfacing hard errors solely due to unsupported detection.

**Risks**
- Silent “unsupported” (`nil` error) can be misinterpreted if callers only check `error`.
- Non-Linux behavior may reduce feature parity if callers depend on concrete filesystem classification.

**Study notes**
- Contract intentionally distinguishes “unsupported platform” from “runtime failure on supported platform.”
- Callers should explicitly test for `FsMagicUnsupported` to avoid false assumptions.

