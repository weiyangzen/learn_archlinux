# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/ops/user_windows.go

Source group: `group-033622-a32d623c6c43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `build.go`
**File:** `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/ops/build.go`

- **Purpose:** Implements `BuildOp`, an op that reads an LLB definition file from an input ref and triggers a nested frontend solve (`FrontendLLBBridge.Solve`).
- **Important symbols/config:** `buildCacheType`; `NewBuildOp` validation via `opsutils.Validate`; `CacheMap` digest over serialized `pb.BuildOp`; `Exec` requires `pb.LLBBuilder`; definition path defaults to `pb.LLBDefaultDefinitionFile` and can be overridden by `pb.AttrLLBDefinitionFilename`.
- **Dependencies:** `snapshot.LocalMounter`, `fs.RootPath`, `llb.ReadFrom`, `frontend.FrontendLLBBridge`, `worker.WorkerRef`, `cachedigest`.
- **Integration role:** Bridges graph execution into sub-build execution; takes one input snapshot containing an LLB file, returns the nested solve’s primary result as the op output.
- **Risks:** Type assertions to `*worker.WorkerRef`; runtime index checks on input mapping; file-based LLB definition can fail on invalid/missing paths; explicit release logic for non-primary refs must remain correct to avoid leaks.
- **Study notes:** `Acquire` intentionally does not consume parallelism budget; `IsProvenanceProvider` marker is present; cleanup path uses deferred unmount with `retErr` handling.

## `diff.go`
**File:** `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/ops/diff.go`

- **Purpose:** Implements `diffOp` to compute filesystem diff between lower/upper refs.
- **Important symbols/config:** `diffCacheType`; cache digest includes serialized `pb.DiffOp`; dependency count only includes non-`pb.Empty` inputs.
- **Dependencies:** `worker.WorkerRef`, `cache.ImmutableRef`, `worker.CacheManager().Diff`, `solver.ProgressControllerFromContext`.
- **Integration role:** Produces incremental layer-like outputs in the solver graph; handles empty/self-diff fast paths before invoking cache manager.
- **Risks:** Input ordering is positional (`curInput`) and depends on lower/upper presence; wrong input types cause hard failure; nil-input handling is explicit but easy to regress.
- **Study notes:** Semantic shortcuts are important: empty-empty => nil ref, empty-upper => clone upper, same ref IDs => nil ref.

## `exec.go`
**File:** `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/ops/exec.go`

- **Purpose:** Core `ExecOp` implementation for running process steps with mounted inputs and committing outputs.
- **Important symbols/config:** `execCacheType`; `CacheMap` normalizes noisy fields (`ExtraHosts` IPs, proxy env, mount selectors/cache IDs in some cases); platform fields are part of cache key; legacy cache-compat path strips default root mount.
- **Dependencies:** `executor.Executor`, `mounts.MountManager`, `container.PrepareMounts`, `cache.Manager`, `session.Manager`, `logs.NewLogStreams`, `opsutils.NewContentHashFunc`, optional CDI manager hooks, secret/session APIs.
- **Integration role:** Main execution node for Dockerfile `RUN`-style behavior; wires mount prep, env construction, emulation injection, process execution, output commit, and error-context wrapping.
- **Risks:** Mutates `e.op.Meta.Args` when emulator is injected (statefulness across calls must be understood); complex deferred cleanup/commit logic is fragile; content-based caching enablement is safety-sensitive (`getMountDeps`); secret envs are injected into process env.
- **Study notes:** `Acquire` enforces optional weighted parallelism; `Samples()` exposes runtime resource recorder; `DEFAULT` content cache is intentionally disabled for root mount for cost/safety reasons.

## `exec_binfmt.go`
**File:** `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/ops/exec_binfmt.go`

- **Purpose:** Detects when host cannot run target platform binaries and supplies a mounted QEMU emulator binary.
- **Important symbols/config:** `qemuMountName`; `qemuArchMap`; `getEmulator` checks `archutil.SupportedPlatforms(false)` and looks for `buildkit-qemu-<arch>` in `PATH`.
- **Dependencies:** `platforms` normalization/matching, `exec.LookPath`, `snapshot.Mountable`, `fsutil/copy`, containerd `mount`.
- **Integration role:** Used by `ExecOp` to prepend emulator path to command args and add read-only emulator mount when cross-arch execution is needed.
- **Risks:** If emulator binary is absent, it logs warning and continues without emulation; platform variant checks for `amd64` can hard error; tempdir copy/mount lifecycle must not leak.
- **Study notes:** Includes targeted SELinux xattr workaround (`ignoreSELinuxXAttrErrorHandler`) for `ENOTSUP` on `security.selinux`.

## `file.go`
**File:** `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/ops/file.go`

- **Purpose:** Implements `fileOp` and `FileOpSolver` for declarative filesystem mutations (`mkdir`, `mkfile`, `symlink`, `rm`, `copy`) across refs.
- **Important symbols/config:** `fileCacheType`; cache digest built from normalized serialized actions plus optional action index topology; selector extraction from `Copy` and ownership lookups (`/etc/passwd`, `/etc/group`); `unlazyResultFunc` ensures extraction.
- **Dependencies:** `file` backend/ref manager, `flightcontrol.Group` (dedup concurrent input resolution), `errgroup`, `opsutils` selectors/content hashing, `worker.WorkerRef`, `cache` refs.
- **Integration role:** Executes file graph transformations with support for chaining action outputs as later action inputs; returns output refs indexed by declared outputs.
- **Risks:** Index validation and cycle detection are critical; commit vs mount reuse (`requiresCommit`) affects correctness; error path builds contextual exec errors and attempts partial commits; selector/content-hash logic influences cache safety and hit rate.
- **Study notes:** `isDefaultIndexes` preserves backward cache compatibility for common legacy index patterns; `dedupeSelectors` separates follow-link vs non-follow selectors and retains wildcard/filter selectors.

## `merge.go`
**File:** `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/ops/merge.go`

- **Purpose:** Implements `mergeOp` to merge multiple immutable refs into one.
- **Important symbols/config:** `mergeCacheType`; cache digest from serialized `pb.MergeOp`; deps length equals declared merge inputs.
- **Dependencies:** `worker.WorkerRef`, `worker.CacheManager().Merge`, `cache.WithDescription`, solver progress controller.
- **Integration role:** Graph node for union-like snapshot composition from multiple parent outputs.
- **Risks:** Nil input handling filters refs; if all refs are nil returns `nil` outputs (caller behavior must tolerate this); type assertion failures on non-worker refs.
- **Study notes:** `Acquire` is no-op; vertex name is propagated into cache manager description for traceability.

## `source.go`
**File:** `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/ops/source.go`

- **Purpose:** Implements `SourceOp` for resolving source identifiers and producing source snapshots.
- **Important symbols/config:** `sourceCacheType`; lazy, mutex-protected instance resolution (`instance()`); `Pin()` exposes resolved source identifier plus pin string.
- **Dependencies:** `source.Manager` (`Identifier`, `Resolve`), `source.SourceInstance` (`CacheKey`, `Snapshot`), `session.Manager`, `cachedigest`.
- **Integration role:** Entry-point op for source acquisition (e.g., contexts/remotes), providing both cache key and materialized snapshot.
- **Risks:** `pin` is set once (first cache key call) and reused; `session:` cache keys are rewritten to `random:` digest namespace to avoid deterministic sharing; `CacheMap` TODO notes missing os/arch dimension.
- **Study notes:** Supports optional parallelism semaphore; marked provenance provider.

## `user_linux.go`
**File:** `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/ops/user_linux.go`

- **Purpose:** Linux implementation of user/group resolution for file ownership operations.
- **Important symbols/config:** `getReadUserFn` returns `readUser`; resolves named users/groups from mounted `/etc/passwd` and `/etc/group`; by-ID sets numeric UID/GID directly.
- **Dependencies:** `snapshot.LocalMounter`, `continuity/fs.RootPath`, `moby/sys/user` parsers, `fsutil/copy.User`.
- **Integration role:** Consumed by file-op backend to map `pb.ChownOpt` into concrete ownership metadata during file actions.
- **Risks:** Missing passwd/group files are treated as “not found” (non-fatal), which may silently fall back to zero-values; mount/open failures are fatal; mount lifecycle must always unmount.
- **Study notes:** Group-by-name can override GID obtained from user lookup; ENOTDIR is treated like not-exist for robustness.

## `user_other.go`
**File:** `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/ops/user_other.go`

- **Purpose:** Fallback implementation for non-linux/non-windows platforms.
- **Important symbols/config:** Build tag `!linux && !windows`; `readUser` returns explicit unsupported error unless `chopt` is nil.
- **Dependencies:** Minimal (`snapshot`, `pb`, `worker`, `fsutil/copy`).
- **Integration role:** Keeps cross-platform build completeness while signaling unsupported ownership resolution behavior.
- **Risks:** Any non-nil chown request on these platforms fails hard.
- **Study notes:** Useful as a portability boundary marker in this package.

## `user_windows.go`
**File:** `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/ops/user_windows.go`

- **Purpose:** Windows-specific ownership resolution using SID semantics.
- **Important symbols/config:** `getReadUserFn` captures `worker`; `readUser` resolves `ByName` via `windows.ResolveUsernameToSID`; default/fallback SID is `ContainerAdministratorSidString`.
- **Dependencies:** `worker.Executor()`, `snapshot.Mountable.Mount`, `util/windows`, `fsutil/copy.User`.
- **Integration role:** Supplies Windows-compatible user mapping for file ops and chown-like behavior in container context.
- **Risks:** SID resolution depends on executor + mounted root availability; missing user mount for name lookup is an explicit error; defaults may mask intended non-admin ownership when by-name not used.
- **Study notes:** Ignores group mount parameter in Windows path (`_ snapshot.Mountable`), reflecting SID-centric model rather than Unix UID/GID split.

