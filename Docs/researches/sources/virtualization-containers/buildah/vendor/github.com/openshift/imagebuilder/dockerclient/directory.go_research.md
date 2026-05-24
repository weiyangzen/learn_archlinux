# Research: sources/virtualization-containers/buildah/vendor/github.com/openshift/imagebuilder/dockerclient/directory.go

Source group: `group-027808-1d44ab764d5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/openshift/imagebuilder/dockerclient/archive.go`

**Purpose**
- Provides archive production/transformation utilities for Dockerfile `ADD/COPY` semantics across URL, disk, tar file, and container sources.
- Centralizes path remapping, exclude filtering, ownership/mode normalization, and hardlink handling when streaming tar content.

**Important symbols / configuration**
- `FilterArchive`, `transformArchive`: streaming tar filter pipeline with per-entry callback (`TransformFileFunc`).
- `NewLazyArchive`: lazily emits tar entries from callback (`CreateFileFunc`), used by URL ingestion.
- `archiveFromURL`, `archiveFromDisk`, `archiveFromFile`, `archiveFromContainer`: source-specific archive constructors.
- `archiveMapper` + `newArchiveMapper` + `archivePathMapper`: core path rewrite engine; determines destination mapping and whether destination must be treated as directory.
- `dstNeedsToBeDirectoryError`: control-flow signal to retry copy with directory semantics.
- `archiveOptionsFor`: computes `archive.TarOptions` (`IncludeFiles`, `RebaseNames`, excludes, UID/GID 0 defaults).

**Dependencies**
- Tar and IO primitives (`archive/tar`, pipes, `io.Copy`).
- Podman storage libs: `archive`, `fileutils`, `idtools`, `ioutils`.
- Pattern matching: `github.com/moby/patternmatcher`.
- Logging: `k8s.io/klog`.

**Integration role**
- Called by higher-level executor copy paths (`client.go`) to prepare uploadable tar streams.
- Bridges Docker-like path semantics with daemon/container APIs, including re-fetching source archive entries for hardlink recovery (`FetchArchiveFunc`).

**Risks / edge cases**
- Goroutine + shared `returnedError` in `archiveFromDisk` is unsynchronized (possible race in strict race-detect terms).
- `archiveMapper.Filter` hardlink refetch path reads from `pr` via `io.ReadAll(pr)` after `tr2.Next()`, which can include more than a single file body if stream shape changes.
- URL handling trusts `http.Get` directly (no timeout/context in this file).
- Complex rename/exclude interactions can trigger retry path via `dstNeedsToBeDirectoryError`; subtle behavior differences depend on source pattern and destination form.

**Study notes**
- Understand this file as “tar stream compiler”: source normalization -> mapping/exclusion -> upload-ready stream.
- The hardest logic is hardlink preservation when target was excluded/not copied; track `renameLinks` and `refetch`.
- Compare `archivePathMapper` cases (no wildcard, root wildcard, nested wildcard) with Docker `COPY` expectations.

