# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/mount/mounter_unsupported.go

Source group: `group-035773-97869bdc46a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/mount/flags.go`
- **Purpose**: Central parsing/normalization for mount option strings (`fstab`-style), including tmpfs option validation and de-duplication.
- **Important symbols/config**:
  - `flags`: string option -> `{clear, flag}` behavior (set vs clear bit).
  - `validFlags`: allowlist for tmpfs key/value options.
  - `propagationFlags`: subset that must be mutually exclusive.
  - `MergeTmpfsOptions([]string)`: reverse-walk dedupe; last occurrence wins.
  - `ParseOptions(string)`: split into bit flags + residual data options.
  - `ParseTmpfsOptions(string)`: `ParseOptions` + tmpfs data allowlist enforcement.
- **Dependencies**: `fmt`, `strings`; platform constants from `flags_*`.
- **Integration role**: Called by `Mount`/`ForceMount` and tmpfs callers to produce syscall-ready flags/data.
- **Risks**:
  - Unknown non-tmpfs options are passed through as data in `ParseOptions`; only tmpfs path is strict.
  - `SplitSeq`/iteration behavior depends on Go version support.
  - Prepending via `append([]string{...}, newOptions...)` is O(n²) for long option lists.
- **Study notes**: Conflict handling semantics are “rightmost option wins,” except propagation options collapse to one bucket.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/mount/flags_freebsd.go`
- **Purpose**: FreeBSD mapping of generic mount constants to `unix.MNT_*`.
- **Important symbols/config**:
  - Supported: `RDONLY`, `NOSUID`, `NOEXEC`, `SYNCHRONOUS`, `REMOUNT`, `NOATIME`, `mntDetach`.
  - Unsupported set to `0` (Linux-style propagation/bind/etc.).
- **Dependencies**: `golang.org/x/sys/unix`.
- **Integration role**: Lets shared parsing code compile cross-platform while signaling unsupported bits as zero.
- **Risks**: Zero-valued unsupported flags can silently no-op if users expect Linux semantics.
- **Study notes**: FreeBSD propagation behavior is implemented differently (or unavailable) versus Linux.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/mount/flags_linux.go`
- **Purpose**: Linux mapping of generic constants to `unix.MS_*` flags.
- **Important symbols/config**: Full set for read-only, execution/device/suid controls, bind/recursive bind, propagation modes, atime variants, remount, lazy detach.
- **Dependencies**: `golang.org/x/sys/unix`.
- **Integration role**: Provides complete feature surface consumed by parser and Linux mounter.
- **Risks**: Bitwise combinations (e.g., `RBIND`, `RSHARED`) rely on kernel support and privilege context.
- **Study notes**: This is the canonical platform where propagation helpers (`MakeShared` etc.) are meaningful.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/mount/flags_unsupported.go`
- **Purpose**: Fallback constants for non-Linux/non-FreeBSD builds.
- **Important symbols/config**: All constants zero; includes `RELATIVE` (not used elsewhere here).
- **Dependencies**: none.
- **Integration role**: Compile-time compatibility for unsupported platforms.
- **Risks**: Semantic loss is total; callers may parse successfully but runtime mount paths may panic elsewhere.
- **Study notes**: Build tags are the key guardrail (`!linux && !freebsd`).

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/mount/mount.go`
- **Purpose**: Public mount/unmount orchestration and shared error type.
- **Important symbols/config**:
  - `mountError` with `Error`, `Cause`, `Unwrap`.
  - `Mount`: skips mount if already mounted unless remount.
  - `ForceMount`: always attempts mount.
  - `Unmount`/`ForceUnmount`: lazy unmount via `mntDetach`.
  - `RecursiveUnmount`: depth-first by mountpoint length; logs sub-unmount failures.
- **Dependencies**: `cmp`, `slices`, `strconv`, `strings`, `logrus`, local `Mounted/GetMounts`.
- **Integration role**: Main API surface consumed by higher-level storage/runtime code.
- **Risks**:
  - `Mount` returns `err` directly when target is already mounted only if `err != nil`; “already mounted” path returns `nil` (intentional but easy to misread).
  - Prefix matching in recursive unmount can catch unintended similarly-prefixed paths.
