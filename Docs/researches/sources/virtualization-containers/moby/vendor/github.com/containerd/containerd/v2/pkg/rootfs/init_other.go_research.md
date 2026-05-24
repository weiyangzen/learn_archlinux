# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/rootfs/init_other.go

Source group: `group-033195-2e11edb55a6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/rootfs/apply.go`

- **Purpose**
  - Applies OCI filesystem layers into containerd snapshots and returns/uses OCI chain IDs for dedup and lookup.
  - Supports full-chain apply and single-layer incremental apply.

- **Important symbols / configuration**
  - `type Layer { Diff, Blob ocispec.Descriptor }`: separates expected uncompressed diff ID (`Diff`) from transport blob (`Blob`).
  - `ApplyLayers`, `ApplyLayersWithOpts`: compute `identity.ChainID` from `layer.Diff.Digest`; skip work if top chain snapshot already exists.
  - `ApplyLayer`, `ApplyLayerWithOpts`: apply one new layer on existing digest chain, returning `applied bool`.
  - `applyLayers`: core prepare/apply/verify/commit loop with retry behavior.
  - `uniquePart()`: builds unpack key suffix using nanoseconds + random bytes.

- **Dependencies**
  - containerd interfaces: `snapshots.Snapshotter`, `diff.Applier`, `mount.Mount`.
  - error typing: `errdefs.IsNotFound`, `errdefs.IsAlreadyExists`.
  - OCI: `go-digest`, `image-spec/identity` chain ID logic, `ocispec.Descriptor`.
  - logging: `github.com/containerd/log`.

- **Integration role**
  - This is the rootfs unpack path that bridges content diffs (`diff.Applier`) and snapshot lifecycle (`Prepare`/`Commit`/`Remove`).
  - Enforces content integrity by validating returned `diff.Digest` matches declared layer `Diff.Digest`.

- **Risks / edge cases**
  - Recursive parent application (`NotFound` on `Prepare`) is subtle; correctness depends on chain/layer slice alignment.
  - Retry-on-`AlreadyExists` for unpack key may spin if key collisions are pathological (low probability).
  - `rand.Read` errors are ignored in `uniquePart` (intentional, but lowers uniqueness under entropy failures).
  - Cleanup is deferred and best-effort; failed `Remove` only logs warning.

- **Study notes**
  - Trace control flow for concurrent unpacks: `Stat` fast-path + `Prepare` collision handling + commit races.
  - Verify semantics of `applyOpts`/`snapshots.Opt` passthrough in callers that rely on labels or special unpack behavior.

---

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/rootfs/diff.go`

- **Purpose**
  - Creates a diff descriptor for a snapshot versus its parent using snapshot views/mounts and a `diff.Comparer`.

- **Important symbols / configuration**
  - `CreateDiff(...)`: fetches snapshot `info`, opens parent view (`lower`), selects `upper` mount source:
    - active snapshot: `sn.Mounts(snapshotID)`
    - committed snapshot: temporary `sn.View` of snapshot itself
  - Uses temporary view keys with `uniquePart()` to reduce collisions.
  - Cleanup of temp views via `cleanup.Do(... sn.Remove(key))`.

- **Dependencies**
  - `snapshots.Snapshotter` for `Stat/View/Mounts/Remove`.
  - `diff.Comparer` for `Compare(ctx, lower, upper, opts...)`.
  - `mount.Mount`, OCI descriptor type.

- **Integration role**
  - Reverse direction of `apply.go`: turns snapshot filesystem state into content-layer diff metadata.
  - Used where export/commit logic needs an OCI-compatible layer descriptor.

- **Risks / edge cases**
  - Assumes parent exists and can be viewed; parent lookup failure aborts.
  - Cleanup errors are not surfaced directly (cleanup helper behavior); potential silent temp view residue depending on helper semantics.
  - Active vs committed snapshot path differences can affect consistency timing.

- **Study notes**
  - Check caller expectations for `diff.Opt` (media type/compression behavior is comparer-dependent, not in this file).
  - Review how `cleanup.Do` reports failures in this codebase.

---

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/rootfs/init.go`

