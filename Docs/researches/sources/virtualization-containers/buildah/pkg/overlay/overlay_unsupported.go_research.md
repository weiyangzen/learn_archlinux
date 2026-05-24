# Research: sources/virtualization-containers/buildah/pkg/overlay/overlay_unsupported.go

Source group: `group-027296-e3b2ad11fdb2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/pkg/overlay/overlay.go`

- **Purpose**: Shared overlay utility layer for directory lifecycle, mount helper selection, cleanup/unmount flows, and cross-platform helpers used by OS-specific `MountWithOptions` implementations.
- **Important symbols/config**:
  - `Options`: central config for overlay behavior (`ReadOnly`, `GraphOpts`, `ForceMount`, `MountLabel`) plus raw option fragments (`UpperDirOptionFragment`, `WorkDirOptionFragment`) with explicit warning that escaping/validation is caller responsibility.
  - `TempDir`, `GenerateStructure`, `generateOverlayStructure`: create `upper/work/merge` trees with ownership via `idtools`.
  - `Mount`, `MountReadOnly`: thin wrappers that build `Options` and delegate to `MountWithOptions`.
  - `findMountProgram`: scans graph options keys (`.mount_program`, `overlay.mount_program`, `overlay2.mount_program`).
  - `Unmount`, `RemoveTemp`, `CleanupMount`, `CleanupContent`: unmount and cleanup routines; rootless path prefers `fusermount3`/`fusermount`.
  - `escapeColon`: escapes `:` for overlay path fields.
- **Dependencies**:
  - Runtime spec mount type: `github.com/opencontainers/runtime-spec/specs-go`.
  - Storage/tooling: `idtools`, `mount`, `system`, `unshare` from `go.podman.io/storage`.
  - Logging: `logrus`.
  - External binaries: mount helper program(s), `fusermount3`/`fusermount`.
- **Integration role**: Acts as the common substrate for Podman/Buildah overlay mount orchestration; Linux/FreeBSD files plug in OS-specific mount semantics while reusing structure and cleanup helpers here.
- **Risks**:
  - Raw `UpperDirOptionFragment`/`WorkDirOptionFragment` are not escaped or validated, enabling malformed options or injection-like mount failures if caller input is unsafe.
  - Cleanup loops fail fast on first unmount error, potentially leaving partial state.
  - Unmount behavior depends on host tools in rootless mode.
- **Study notes**:
  - Distinguish “spec-only mount return” vs “actual mount execution”; this file supports both patterns.
  - `ForceMount`/mount-helper logic is implemented in Linux file, but relies on utilities here.
  - Deprecated `RootUID`/`RootGID` remain in `Options` for compatibility but are unused by `MountWithOptions`.

## FILE: `sources/virtualization-containers/buildah/pkg/overlay/overlay_freebsd.go`

- **Purpose**: FreeBSD-specific `MountWithOptions` implementation with minimal capability.
- **Important symbols/config**:
  - `MountWithOptions`: if `ReadOnly`, returns a `nullfs` mount spec with `ro`; otherwise returns error (`read/write overlay mounts not supported on freebsd`).
- **Dependencies**:
  - Runtime spec mount type only (`specs-go`), plus `errors`.
- **Integration role**: Provides build-target-compatible behavior for Podman/Buildah on FreeBSD without Linux overlayfs semantics; read-only path is simulated.
- **Risks**:
  - No read-write overlay support; callers must handle explicit failure.
  - Behavior diverges materially from Linux (spec type/options and capabilities).
- **Study notes**:
  - This is intentionally constrained; many imported candidates are commented out, indicating kept-simple platform fallback.

## FILE: `sources/virtualization-containers/buildah/pkg/overlay/overlay_linux.go`

- **Purpose**: Linux-specific overlay mount assembly, including read-only/read-write option construction, label handling, rootless adjustments, and mount-program/native execution paths.
- **Important symbols/config**:
  - `MountWithOptions`:
    - Read-only mode: creates second lower layer dir (`lower`) and sets `lowerdir=<source>:<lower>,private`.
    - Read-write mode: uses `upper/work` dirs; optionally overrides via `WorkDirOptionFragment` + `UpperDirOptionFragment`.
    - Default RW setup mirrors source metadata onto `upper` (`chmod/chown/utimes`), with overflow UID/GID handling via `/proc/sys/kernel/overflowuid|overflowgid`.
    - SELinux: appends `label.FormatMountLabel` when `MountLabel` is set.
    - Mount helper path: if graph opts specify program, executes helper and returns bind mount spec from `merge`.
    - Rootless/native path: appends `userxattr` when no mount program.
    - `ForceMount`: performs native mount immediately and returns bind mount spec; otherwise returns overlay mount spec for runtime to mount.
- **Dependencies**:
  - SELinux label formatter (`github.com/opencontainers/selinux/go-selinux/label`).
  - Rootless detection (`go.podman.io/storage/pkg/unshare`).
  - Linux syscalls/procfs assumptions (`syscall`, `/proc/sys/kernel/*`).
- **Integration role**: Core production implementation for Linux container workflows; determines whether mounting happens now (helper/native force) or is deferred to runtime through OCI mount spec.
- **Risks**:
  - Custom option fragments bypass safe escaping/validation path.
  - Linux/procfs-specific overflow handling can still fail on unusual environments.
  - If helper exists but fails, operation hard-fails before fallback.
  - `userxattr` rootless fallback assumes kernel/filesystem support.
- **Study notes**:
  - Critical decision points: `ReadOnly`, mount-helper presence, `unshare.IsRootless()`, `ForceMount`.
  - Returned `specs.Mount` can represent different strategies (`overlay` mount-at-destination vs bind from pre-mounted `merge`).

## FILE: `sources/virtualization-containers/buildah/pkg/overlay/overlay_unsupported.go`

- **Purpose**: Fallback build for non-Linux/non-FreeBSD targets.
- **Important symbols/config**:
  - Build tag: `//go:build !freebsd && !linux`.
  - `MountWithOptions`: always returns unsupported-OS error with `runtime.GOOS`.
- **Dependencies**:
  - `runtime` for OS name, `specs-go` for API signature compatibility.
- **Integration role**: Maintains a consistent package API across platforms while making unsupported status explicit at runtime.
- **Risks**:
  - Any caller expecting overlay functionality on other OSes will fail deterministically.
- **Study notes**:
  - Ensures compile-time coverage for all GOOS values without conditional call-site logic.

