# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/internal/fsverity/fsverity_linux.go

Source group: `group-033171-96bce8054d0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/internal/fsverity/fsverity_linux.go`

### Purpose
Linux-specific implementation of `fs-verity` capability checks and enablement for a file. It provides three entry points: support detection, per-file status check, and activation via ioctl.

### Important symbols / configuration
- `type fsverityEnableArg`: Go struct mirroring kernel ioctl argument layout for `FS_IOC_ENABLE_VERITY`.
- `const defaultBlockSize = 4096`: fallback block size when page/fs block-size discovery fails.
- `const maxDigestSize = 64`: defined but unused in this file (likely shared semantic limit for digests elsewhere).
- `IsSupported(rootPath string) (bool, error)`:
  - Requires kernel `>= 5.4` via `kernelversion.GreaterEqualThan`.
  - Creates a temp file under `rootPath`, then calls `Enable` as an operational probe.
- `IsEnabled(path string) (bool, error)`:
  - Uses `FS_IOC_GETFLAGS`; checks `FS_VERITY_FL` inode flag.
- `Enable(path string) error`:
  - Opens file, sets `version=1`, `hashAlgorithm=1` in enable args.
  - Chooses block size as min(page size, filesystem block size), with fallback.

### Dependencies
- Standard libs: `os`, `filepath`, `syscall`, `unsafe`, `fmt`.
- External:
  - `golang.org/x/sys/unix` for ioctl constants/syscalls/stat/page size.
  - `github.com/containerd/containerd/v2/pkg/kernelversion` for kernel gating.

### Integration role
Internal helper used by containerd codepaths that need integrity verification primitives. This file provides the real Linux backend behind package-level API names shared cross-platform.

### Risks / edge cases
- `Enable` opens file but does not `Close()` it; potential fd leak if called repeatedly.
- `IsSupported` treats any `Enable` error as “unsupported”; may conflate unsupported kernel/fs with permission/mount-policy issues.
- Ioctl usage depends on exact struct ABI/layout; kernel/userspace mismatch risk if fields diverge.
- `hashAlgorithm=1` is hardcoded (kernel-defined meaning), reducing configurability.

### Study notes
- Verify Linux fs-verity ioctl constants and algorithm IDs in kernel headers.
- Check call sites to see whether fd leak is mitigated indirectly or should be fixed here.
- Confirm which filesystems/containerd storage backends are expected to support fs-verity in practice.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/internal/fsverity/fsverity_other.go`

### Purpose
Non-Linux stub implementation guarded by `//go:build !linux`; preserves API shape while explicitly reporting unsupported platform.

### Important symbols / configuration
- Build tag: `!linux`.
- `IsSupported`, `IsEnabled`, `Enable`: all return errors with identical message: fsverity supported only on Linux.

### Dependencies
- Only `fmt` (for error formatting).

### Integration role
Ensures cross-platform compilation for the internal `fsverity` package and gives deterministic runtime behavior on unsupported OSes.

### Risks / edge cases
- No functional risk; behavior is explicit fail-fast.
- Callers must handle these errors and avoid assuming nil/no-op semantics on non-Linux.

### Study notes
- Confirm callers branch on OS/support checks before relying on fs-verity workflows.
- This pattern indicates package API stability across platforms via stubs rather than build-time feature removal.