- **Purpose**
  - Initializes a new rootfs snapshot from a parent digest, optionally read-only, with optional platform-specific “init layer” mutation.

- **Important symbols / configuration**
  - `initializers map[string]initializerFunc`: registry populated by platform files.
  - `Mounter` interface: abstract mount/unmount used during init layer construction.
  - `InitRootFS(...)`:
    - rejects existing `name` (`snapshotter.Stat`)
    - chooses `defaultInitializer`, optionally calls `createInitLayer`
    - returns `snapshotter.View` (readonly) or `snapshotter.Prepare`.
  - `createInitLayer(...)`:
    - names initialized parent as `"<parent> <initName>"`
    - prepares temp snapshot on `parent`, mounts it, runs init function, unmounts, commits.

- **Dependencies**
  - containerd `snapshots`, `mount`; OCI `digest`.
  - OS filesystem tempdir APIs and containerd logger.

- **Integration role**
  - Produces runtime-ready base rootfs (device dirs/files, `/etc` stubs, etc. on Linux via init function).
  - Acts between image parent chain and container runtime rootfs mount preparation.

- **Risks / edge cases**
  - Uses `Stat` existence checks with TODO comments; behavior depends on precise snapshotter error semantics.
  - Temp snapshot key is filesystem tempdir path (`td`) passed to `Prepare`; unusual but intentional here.
  - On init function failure, unmount failure is logged and original error returned; partial state cleanup is best-effort.

- **Study notes**
  - Inspect snapshotter implementations to confirm assumptions around key naming and `Commit` source key usage.
  - Evaluate how initializer naming (`"<parent> <initName>"`) interacts with snapshot key constraints/backends.

---

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/rootfs/init_linux.go`

- **Purpose**
  - Linux-specific initializer registration and rootfs bootstrap mutations (essential directories/files/symlink).

- **Important symbols / configuration**
  - `const defaultInitializer = "linux-init"` and `init()` registration into `initializers`.
  - Helper factories returning `initializerFunc`:
    - `createDirectory(name, uid, gid)`
    - `touchFile(name, uid, gid)`
    - `symlink(oldname, newname)`
  - `initFS(root)`:
    - derives `uid/gid` from root stat
    - applies ordered init functions for `/dev`, `/proc`, `/sys`, `/etc`, and `/etc/mtab -> /proc/mounts`.

- **Dependencies**
  - `os`, `filepath`, `syscall.Stat_t`.
  - Tied to Linux ownership/chown behavior.

- **Integration role**
  - Supplies `init.go` with concrete Linux rootfs normalization logic so new rootfs snapshots have expected baseline paths.

- **Risks / edge cases**
  - Uses `os.Stat` for symlink existence check, which follows links; behavior may differ from `Lstat` expectations.
  - Type assertions `st.Sys().(*syscall.Stat_t)` assume syscall stat backing.
  - Existing non-directory paths for directory targets are removed/recreated; potentially destructive within init snapshot (by design).

- **Study notes**
  - Compare this bootstrap set with runtime expectations (runc/containerd) for minimal rootfs.
  - Confirm whether ownership inheritance from root is always desired under user namespaces.

---

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/rootfs/init_other.go`

- **Purpose**
  - Non-Linux build variant disables rootfs initializer.

- **Important symbols / configuration**
  - Build tag: `//go:build !linux`.
  - `const defaultInitializer = ""` so `InitRootFS` finds no initializer function and skips init layer creation.

- **Dependencies**
  - None beyond package-level constant wiring.

- **Integration role**
  - Keeps cross-platform build compiling while making initialization behavior Linux-only.

- **Risks / edge cases**
  - Non-Linux rootfs setup gets no automatic directory/file bootstrap; callers must not assume Linux-style init artifacts.

- **Study notes**
  - If portability requirements expand, this file is the extension point for other OS-specific initializers.

