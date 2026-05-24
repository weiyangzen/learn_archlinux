# Research: sources/virtualization-containers/containerd/internal/fsverity/fsverity_other.go

Source group: `group-028489-12905f0ebe24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/internal/fsverity/fsverity_linux.go`

- **Purpose**
  - Linux implementation of `fsverity` helpers: capability check (`IsSupported`), inode flag check (`IsEnabled`), and enable operation (`Enable`).

- **Important symbols / configuration**
  - `fsverityEnableArg`: ioctl payload for `FS_IOC_ENABLE_VERITY`.
  - `defaultBlockSize = 4096`: fallback when page/fs block size detection fails.
  - `maxDigestSize = 64`: defined but unused in this file.
  - `IsSupported` gates on kernel `>= 5.4` via `kernelversion.GreaterEqualThan`.
  - `Enable` sets `version=1`, `hashAlgorithm=1` (kernel-defined algorithm ID), computes block size as `min(page size, fs block size)`.

- **Dependencies**
  - `github.com/containerd/containerd/v2/pkg/kernelversion`
  - `golang.org/x/sys/unix`
  - Linux syscalls/ioctls (`SYS_IOCTL`, `FS_IOC_GETFLAGS`, `FS_IOC_ENABLE_VERITY`, `FS_VERITY_FL`).

- **Integration role**
  - Internal abstraction used by containerd to toggle/query file-level verity on Linux; likely consumed by higher-level content integrity workflows.

- **Risks / edge cases**
  - `Enable` opens file but does not `Close()` it: potential fd leak.
  - `IsSupported` may return false due to permission/filesystem constraints, not only kernel capability.
  - Hardcoded algorithm ID assumes kernel ABI mapping remains compatible.
  - Uses raw `unsafe.Pointer` + ioctl structs; ABI/layout mismatch would be high impact.

- **Study notes**
  - Compare `fsverityEnableArg` against kernel `struct fsverity_enable_arg` for padding/layout stability.
  - Trace callers to see whether `IsSupported` result is cached or repeatedly probed.

---

## FILE: `sources/virtualization-containers/containerd/internal/fsverity/fsverity_other.go`

- **Purpose**
  - Non-Linux build stub (`//go:build !linux`) that returns explicit unsupported errors for all exported functions.

- **Important symbols / configuration**
  - `IsSupported`, `IsEnabled`, `Enable` all return `fmt.Errorf("fsverity is only supported on Linux systems")`.

- **Dependencies**
  - Standard library `fmt` only.

- **Integration role**
  - Keeps cross-platform builds compiling while making runtime behavior explicit on unsupported OSes.

- **Risks / edge cases**
  - Uniform error text is simple but not machine-typed (no sentinel error), so callers must string-match or treat generically.

- **Study notes**
  - Check whether higher layers branch on `runtime.GOOS` or just propagate this error.

---

## FILE: `sources/virtualization-containers/containerd/internal/fsverity/fsverity_test.go`

- **Purpose**
  - Linux-only tests validating enable flow and filesystem prerequisites, with ext4-specific probing helpers.

- **Important symbols / configuration**
  - `TestEnable`: requires root; resolves backing device; checks ext4 superblock feature bit before asserting expected behavior of `Enable`.
  - `TestIsEnabled`: checks support, enables verity on a temp file, then checks `IsEnabled`.
  - `resolveDevicePath`: parses `/proc/self/mountinfo`, filters by major:minor, requires fs type `ext4`.
  - `ext4IsVerity`: reads ext4 superblock read-only feature flags at offset `1024`; tests mask `0x8000`.

- **Dependencies**
  - `github.com/containerd/containerd/v2/pkg/testutil` (`RequiresRoot`)
  - `golang.org/x/sys/unix`
  - Linux procfs and ext4 on-disk format assumptions.

- **Integration role**
  - Verifies low-level Linux behavior and environmental gating for the package.

- **Risks / edge cases**
  - `TestIsEnabled` assertion likely incorrect:
    - `if enabled, err := IsEnabled(...); !enabled && err != nil { ... }`
    - This passes when `enabled=false` and `err=nil`; expected check is likely `(!enabled || err != nil)`.
  - `resolveDevicePath` uses `strings.Contains` for `major:minor`, which can false-match substrings.
  - Tests are environment-sensitive (root, ext4, kernel/fs support) and may be flaky/skipped in CI.
  - Helper prints directly with `fmt.Printf` in deferred close path, bypassing test logger.

- **Study notes**
  - Tighten mountinfo parsing (field-based matching) and fix `TestIsEnabled` condition to reduce false positives.
  - Consider separating pure unit tests from privileged/integration tests via build tags or test naming conventions.