- **Study notes**: Error wrapping is clean for callers using `errors.Is/As`.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/mount/mounter_freebsd.go`
- **Purpose**: FreeBSD `mount()` implementation via `nmount(2)` and iovec options.
- **Important symbols/config**:
  - `allocateIOVecs`: converts option strings to C iovecs.
  - `mount(...)`: builds `nmount` option vector; special-cases `"bind"` as `nullfs`.
- **Dependencies**: cgo (`sys/mount.h`, `sys/_iovec.h`, `C.nmount`), `strings`, `unsafe`.
- **Integration role**: Platform-specific backend invoked by public `Mount`/`ForceMount`.
- **Risks**:
  - cgo-only (`freebsd && cgo`); unavailable otherwise.
  - Data parsing assumes `name=value` formatting for non-`bind` options.
- **Study notes**: Uses deferred `C.free` per option, so temporary C allocations are released.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/mount/mounter_linux.go`
- **Purpose**: Linux syscall mount backend handling initial mount, propagation remount, and bind-readonly remount.
- **Important symbols/config**:
  - `ptypes`, `pflags`: propagation flag masks.
  - `broflags`: bind + readonly combination detection.
  - `isremount`: treats `MS_REMOUNT` or empty/`"none"` device as remount-like.
  - `mount(...)`: up to 3 phases (`unix.Mount` calls).
- **Dependencies**: `golang.org/x/sys/unix`.
- **Integration role**: Core Linux behavior behind public API and shared-subtree helpers.
- **Risks**:
  - Multi-step mount sequence can partially apply state if later phase fails.
  - Remount inference from empty device may hide caller mistakes.
- **Study notes**: Propagation changes are separated from normal mount flags intentionally.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/mount/mounter_unsupported.go`
- **Purpose**: Stub backend where mount is unsupported.
- **Important symbols/config**: `mount(...)` panics `"Not implemented"`.
- **Dependencies**: none.
- **Integration role**: Forces fail-fast runtime behavior on unsupported OS/build combos.
- **Risks**: Panic path (not error return) is harsh if accidentally linked into executable path.
- **Study notes**: Guarded by `!linux && !(freebsd && cgo)`.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/mount/mountinfo.go`
- **Purpose**: Thin adapter exposing mount inspection utilities.
- **Important symbols/config**:
  - `type Info = mountinfo.Info`
  - `var Mounted = mountinfo.Mounted`
  - `GetMounts()` -> `mountinfo.GetMounts(nil)`
- **Dependencies**: `github.com/moby/sys/mountinfo`.
- **Integration role**: Used by `Mount` pre-check and `RecursiveUnmount`.
- **Risks**: Behavior/error model delegated entirely to upstream `mountinfo`.
- **Study notes**: Alias/export pattern keeps local API stable while reusing upstream structs.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/mount/sharedsubtree_linux.go`
- **Purpose**: Convenience helpers to set Linux shared-subtree propagation modes.
- **Important symbols/config**:
  - Public helpers: `MakeShared`, `MakeRShared`, `MakePrivate`, `MakeRPrivate`, `MakeSlave`, `MakeRSlave`, `MakeUnbindable`, `MakeRUnbindable`.
  - `ensureMountedAs`: bind-mounts path to itself if not mounted, then applies propagation remount.
- **Dependencies**: local `Mounted`, `mount`, propagation constants.
- **Integration role**: Encapsulates common propagation setup used by container/storage workflows.
- **Risks**:
  - Self-bind step changes mount topology; failures mid-flow can leave partial state.
  - Linux-only assumptions.
- **Study notes**: Uses `"none"` fs type/device conventions consistent with Linux remount logic.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/mount/unmount_unix.go`
- **Purpose**: Unix unmount with retry/backoff and normalized error wrapping.
- **Important symbols/config**:
  - Retries up to 50 times on `EBUSY` with `50ms` sleep.
  - Treats `EINVAL` as success (“not mounted” assumption).
  - Returns `mountError` on terminal failure.
- **Dependencies**: `time`, `golang.org/x/sys/unix`.
- **Integration role**: Backend for `Unmount`/`ForceUnmount` and recursive unmount operations.
- **Risks**:
  - `EINVAL` could also mean invalid flags, but code assumes flags are always valid.
  - Retry window is fixed (~2.5s) and may be insufficient under heavy contention.
- **Study notes**: Error policy is intentionally idempotent-friendly for repeated cleanup paths.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/mount/unmount_unsupported.go`
- **Purpose**: Windows stub for unmount backend.
- **Important symbols/config**: `unmount(...)` panics `"Not implemented"`.
- **Dependencies**: none.
- **Integration role**: Explicit unsupported-path behavior under `windows` build tag.
- **Risks**: Runtime panic if invoked; no graceful error return.
- **Study notes**: Mirrors unsupported strategy used by `mounter_unsupported.go`.

