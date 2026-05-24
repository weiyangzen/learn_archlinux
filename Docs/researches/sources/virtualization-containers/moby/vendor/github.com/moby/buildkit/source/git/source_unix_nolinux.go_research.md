# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/git/source_unix_nolinux.go

Source group: `group-033634-31f6a2132855`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/git/bundle.go`
- **Purpose**: Implements Git bundle mode for BuildKit git source, including bundle locator parsing usage, secure blob download, staged import into temp bare repos, metadata resolution via `ls-remote`, and optional checkout output as a single bundle file.
- **Important symbols/config**
  - `bundleFileName`, `bundleImportFileName`, `bundleFallbackRef`: naming and fallback ref behavior.
  - `bundleTargetRef(ref)`: normalizes symbolic refs for bundle creation; preserves `refs/tags/*`, maps others to `refs/heads/*`.
  - `detectBundleSHA256`: probes bundle object ID length via `git ls-remote` to decide SHA-1 vs SHA-256 repo init.
  - `stageBundle` / `ensureStagedBundle` / `releaseStagedBundle`: lazy stage-and-cache lifecycle with cleanup ownership transfer to `JobContext`.
  - `downloadBundleToFile` + `writeBundleToMount`: symlink-safe writes using `os.OpenRoot`.
  - `resolveBundleMetadata`: short-circuits for commit-pinned refs, otherwise resolves via staged `file://` repo.
  - `checkoutAsBundle`: emits bundle artifact instead of worktree when `CheckoutBundle` is enabled.
- **Dependencies**: `blobfetch.FetchBlob`, `session.Group`, `solver.JobContext`, `cache/snapshot` mounts, `gitutil.GitCLI`, `opencontainers/go-digest`.
- **Integration role**: Hooks into the same metadata/fetch pipeline as normal git remote by swapping in staged `file://` repos, minimizing branching in higher-level logic.
- **Risks**
  - Temp-dir lifecycle correctness depends on `JobContext.Cleanup` registration or explicit release paths.
  - Bundle imports assume valid refs/object graph; failure surfaced early with commit existence checks.
  - Ref normalization may map ambiguous short names to heads (intentional but behaviorally significant).
- **Study notes**: This file is primarily a security and lifecycle hardening layer around bundle transport, not a separate checkout engine.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/git/identifier.go`
- **Purpose**: Defines `GitIdentifier` (all git source attrs), provenance capture, and static validation/parsing for bundle-related attributes.
- **Important symbols/config**
  - `GitIdentifier` fields include auth, SSH, checksum/ref, subdir, signature verification, `Bundle*`, `CheckoutBundle`, `FetchByCommit`, `MTime`.
  - `Capture`: records git source + optional bundle URL + secret/SSH provenance entries.
  - `validateBundleAttrs`: enforces bundle constraints (`git.bundle` requires checksum; compatibility checks like `checkoutbundle` vs `keepgitdir/subdir`).
  - `splitBundleLocator` / `parseBundleLocator`: custom parsing for `docker-image+blob://` and `oci-layout+blob://...@sha256:...`; rejects non-`sha256` digests.
- **Dependencies**: `gitutil`, containerd `reference.Parse`, BuildKit provenance types, `srctypes`.
- **Integration role**: Front-door attribute normalization/validation used by `Source.Identifier`, preventing invalid states before fetch/checkout paths.
- **Risks**
  - Tight validation means caller attr mistakes fail early (good), but compatibility assumptions must stay aligned with runtime behavior.
  - Digest algorithm restriction is strict by design; future algorithm expansion requires coordinated fetch/hash changes.
- **Study notes**: Bundle locator parsing is intentionally not `net/url` due to scheme/body edge cases.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/git/mtime_unix.go`
- **Purpose**: Unix implementation of symlink-safe timestamp updates.
- **Important symbols/config**: `lchtimes(path, t)` uses `unix.UtimesNanoAt(..., AT_SYMLINK_NOFOLLOW)` to set atime/mtime without following symlinks.
- **Dependencies**: `golang.org/x/sys/unix`.
- **Integration role**: Used by snapshot mtime normalization (`MTime=commit`) to apply timestamps consistently across files and symlinks.
- **Risks**: Platform syscall behavior differences across Unix variants could affect edge-case filesystem semantics.
- **Study notes**: Complements `os.Chtimes` for non-symlink paths in `resetSnapshotMtimes`.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/git/mtime_windows.go`
- **Purpose**: Windows stub for `lchtimes`.
- **Important symbols/config**: `lchtimes` returns `nil` (no-op).
- **Dependencies**: only `time`.
- **Integration role**: Satisfies cross-platform build interface for mtime normalization logic.
- **Risks**: Symlink timestamp normalization is effectively skipped on Windows, so reproducibility may differ versus Unix.
- **Study notes**: Intent appears pragmatic compatibility rather than parity.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/git/source.go`
- **Purpose**: Core BuildKit git source implementation: identifier parsing, metadata resolution, auth/SSH handling, remote cache repo management, fetch/update logic, checkout/snapshot creation, signature verification, and cache key generation.
- **Important symbols/config**
  - `Source`, `Opt`, `Metadata`, `MetadataOpts`, `gitSourceHandler`.
  - Attr parsing in `Identifier(...)` maps `pb.Attr*` to `GitIdentifier` and runs validation.
  - Metadata flow: `ResolveMetadata` → `resolveMetadata`/`resolveMetadataFromURL`; supports normal, bundle, commit-pinned, and fetch-by-commit modes.
  - Fetch flow: `remoteFetch` + `tryRemoteFetch` with shared bare repo locking and recovery on tag/ref conflicts.
  - Checkout flow: `Snapshot` → `checkout` or `checkoutAsBundle` (from `bundle.go`), subdir extraction, submodule update, compatibility mode fixes, optional commit-time mtimes.
  - Security hardening: `validateDirsOnly`, `rootRelativePath`, `file://` clone defense-in-depth, credential redaction, symlink-aware root operations.
  - Signature path: `addGitObjectsToMetadata` + `verifyGitSignature` for commit/tag verification policy.
- **Dependencies**: BuildKit cache/session/solver/snapshot/provenance internals, `gitutil`, `gitobject`, `gitsign`, `pgpsign`, containerd docker remotes, grpc status/codes.
- **Integration role**: Central orchestration point tying identifier attrs and session context to deterministic cached git snapshots used by LLB solve.
- **Risks**
  - Complex state coupling (`src.Ref`, `cacheCommit`, `sha256`, bundle staging) can create subtle ordering bugs.
  - Shared bare repo mutation/ref updates under moving remotes remains race/consistency-sensitive despite locks and retry/reset paths.
  - Signature verification correctness depends on object type resolution and annotated-tag handling nuances.
- **Study notes**: Key file to understand behavior branches; read alongside `bundle.go` for bundle-specific control flow and lifecycle ownership.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/git/source_darwin.go`
- **Purpose**: Darwin-specific process group attributes for reexec git wrapper path.
- **Important symbols/config**: `reexecSysProcAttr = unix.SysProcAttr{Setpgid:true}`.
- **Dependencies**: `x/sys/unix`.
- **Integration role**: Used by non-Linux Unix reexec launcher (`source_unix_nolinux.go`) for signal handling/child process grouping.
- **Risks**: No `Pdeathsig` on Darwin; cleanup relies on explicit signal forwarding/cancellation paths.
- **Study notes**: Minimal platform shim.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/git/source_freebsd.go`
- **Purpose**: FreeBSD-specific process attributes for reexec wrapper.
- **Important symbols/config**: `Setpgid:true`, `Pdeathsig:SIGTERM`.
- **Dependencies**: `x/sys/unix`.
- **Integration role**: Same as Darwin shim, with stronger parent-death termination behavior.
- **Risks**: Behavior depends on FreeBSD signal semantics; still coupled to wrapper signal-forwarding logic.
- **Study notes**: Slightly stricter child lifecycle than Darwin.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/git/source_linux.go`
- **Purpose**: Linux-specific command runner ensuring standard umask and robust process-group cancellation.
- **Important symbols/config**
  - `runWithStandardUmask`: runs command in locked OS thread.
  - `unshareAndRun`: `syscall.Unshare(CLONE_FS)` + `Umask(0022)` then run.
  - `runProcessGroup`: starts child with new process group, sends `SIGTERM` on context cancel, escalates to `SIGKILL` after 10s.
- **Dependencies**: `syscall`, `x/sys/unix`, runtime threading primitives.
- **Integration role**: Injected via `gitCLI(... WithExec(runWithStandardUmask))` to standardize git subprocess behavior across executor environments.
- **Risks**
  - Thread locking/unshare complexity can be fragile if reused incorrectly.
  - Cancellation depends on process-group semantics; mis-grouping would leak children.
- **Study notes**: This is a reproducibility and cleanup control point, not git logic itself.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/git/source_unix_nolinux.go`
- **Purpose**: Non-Linux Unix implementation of standard-umask execution via `reexec`.
- **Important symbols/config**
  - Registers `gitCmd = "umask-git"`; `gitMain` resets umask then reexecs original command.
  - Forwards signals to child/process group; maps exit statuses to parent exit code.
  - `runWithStandardUmask` wraps command through `reexec.Self()`, with cancel-driven TERM/KILL escalation.
- **Dependencies**: `moby/sys/reexec`, `x/sys/unix`, OS signal/syscall packages.
- **Integration role**: Platform-equivalent of Linux runner where `unshare` path is unavailable.
- **Risks**
  - Reexec indirection increases complexity and signal/exit propagation edge cases.
  - Correctness depends on `reexecSysProcAttr` per-OS shims.
- **Study notes**: Important for portability; behavior mirrors Linux intent through different mechanism.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/git/source_windows.go`
- **Purpose**: Windows execution wrapper for git subprocesses with context cancellation.
- **Important symbols/config**: `runWithStandardUmask` directly `Start`/`Wait`; on context cancel calls `Process.Kill`.
- **Dependencies**: standard `os/exec`, `context`.
- **Integration role**: Windows-compatible `WithExec` target for git CLI calls.
- **Risks**: No Unix-style process-group TERM/KILL escalation; descendant processes may behave differently under cancellation.
- **Study notes**: Simplest platform runner; prioritizes compatibility over parity with Unix process semantics.

