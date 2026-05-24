# Research: sources/virtualization-containers/buildah/bind/mount_unsupported.go

Source group: `group-027243-429a2f0f6d2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/bind/mount.go`
**Purpose**
- Linux-only implementation that rewrites OCI bind mounts through an intermediate private mount namespace/path so container runtime helpers can access sources safely across user-namespace mappings.
- Provides aggressive cleanup via returned `unmountAll` and helper `UnmountMountpoints`.

**Important symbols / configuration**
- `SetupIntermediateMountNamespace(spec, bundlePath)`:
  - Requires `spec.Root`.
  - `unshare(CLONE_NEWNS)` + `mount.MakeRPrivate("/")`.
  - Creates `bundlePath/mnt` owned by container root IDs from `util.GetHostRootIDs`.
  - Rebinds `spec.Root.Path` to `.../mnt/rootfs`.
  - Rewrites eligible `spec.Mounts[i].Source` to staged paths `buildah-bind-target-N`.
  - Defers `stripNoBindOption(spec)` so `nobuildahbind` is never exposed to runtime.
- `leaveBindMountAlone(mount)`:
  - Skips remap when `NoBindOption` is present.
  - Skips non-bind mounts (`Type != "bind"` and no `bind`/`rbind` option).
- `UnmountMountpoints(mountpoint, mountpointsToRemove)`:
  - Reads mount graph from `mount.GetMounts()`, walks child tree leaf-first, unmounts, optional removal.

**Dependencies**
- OCI spec model: `github.com/opencontainers/runtime-spec/specs-go`.
- Buildah/storage internals: `go.podman.io/buildah/util`, `go.podman.io/storage/pkg/idtools`, `.../mount`.
- Syscalls/mount primitives: `golang.org/x/sys/unix`, `syscall`, filesystem ops in `os`.

**Integration role**
- Core path for Linux container setup in Buildah bind handling.
- Mutates runtime spec in place before handoff to OCI runtime.
- Cleanup callback is expected to be invoked by caller lifecycle code.

**Risks / edge cases**
- In-place mutation of `spec.Root.Path` and `spec.Mounts` can surprise callers that reuse the original spec.
- Missing bind source (`os.ErrNotExist`) is only warned and skipped, which can silently alter container mount behavior.
- `UnmountMountpoints` mount verification compares `mount.Major`/`mount.Minor` directly to `st.Dev`; this check looks suspicious and may skip valid unmounts.
- Requires privilege/capabilities for namespace + mount operations; failures are likely in constrained environments.
- Cleanup is best-effort and logs warnings; partial leak of mounts/files is possible on hard failures.

**Study notes**
- Trace all callers of `SetupIntermediateMountNamespace` to confirm cleanup is always deferred/executed.
- Validate the `st.Dev` comparison intent against Linux device major/minor extraction logic.

---

### `sources/virtualization-containers/buildah/bind/mount_unsupported.go`
**Purpose**
- Non-Linux fallback for the same API surface.

**Important symbols / configuration**
- `SetupIntermediateMountNamespace(spec, bundlePath)`:
  - Calls `stripNoBindOption(spec)`.
  - Returns no-op cleanup closure and `nil` error.

**Dependencies**
- Only `specs-go` and local `stripNoBindOption`.

**Integration role**
- Keeps cross-platform builds compiling while disabling Linux mount-namespace behavior.

**Risks / edge cases**
- Semantic gap: non-Linux builds do not get isolation/remap behavior, only option scrubbing.
- Callers may assume equivalent security/visibility behavior across OSes when it is intentionally absent.

**Study notes**
- Check whether higher layers gate features or emit explicit warnings on non-Linux paths.

---

### `sources/virtualization-containers/buildah/bind/util.go`
**Purpose**
- Defines and strips Buildah-private mount option used to control intermediate bind behavior.

**Important symbols / configuration**
- `const NoBindOption = "nobuildahbind"`.
- `stripNoBindOption(spec)`:
  - Iterates `spec.Mounts`.
  - Removes `NoBindOption` from each mount’s `Options`.

**Dependencies**
- `slices.Contains` and OCI `specs.Spec`.

**Integration role**
- Shared utility used by both Linux and non-Linux setup paths to ensure runtime-facing options stay OCI-compatible.

**Risks / edge cases**
- Option matching is exact string match; variant casing/spelling will not be stripped.
- Function mutates spec in place.

**Study notes**
- Search for all producers/consumers of `nobuildahbind` to confirm consistent spelling and intended scope.

