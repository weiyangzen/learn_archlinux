# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/imagebuildah/build_notlinux.go

Source group: `group-035565-36db0d7f4242`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/imagebuildah/build.go`
- **Purpose:** Top-level build entrypoint for Containerfile/Dockerfile builds. It validates options/inputs, loads and optionally preprocesses Dockerfiles, resolves platform targets, fans out per-platform builds, and optionally assembles a manifest list.
- **Important symbols/config:**
  - `BuildDockerfiles(...)`: orchestration entry; validates tags/volumes, handles `.in` preprocessing via `cpp`, sets job semaphore, handles `--all-platforms`, `SOURCE_DATE_EPOCH`, and multi-platform manifest creation.
  - `buildDockerfilesOnce(...)`: parses/merges Dockerfiles into one stage tree, injects buildkit-like `TARGET*` defaults, creates `executor`, runs stages.
  - `platformsForBaseImages(...)` + `baseImages(...)`: infer common platform intersection across base-image manifest lists for `AllPlatforms`.
  - `platformIsAcceptable(...)`: rejects unknown/invalid OS/arch entries.
- **Dependencies:** `imagebuilder` parser/stage model, `libimage` manifest-list APIs, `containers/image` transports/manifests/shortname resolution, `buildah/define` options, `semaphore` + `multierror` for parallel platform builds.
- **Integration role:** Bridges CLI/API build options into executor-stage machinery and manifest-list publication; this is the main glue between parsing, platform resolution, per-platform execution, and output identity (`id`, canonical `ref`).
- **Risks:**
  - Remote Dockerfile fetch uses plain `http.Get` and trusts response body shape/content.
  - `.in` preprocessing depends on host `cpp`; behavior varies with env (`BUILDAH_CPPFLAGS`) and tool availability.
  - Multi-platform returns first instance ID/ref when no manifest is requested; deterministic but semantically arbitrary.
  - Shared mutable option fields require care; code clones args to avoid concurrent map access, but future option fields may need similar treatment.
- **Study notes:** Follow control flow in this order: option normalization -> Dockerfile loading/preprocess -> platform expansion -> per-platform goroutines -> manifest stitching. The `AllPlatforms` path is critical for understanding cross-image platform intersection logic.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/imagebuildah/build_linux.go`
- **Purpose:** Linux-specific build-context overlay setup with SELinux labeling.
- **Important symbols/config:**
  - `platformSetupContextDirectoryOverlay(...)`: absolute-path normalization, ownership stat, SELinux labels via `label.InitLabels`, temp scaffolding, `overlay.MountWithOptions`, cleanup closure.
- **Dependencies:** `buildah/pkg/overlay`, SELinux label package, `storage` graph options, `unix.Stat`, tempdir helper.
- **Integration role:** Called per platform build before execution; returns effective context dir plus process/mount labels used by stage containers.
- **Risks:**
  - Overlay mount/setup failures are fatal for build.
  - Cleanup depends on deferred paths and may leave artifacts on partial failures.
  - SELinux/mount label mismatches can cause hard-to-debug access issues.
- **Study notes:** Compare returned tuple usage in `BuildDockerfiles` goroutine (`contextDirectory`, labels, `usingContextOverlay`, `cleanupOverlay`) to understand lifecycle and isolation guarantees.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/imagebuildah/build_notlinux.go`
- **Purpose:** Non-Linux stub for context-overlay setup.
- **Important symbols/config:**
  - `platformSetupContextDirectoryOverlay(...)` returns original context, empty labels, `usingOverlay=false`, no-op cleanup.
- **Dependencies:** Minimal (`define`, `storage`) for signature parity.
- **Integration role:** Preserves cross-platform build path compatibility while disabling Linux-only overlay/label behavior.
- **Risks:** Behavioral divergence from Linux (no overlay isolation, no label handling) may affect reproducibility/security semantics.
- **Study notes:** Treat as portability shim; any logic assuming overlay semantics must gate on returned boolean.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/imagebuildah/executor.go`
- **Purpose:** Build-level execution coordinator across parsed stages; manages dependency analysis, stage scheduling, cleanup, output/tag/IID/metadata emission.
- **Important symbols/config:**
  - `executor` struct: central state (cache refs, args, stage maps, contexts, labels/annotations/envs, cleanup flags, semaphore, source policy, output controls).
  - `newExecutor(...)`: materializes runtime config from `BuildOptions` (ignore files, mounts, secrets/SSH, source policy, resource logging, args tracking).
  - `Build(...)`: computes stage dependency graph (`FROM`, `COPY/ADD --from`, `RUN --mount from=`, `FROM --after=`), warns on unset args, runs stages with semaphore+goroutines, handles cancellation/error propagation, final tagging/writes.
  - `waitForStage(...)`: dependency synchronization primitive.
  - `buildStage(...)`: per-stage pre/post handling (injected ENV/LABEL, stage-label metadata, execution, stage image map updates).