---

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/openshift/imagebuilder/dockerclient/client.go`

**Purpose**
- Implements `ClientExecutor`: Docker-daemon-backed execution of parsed Dockerfile stages/steps using `go-dockerclient`.
- Handles lifecycle: image resolution/pull, container creation/start, step execution, `COPY/ADD`, commit/tag, cleanup.
- Includes volume snapshot/restore support to preserve `VOLUME` contents across `RUN`.

**Important symbols / configuration**
- `ClientExecutor` fields: context source (`Directory`/`ContextArchive`), tagging, pull policy (`AllowPull`), strictness flags, transient mounts, logging, deferred cleanup list.
- Stage flow: `WithName`, `Stages`, `Prepare`, `Execute`, `Commit`, `Build`.
- Image flow: `LoadImageWithPlatform`, `CreateScratchImage`, `AuthFn`/`NoAuthFn`.
- Copy flow: `Copy`, `CopyContainer`, `Archive`, `archiveFromContainer`, `isContainerGlobMultiple`.
- Runtime mutation helpers: `EnsureContainerPath*`, `getUser`, chmod/chown tar transforms.
- Volume preservation: `ContainerVolumeTracker` (`Save`, `Restore`, `Invalidate`, `Release`) and `snapshotPath`.

**Dependencies**
- `github.com/fsouza/go-dockerclient` for Docker API operations.
- `github.com/openshift/imagebuilder` parser/builder abstractions.
- Local archive/directory helpers from sibling files.
- `imageprogress` for pull progress rendering.

**Integration role**
- Main orchestrator tying Dockerfile AST execution to low-level archive and container APIs.
- Uses `archive.go` stream mapping logic to implement `COPY/ADD` semantics, including cross-stage `--from`.
- Uses `directory.go` checks to disambiguate destination path behaviors against live container filesystem.

**Risks / edge cases**
- Cleanup robustness depends on deferred callbacks ordering; failures are collected/logged but not always fatal.
- `RUN` intentionally rejects several modern flags (`--mount`, `--network`, heredoc), limiting Dockerfile compatibility.
- `Restore` uses shell deletion (`rm -rf $@`) and assumes POSIX shell availability and root-capable exec user.
- Multiple retries/stream transforms around `dstNeedsToBeDirectoryError` are subtle; upload errors can mask root cause.
- UID/GID lookup from container `/etc/passwd` and `/etc/group` can fail on minimal images.

**Study notes**
- Read in three passes: stage orchestration, copy/archive pipeline, volume tracking.
- Key behavior contracts live at boundaries: Docker daemon tar APIs, imagebuilder step model, and local mapper/filter behavior.
- Important to trace `COPY` end-to-end: Dockerfile copy spec -> `CopyContainer` -> `Archive`/`archiveFromContainer` -> transformed tar upload.

---

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/openshift/imagebuilder/dockerclient/copyinfo.go`

**Purpose**
- Resolves source selectors for `ADD/COPY` into concrete `CopyInfo` entries (files/dirs), including wildcard expansion and URL download helper.
- Normalizes path forms used by archive creation logic.

**Important symbols / configuration**
- `CopyInfo` struct: `FileInfo`, `Path`, `FromDir` (plus deprecated `Decompress`).
- `CalcCopyInfo` / `calcCopyInfo`: wildcard-aware expansion and root flattening behavior when `origPath == "."`.
- `DownloadURL`: fetches remote source into temp dir and returns local `CopyInfo`.
- Helpers: `trimLeadingPath`, `trimTrailingSlash`, `trimTrailingDot`, `containsWildcards`, `isURL`.

**Dependencies**
- Standard fs/path/http packages only.

**Integration role**
- Feeds `archiveFromDisk`/`archiveOptionsFor` with accurate source set and metadata (`FromDir` influences rebasing behavior).
- URL helper aligns remote sources to file-based copy flow.

**Risks / edge cases**
- Wildcard matching walks entire `rootPath`, so large trees may be expensive.
- `http.Get` in `DownloadURL` has no explicit timeout/context here.
- Path normalization differences between OS semantics (`filepath`) and container-style slash paths can be subtle.

**Study notes**
- `FromDir` is important: distinguishes explicit directory copy intent from single-file mapping.
- `origPath == "."` has special flattening logic that changes include set shape.

---

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/openshift/imagebuilder/dockerclient/directory.go`

**Purpose**
- Provides `DirectoryCheck` implementation against a live container path by probing archive headers from `DownloadFromContainer`.

**Important symbols / configuration**
- `DirectoryCheck` interface with `IsDirectory(path string)`.
- `directoryCheck` + `newDirectoryCheck`.
- `isContainerPathDirectory`: streams first tar header from daemon export and infers directory status.

**Dependencies**
- `go-dockerclient` `DownloadFromContainer`.
- Tar reader and context cancellation for early termination.

**Integration role**
- Used during archive mapping/copy operations to decide destination interpretation (file vs directory), affecting rename/rebase logic and retry behavior.

**Risks / edge cases**
- Non-existent paths are treated as non-errors (404 normalized), which is intentional but can hide intent mistakes.
- Relies on daemon export behavior; unusual tar output or API differences could affect first-header inference.
- Concurrent cancel/discard flow is correct for draining but adds complexity to debugging intermittent stream errors.

**Study notes**
- This is a lightweight probe utility, not a full stat call.
- Its result directly influences `COPY` destination semantics in `archive.go`/`client.go`, so mismatches have high behavioral impact.

