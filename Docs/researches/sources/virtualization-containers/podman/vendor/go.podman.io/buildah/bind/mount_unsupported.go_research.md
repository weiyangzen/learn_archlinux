# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/bind/mount_unsupported.go

Source group: `group-035560-7ae3bfa05449`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/bind/mount.go` (linux)

- **Purpose**: Builds an intermediate, private mount namespace and rewrites OCI spec mount sources to staged bind targets under `bundlePath/mnt`, so runtime helpers can access needed paths while constraining exposure to the container root mapping.
- **Important symbols/config**
- `SetupIntermediateMountNamespace(spec, bundlePath)`: main orchestration; unshares mount namespace, makes mounts private, creates guarded `mnt`, bind-mounts rootfs and eligible bind mounts, rewrites `spec.Root.Path` and `spec.Mounts[*].Source`, returns cleanup closure.
- `leaveBindMountAlone(mount)`: skips redirect when `nobuildahbind` is present or mount is not bind-like.
- `UnmountMountpoints(mountpoint, mountpointsToRemove)`: aggressively unmounts a subtree (leaf-first), optionally removes mountpoint paths.
- Mount flags used heavily: `MS_BIND|MS_REC|MS_PRIVATE`; cleanup uses `MNT_DETACH` fallback.
- **Dependencies**
- OCI runtime spec (`specs-go`) for root and mount mutation.
- Linux syscalls via `golang.org/x/sys/unix` and `syscall`.
- Buildah/storage helpers: `util.GetHostRootIDs`, `idtools.MkdirAndChown`, `mount.MakeRPrivate`, `mount.GetMounts`.
- Logging via `logrus`.
- **Integration role**
- Sits on container setup path before runtime invocation; rewrites spec in-place and provides caller-managed teardown via returned `unmountAll`.
- Cooperates with `util.go` cleanup behavior (`stripNoBindOption`) so internal option does not leak to runtime.
- **Risks / edge cases**
- Spec is mutated in place; callers must not assume original source paths remain.
- Best-effort cleanup logs and continues; residual mounts/files can remain on repeated failures.
- Missing host source mounts are warned and skipped, potentially changing container behavior silently.
- Device check in `UnmountMountpoints` compares `Major/Minor` directly to `st.Dev`; this looks suspicious and may incorrectly treat valid mounts as “not really mounted”.
- Requires Linux mount-namespace capability context; failures early in setup can leave partial state to cleanup.
- **Study notes**
- Read this with Linux mount propagation semantics in mind (`private` propagation is core to isolation).
- Trace lifecycle: `defer stripNoBindOption` -> namespace setup -> spec rewrite -> caller runs container -> caller invokes `unmountAll`.
- Because file is vendored, local fixes should be weighed against upstream patchability.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/bind/mount_unsupported.go` (`!linux`)

- **Purpose**: Non-Linux stub to keep API shape consistent without mount-namespace behavior.
- **Important symbols/config**
- `SetupIntermediateMountNamespace` strips `nobuildahbind` and returns no-op cleanup + nil error.
- **Dependencies**
- Only `specs-go` plus local `stripNoBindOption`.
- **Integration role**
- Allows cross-platform builds/tests to compile and run while avoiding Linux-only syscalls.
- Preserves option-sanitization behavior across platforms.
- **Risks / edge cases**
- No intermediate bind redirection on non-Linux; behavior differs from Linux runtime path.
- If callers rely on mount rewriting side effects, cross-platform parity is limited.
- **Study notes**
- Build-tag split (`linux` vs `!linux`) is the key architecture point; behavior divergence is intentional.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/bind/util.go`

- **Purpose**: Defines and strips Buildah-private mount option marker.
- **Important symbols/config**
- `NoBindOption = "nobuildahbind"`: opt-out marker for intermediate bind staging.
- `stripNoBindOption(spec)`: removes this option from every mount’s options list.
- **Dependencies**
- `slices.Contains` from stdlib and OCI `specs-go`.
- **Integration role**
- Called by both Linux and non-Linux setup paths, ensuring private control flag is not forwarded to OCI runtime.
- Enables `leaveBindMountAlone` policy in Linux path while keeping final spec runtime-clean.
- **Risks / edge cases**
- In-place mutation of `spec.Mounts[i].Options` may surprise callers sharing spec references.
- Option matching is exact string match; misspellings/case variants are ignored.
- **Study notes**
- This is small but policy-critical: it is the contract boundary between internal bind logic and external runtime spec validity.

