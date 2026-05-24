# Research: sources/virtualization-containers/buildah/imagebuildah/stage_executor_test.go

Source group: `group-027262-c3c02d3ac4da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/imagebuildah/build.go`

- **Purpose**
  - Entry point for image builds (`BuildDockerfiles`): validates options, loads Dockerfiles (local/HTTP), preprocesses `.in` files via `cpp`, handles multi-platform fan-out, runs per-platform builds, and optionally assembles a manifest list.
- **Important symbols/config**
  - Re-exported constants/types: pull policies, compression constants, `Mount`, `BuildOptions`.
  - `BuildDockerfiles`: enforces constraints (`iidfile`/`metadata` invalid with multi-platform), tag validation, jobs semaphore setup, platform normalization, `SOURCE_DATE_EPOCH` handling.
  - `buildDockerfilesOnce`: parses/merges Dockerfiles, injects `TARGET*` defaults, creates executor, resolves target stage.
  - `platformsForBaseImages` + `baseImages`: computes common platform intersection across base-image manifest lists.
  - `preprocessContainerfileContents`: `.in` support using `cpp`, env `BUILDAH_CPPFLAGS`, plus explicit `cppFlags`.
- **Dependencies**
  - Heavy integration with `imagebuilder`, `buildah/define`, `libimage`, `containers/image` transports/manifests, `shortnames`, `platforms`, `semaphore`, and local executor creation.
- **Integration role**
  - Orchestrator layer between CLI/API options and the lower executor/stage engine.
  - Bridges single-image builds and multi-arch manifest-list output.
- **Risks**
  - Parallel platform builds append results unordered; caller gets `instances[0]` (deterministic first append winner, not necessarily first platform declaration).
  - Remote Dockerfile fetch uses `http.Get` directly (no custom timeout context propagation shown here).
  - Platform auto-detection via base images can fail hard when any base isn’t a manifest list.
- **Study notes**
  - Follow flow: `BuildDockerfiles` → `buildDockerfilesOnce` → `newExecutor` → `exec.Build`.
  - `TARGETPLATFORM` handling is intentionally BuildKit-compatible and user-arg precedence-sensitive.

---

## FILE: `sources/virtualization-containers/buildah/imagebuildah/build_linux.go`

- **Purpose**
  - Linux-specific setup for overlaying build context (`platformSetupContextDirectoryOverlay`) and SELinux labels.
- **Important symbols/config**
  - Creates temp scaffolding (`tmpdir`, `overlay.TempDir`), mounts overlay with `ForceMount`, returns merged path + labels + cleanup closure.
  - Validates absolute context path and ownership lookup via `unix.Stat`.
- **Dependencies**
  - `overlay` package, SELinux `label.InitLabels`, storage graph options.
- **Integration role**
  - Called per platform build before executor run to provide isolated context mount semantics.
- **Risks**
  - Overlay mount/cleanup failures can leave temporary artifacts; cleanup is best-effort.
  - Linux-only behavior means context write-discard semantics differ from non-Linux.
- **Study notes**
  - Returned `usingContextOverlay` flag is consumed downstream for mount behavior decisions.

---

## FILE: `sources/virtualization-containers/buildah/imagebuildah/build_linux_test.go`

- **Purpose**
  - Regression test that Dockerfile handles are closed on early error path in `BuildDockerfiles`.
- **Important symbols/config**
  - `TestFilesClosedProperlyByBuildDockerfiles` checks for expected missing-file error and verifies created Dockerfile paths are not in `/proc/self/fd`.
  - Helper `currentOpenFiles` scans symlinked FDs.
- **Dependencies**
  - Linux `/proc` behavior, `testify/assert`.
- **Integration role**
  - Guards resource-leak behavior in pre-build validation/file-loading path.
- **Risks**
  - Linux/proc-specific; not portable by design.
- **Study notes**
  - Test intentionally avoids full build execution by injecting a missing path.

---

## FILE: `sources/virtualization-containers/buildah/imagebuildah/build_notlinux.go`

- **Purpose**
  - Non-Linux stub for context overlay setup.
- **Important symbols/config**
  - `platformSetupContextDirectoryOverlay` is a no-op: returns original context dir, empty labels, `usingOverlay=false`, empty cleanup.
- **Dependencies**
  - Minimal (`define`, `storage`).
- **Integration role**
  - Keeps shared build pipeline compiling/running cross-platform with reduced isolation features.
- **Risks**
  - Behavioral parity gap versus Linux overlay/label path (notably context-write handling).
- **Study notes**
  - TODO indicates intended future non-Linux implementation.

---

## FILE: `sources/virtualization-containers/buildah/imagebuildah/executor.go`

- **Purpose**
  - Core build coordinator implementing multi-stage build execution, dependency analysis, cleanup, output/tagging, metadata/iidfile emission.
- **Important symbols/config**
  - `executor` struct: dense state carrier (cache, labels, annotations, stage maps, semaphores, policies, timestamps, outputs, security options).
  - `newExecutor`: initializes ignores, mounts, capabilities, secrets/SSH, source policy, rusage logging, args tracking.
  - `Build`: builds dependency map (`FROM`, `COPY --from`, `RUN --mount`, `FROM --after`), schedules stage goroutines with semaphore, handles skip-unused-stages, collects results.
  - Helpers: `waitForStage`, `buildStage`, `buildStageLabelLine`, `warnOnUnsetBuildArgs`, `resolveNameToImageRef`, `getImageTypeAndHistoryAndDiffIDs`.
