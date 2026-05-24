# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/overlay/overlay_unsupported.go

Source group: `group-035587-ef2b146e8c7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/overlay/overlay.go`
- Purpose: Core cross-platform overlay helpers for directory layout, option parsing, mount/unmount cleanup, and mount backend selection support used by platform-specific `MountWithOptions`.
- Important symbols/configuration:
  - `Options`: caller-controlled overlay behavior (`ReadOnly`, `GraphOpts`, `ForceMount`, `MountLabel`, optional `UpperDirOptionFragment`/`WorkDirOptionFragment`).
  - `TempDir`, `GenerateStructure`, `generateOverlayStructure`: create `upper/`, `work/`, `merge/` trees with ownership.
  - `findMountProgram`: parses graph opts for `.mount_program`, `overlay.mount_program`, `overlay2.mount_program`.
  - `Unmount`: rootless path prefers `fusermount3`/`fusermount`; otherwise `system.Unmount`.
  - `CleanupMount`/`CleanupContent`: resets/removes temporary overlay content.
- Dependencies:
  - `idtools` for mkdir/chown, `mount` for native overlay mount syscall wrapper, `system` for stat/unmount, `unshare` for rootless checks, `logrus` for debug logs, runtime-spec `specs.Mount`.
- Integration role:
  - Shared utility layer for Linux/FreeBSD/unsupported implementations; normalizes temp structure lifecycle and teardown semantics for callers (comment notes Podman usage).
- Risks:
  - `UpperDirOptionFragment`/`WorkDirOptionFragment` explicitly do not validate/escape metacharacters.
  - `escapeColon` handles only `:`, not other overlay option-sensitive characters.
  - Cleanup flows may fail hard on first unmount error, potentially leaving partial state.
- Study notes:
  - `Options.RootUID/RootGID` are deprecated and unused for mount decisioning.
  - `recreate` preserves mode/UID/GID after delete, useful for repeated mounts without recreating top-level container dirs.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/overlay/overlay_freebsd.go`
- Purpose: FreeBSD-specific `MountWithOptions` shim.
- Important symbols/configuration:
  - Read-only mode returns `specs.Mount{Type: "nullfs", Options: ["ro"]}` mapping `source -> dest`.
  - Read-write mode returns explicit unsupported error.
- Dependencies:
  - `specs-go` for mount object; minimal stdlib `errors`.
- Integration role:
  - Keeps API parity while constraining behavior to what FreeBSD path supports here.
- Risks:
  - Functional gap: no writable overlay path.
  - No use of `contentDir`/custom overlay fragments on this OS path.
- Study notes:
  - File contains commented imports, indicating trimmed implementation rather than full overlay emulation.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/overlay/overlay_linux.go`
- Purpose: Linux implementation of `MountWithOptions`, including native overlay mounts and optional mount-helper (`fuse-overlayfs`) path.
- Important symbols/configuration:
  - Read-only overlay: creates extra `lower` dir and uses two-layer `lowerdir=source:lower`.
  - Read-write overlay: uses `upper/work`; supports caller-provided `WorkDirOptionFragment` and `UpperDirOptionFragment` (relative paths resolved under `contentDir`).
  - Metadata propagation: copies mode/uid/gid/timestamps from `source` to `upper`; includes overflow UID/GID handling via `/proc/sys/kernel/overflowuid` and `overflowgid`.
  - `MountLabel`: appended through SELinux `label.FormatMountLabel`.
  - Rootless without mount helper appends `userxattr`.
  - `ForceMount`: performs mount immediately and returns bind mount spec to `dest`.
- Dependencies:
  - SELinux mount labeling package, `unshare` rootless detection, stdlib syscall/path utilities, shared helpers in `overlay.go`.
- Integration role:
  - Main production path on Linux; decides whether runtime mounts overlay directly (`Type: "overlay"`) or caller pre-mounts and bind-mounts merged dir.
- Risks:
  - Custom dir option fragments are not escaped/validated upstream.
  - `os.Mkdir(lowerTwo, 0o755)` in RO path can fail if preexisting.
  - Behavior differs significantly by rootless/helper/`ForceMount`, increasing test matrix.
- Study notes:
  - Return shape is intentional: sometimes a declarative overlay mount spec, sometimes bind spec after side-effect mount.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/overlay/overlay_unsupported.go`
- Purpose: Fallback implementation for non-Linux and non-FreeBSD builds.
- Important symbols/configuration:
  - Build tag: `!freebsd && !linux`.
  - `MountWithOptions` always returns unsupported error including `runtime.GOOS`.
- Dependencies:
  - `runtime` and runtime-spec `specs-go`.
- Integration role:
  - Preserves compile-time API availability while making unsupported platform behavior explicit at runtime.
- Risks:
  - No degraded/readonly fallback; callers must handle error paths cleanly.
- Study notes:
  - Useful sentinel for portability boundaries in higher-level container mount logic.