- **Dependencies:** `imagebuilder` stages, `buildah` commit results/storage operations, `containers/image` transports, `sourcepolicy`, `semaphore`, synchronization primitives.
- **Integration role:** Core orchestrator between high-level build inputs and low-level stage execution (`stageExecutor.execute`), including concurrency and artifact lifecycle.
- **Risks:**
  - Complex concurrent flow (`cancel`, shared maps, semaphore acquire/release loops) is correctness-sensitive.
  - Dependency extraction from parsed flags is string-based and easy to regress with syntax edge cases.
  - Cleanup executes both deferred and explicit paths; ordering/idempotency must remain safe.
  - Warning semantics for args depend on target-stage pruning and global arg detection.
- **Study notes:** Start with `Build()` end-to-end, then inspect how `dependencyMap`, `afterDependency`, and `terminatedStage` interact with `waitForStage()` to enforce partial ordering.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/imagebuildah/stage_executor.go`
- **Purpose:** Implements per-stage instruction execution (`ADD/COPY/RUN/etc.`), caching, commit/rebase loops, volume preservation semantics, and build-output export.
- **Important symbols/config:**
  - `stageExecutor` struct: stage-local mutable state (builder/mountpoint/volume caches, step flags, output).
  - Volume preservation API: `Preserve`, `volumeCacheInvalidate`, `volumeCacheSave*`, `volumeCacheRestore*` (overlay vs VFS behavior).
  - Instruction handlers: `Copy(...)`, `performCopy(...)`, `Run(...)`, `UnrecognizedInstruction(...)`.
  - Base/container setup: `sanitizeFrom`, `prepare`, `getImageRootfs`.
  - Main loop: `execute(...)` handles cache lookup/pull/push, step execution, commit decisions, rebasing containers between layers, final squash/confidential/SBOM paths.
  - Cache identity: `getCreatedBy`, `generateCacheKey`, `historyAndDiffIDsMatch`, `intermediateImageExists`.
  - Output/commit: `commit`, `tagExistingImage`, `generateBuildOutput`.
- **Dependencies:** `buildah.Builder` APIs, `imagebuilder` AST and resolver, `containers/image` copy/manifest/reference, storage graph, checksum/export helpers, source policy, parser/util helpers.
- **Integration role:** This is the engine that turns each parsed Dockerfile step into container mutations and image artifacts while preserving Docker/buildkit compatibility behaviors.
- **Risks:**
  - Cache correctness is sensitive to `createdBy` string construction, mount checksums, platform matching, and history/diffID comparison.
  - Many behavior branches (`layers`, `squash`, `saveStages`, additional contexts, heredocs, `--link`) increase regression surface.
  - Filesystem operations for heredocs, temp dirs, and volume tar snapshots can leak or race if lifecycle assumptions change.
  - Non-trivial interactions between stage dependencies and cache avoidance for stage-backed mounts.
- **Study notes:** Best reading order: `execute` -> `prepare`/`commit` -> cache helpers -> `Copy`/`Run` handlers. Track how `didExecute`, `hasLink`, and `isLastStep` alter history and commit options.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/imagebuildah/util.go`
- **Purpose:** Small utility helpers shared by stage/executor logic.
- **Important symbols/config:**
  - `getFromAndSourceKeysFromMountFlag(...)`: parses `--mount=` tokens for `type/source/from`.
  - `generatePathChecksum(...)`: deterministic tar-stream SHA256 for file/dir trees (mtime/atime/ctime zeroed).
  - `InitReexec()`: wrapper to buildah reexec init.
  - `argsMapToSlice(...)`: map-to-`key=value` conversion for arg precedence chains.
- **Dependencies:** stdlib tar/filesystem/walk, `opencontainers/go-digest`, `buildah`.
- **Integration role:** Supports cache key construction (`RUN --mount` source checksums), arg-resolution precedence plumbing, and process bootstrap.
- **Risks:**
  - `--mount` parser is simplistic (split on commas/equals), may mis-handle escaped/complex values.
  - Checksum walk behavior depends on filesystem traversal details and includes header metadata except normalized times.
- **Study notes:** `generatePathChecksum` is cache-critical; changes here directly affect cache hit/miss behavior for bind-mounted RUN sources.