- **Dependencies**
  - `imagebuilder`, `buildah`, `containers/image` transports, `sourcepolicy`, `sshagent`, `semaphore`, `config`.
- **Integration role**
  - Middle layer between parsed Dockerfile graph and per-stage executor mechanics.
  - Owns lifecycle and final side effects (tags, cleanup, outputs).
- **Risks**
  - Concurrency complexity (`cancel` shared across goroutines, shared maps/fields) requires careful race auditing.
  - Cleanup is multi-phase and mutable-state heavy; failure order can mask original build errors.
  - Stage dependency parsing includes custom `--after`; subtle ordering bugs here impact correctness.
- **Study notes**
  - Read `Build` in three passes: dependency discovery, concurrent stage execution, finalization/output.
  - `builtinAllowedBuildArgs` explains why some args bypass “unused arg” warnings.

---

## FILE: `sources/virtualization-containers/buildah/imagebuildah/stage_executor.go`

- **Purpose**
  - Implements per-stage instruction execution (`ADD/COPY/RUN/etc.`), caching logic, commit/tag behavior, and mount/context resolution.
- **Important symbols/config**
  - `stageExecutor` state: stage-local builder/mount/volume cache/runtime flags.
  - Volume preservation subsystem: `Preserve`, `volumeCache*` methods (VFS tar restore vs overlay strategy).
  - `Copy`/`performCopy`: supports heredoc sources, `--from` stage/image/additional contexts, URL/git handling, exclusions, ownership rules.
  - `Run`: resolves run mounts (`from=`), heredoc scripts/shebang, network flags, transient mounts, compat volume restore.
  - `prepare`: source policy evaluation, `FROM` sanitization, builder creation/mount, platform context reset.
  - `execute`: main instruction loop with layer/no-layer modes, cache lookup (`intermediateImageExists`), cache pull/push, rebase handling.
  - Commit/cache identity helpers: `getCreatedBy`, `buildMetadata`, `generateCacheKey`, `historyAndDiffIDsMatch`, `commit`, `tagExistingImage`.
- **Dependencies**
  - Broad buildah stack, imagebuilder parser, storage/image APIs, source policy, output export, checksum helpers.
- **Integration role**
  - Execution engine under `executor.buildStage`; translates resolved steps into container mutations and image artifacts.
- **Risks**
  - Very high control-flow complexity (cache, squash, output, stage dependencies) is regression-prone.
  - Additional build context URL download cache fields are mutated in-place; potential concurrent access concerns.
  - Cache matching relies on history/metadata synthesis; subtle drift in `createdBy` formatting can invalidate/reuse cache incorrectly.
- **Study notes**
  - Key mental split: `prepare` (base/container setup) vs `execute` (step loop) vs `commit/tag`.
  - `buildMetadata` is critical for cache correctness when flags mutate final image semantics.

---

## FILE: `sources/virtualization-containers/buildah/imagebuildah/stage_executor_test.go`

- **Purpose**
  - Unit tests for `historyEntriesEqual` behavior.
- **Important symbols/config**
  - Table-driven JSON history cases verify equality on timestamps, author/comment/created_by fields, and tolerance of unknown fields/case differences.
- **Dependencies**
  - OCI history struct, `testify`.
- **Integration role**
  - Protects cache-comparison primitive used by intermediate cache detection.
- **Risks**
  - Focused only on history-field equality; broader cache-key behavior isn’t covered here.
- **Study notes**
  - Good anchor for understanding what history differences are considered cache-breaking.

---

## FILE: `sources/virtualization-containers/buildah/imagebuildah/util.go`

- **Purpose**
  - Small utilities for mount flag parsing, deterministic path checksuming, reexec wrapper, and arg-map conversion.
- **Important symbols/config**
  - `getFromAndSourceKeysFromMountFlag`: extracts `type/source/from`.
  - `generatePathChecksum`: tar-walk hash with timestamp zeroing (stable across mtime changes).
  - `InitReexec`: passthrough to `buildah.InitReexec`.
  - `argsMapToSlice`: `k=v` conversion.
- **Dependencies**
  - stdlib tar/filesystem, `go-digest`, `buildah`.
- **Integration role**
  - Supports cache key generation and mount metadata parsing in stage execution.
- **Risks**
  - Checksum includes traversal/order semantics from `filepath.Walk`; portability and ordering assumptions matter.
  - Parsing mount flags via simple split may not handle escaped commas/equals.
- **Study notes**
  - Timestamp normalization in checksum is intentionally cache-friendly for content-based matching.

---

## FILE: `sources/virtualization-containers/buildah/imagebuildah/util_test.go`

- **Purpose**
  - Verifies `generatePathChecksum` against manual tar+digest computation.
- **Important symbols/config**
  - Recreates walk/tar process with zeroed timestamps; asserts exact digest match.
- **Dependencies**
  - stdlib tar/fs, `go-digest`, `testify`.
- **Integration role**
  - Confirms deterministic checksum behavior used in cache key inputs (notably RUN mount source hashing).
- **Risks**
  - Mirrors implementation closely; may miss shared-logic defects (oracle overlap).
- **Study notes**
  - Good reference for expected checksum invariants and normalization rules.

