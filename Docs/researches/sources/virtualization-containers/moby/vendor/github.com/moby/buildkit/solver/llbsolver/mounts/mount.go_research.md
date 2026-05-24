# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/mounts/mount.go

Source group: `group-033621-28f30bb7ce8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/mounts/mount.go`

**Purpose**
- Implements BuildKit mount orchestration for solver execution: cache mounts, secret mounts, SSH mounts, and tmpfs mounts.
- Handles lifecycle, sharing semantics, locking, identity mapping, and metadata indexing for reusable cache directories.

**Important symbols and configuration**
- `MountManager`: entry point; holds `cache.Manager`, `session.Manager`, local cache-share map, and manager name.
- `MountableCache`, `MountableSecret`, `MountableSSH`, `MountableTmpFS`: public mountable constructors used by solver flow.
- `cacheRefGetter.getRefCacheDir(...)`: core cache-mount resolver with sharing modes:
- `pb.CacheSharingOpt_SHARED`: uses global `sharedCacheRefs`.
- `pb.CacheSharingOpt_PRIVATE`: creates/reuses without global sharing.
- `pb.CacheSharingOpt_LOCKED`: waits while existing candidate refs are locked, polling every 100ms.
- `SearchCacheDir(...)` + `CacheRefMetadata.setCacheDirIndex(...)`: metadata index scheme (`cache-dir:` prefix) for lookup/reuse.
- `cacheRefShare` / `cacheRef`: ref-counted shared mutable ref wrapper; actual release happens when last clone releases.
- `getSecretMountable` + `secretMountInstance.Mount()`: fetches secret from session, writes secret into tmpfs-backed temp dir, bind-mounts read-only.
- `getSSHMountable` + `sshMountInstance.Mount()`: validates forwarded SSH ID, mounts session-backed SSH socket bind.
- `tmpfsMount.Mount()`: simple tmpfs mount with `nosuid`, optional `ro`, optional `size=`.

**Dependencies**
- BuildKit internals: `cache`, `snapshot`, `session`, `secrets`, `sshforward`, `pb`, `identity`, logging and grpc error helpers.
- Runtime/system: `containerd/mount`, `moby/locker`, `moby/sys/user` and `userns`, `os`, `filepath`, `sync`, `time`.
- Error handling: `pkg/errors`, gRPC status codes.

**Integration role**
- Sits in LLB solver mount pipeline; turns protobuf mount options into concrete `snapshot.Mountable` instances.
- Bridges session-scoped resources (secrets/SSH agent forwarding) with execution-time mount setup.
- Provides cache-dir reuse contract across operations via metadata indexing and global/local share registries.

**Risks and behavior notes**
- Lock/wait loop for `LOCKED` sharing uses polling; under heavy contention this can add latency.
- Global mutable state (`sharedCacheRefs`, `cacheRefsLocker`) requires disciplined locking; `ClearActiveCacheMounts` must be called under `CacheMountsLocker`.
- Secret handling is careful (tmpfs + `0600` + explicit ownership/mode), but failures mid-sequence rely on cleanup paths; correctness depends on cleanup always running.
- User namespace handling alters tmpfs options (`tmpMount.Options=nil`), which changes mount behavior between environments.
- SSH mount depends on active session/caller; code comments note exec restart may be needed after session disconnect.

**Study notes**
- Track key lifecycles: `clone()` increments live refs, `Release()` decrements and tears down only at zero.
- Understand two-level sharing:
- Per-`MountManager` map (`cacheMounts`) for local reuse.
- Process-wide map (`sharedCacheRefs`) for `SHARED` mode.
- Metadata index format is central to cache-dir discovery: value key `cache-dir`, index prefix `cache-dir:`.
- Optional semantics differ:
- SSH optional: missing key may return `nil` mountable.
- Secret optional: missing secret returns `nil` mountable only when `Optional=true`.

