# Research: sources/virtualization-containers/containerd/internal/fsmount/fsmount_linux.go

Source group: `group-028488-796401f0aeb4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/internal/fsmount/fsmount_linux.go`

**Purpose**
- Implements Linux new mount API flow (`fsopen`/`fsconfig`/`fsmount`/`move_mount`) for containerd mounts.
- Provides an alternative to legacy `mount(2)` string-based options, specifically avoiding `PAGE_SIZE` option-string limits.

**Important symbols / configuration**
- `mountAttrFlags`: maps textual mount options (`ro`, `nosuid`, `nodev`, etc.) to `unix.MOUNT_ATTR_*` bits, with `clear` semantics for inverse options (`rw`, `suid`, `dev`, etc.).
- `Fsopen(fsName, flags)`: wrapper adding `FSOPEN_CLOEXEC`, returns `*os.File` for filesystem context fd.
- `fsmount(fsctx, flags, mountAttrs)`: wrapper adding `FSMOUNT_CLOEXEC`, returns mount fd as `*os.File`.
- `SupportsFsmount()`: capability probe; returns false only on `ENOSYS` from `Fsopen`.
- `Fsmount(m mount.Mount, target string)`: main mount routine:
  1. `fsopen` by FS type.
  2. Pre-apply `ro` flag if present (before setting source).
  3. Set `source`.
  4. Parse options into either mount attrs, `key=value` strings, or fsconfig flags.
  5. `FsconfigCreate`.
  6. `fsmount`.
  7. `MoveMount` into `target`.

**Dependencies**
- Stdlib: `fmt`, `os`, `slices`, `strings`.
- Syscalls: `golang.org/x/sys/unix`.
- containerd mount model: `github.com/containerd/containerd/v2/core/mount` (`mount.Mount`).

**Integration role**
- Internal Linux-specific mount path in containerd; likely selected when kernel supports new mount API.
- Bridges containerd’s generic mount spec (`Type`, `Source`, `Options`) into low-level per-option fsconfig calls and mount-attribute flags.

**Risks / edge cases**
- Option handling is order-sensitive for conflicting attr flags (`ro` then `rw`, etc.); last effective update in loop determines final bit state.
- `SupportsFsmount` treats errors other than `ENOSYS` as support; may over-report availability under permission/seccomp constraints.
- Unknown/unsupported fs options fail fast at `FsconfigSetFlag/SetString`.
- `source` is always set; filesystems not expecting `source` may error.
- Depends on kernel behavior for read-only loop handling; explicit early `ro` is a targeted workaround.

**Study notes**
- Good reference for fd-based mount lifecycle and close-on-exec hygiene (`*_CLOEXEC` + `defer Close`).
- Demonstrates practical split of options into:
  - mount attributes (VFS-level),
  - fsconfig string params (`key=value`),
  - fs-specific boolean flags.
- Useful place to compare against legacy mount implementation for compatibility differences and fallback logic.

