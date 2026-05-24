# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/btrfs_installed_tag.sh

Source group: `group-035557-3f55929e5e41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/podman/vendor/go.podman.io/buildah/add.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/buildah/add.go)
- **Purpose**: Core implementation of `Builder.Add()` / copy semantics for local paths, URLs, and git URLs, including archive expansion, ignore filtering, ownership/mode controls, checksum verification, and `--link` layer staging.
- **Important symbols/config**
  - `AddAndCopyOptions`: central behavior surface (`Chown`, `Chmod`, `Checksum`, `Excludes`, `Parents`, `Timestamp`, `CertPath`, TLS skip verify, retries, `DryRun`, `Link`, `BuildMetadata`).
  - Source classifiers: `sourceIsGit`, `sourceIsRemote`, `isURL`.
  - Remote fetch path: `getURL()` builds a tar stream from HTTP response, applies TLS config/certs, optional digest verification, timestamp normalization.
  - Path/ignore helpers: `includeDirectoryAnyway`, `globbedToGlobbable`, `getParentsPrefixToRemoveAndParentsToSkip`.
  - Identity resolution: `userForRun`, `userForCopy`; directory prep helper `EnsureContainerPathAs`.
- **Dependencies**
  - Internal copy/archive engine: `go.podman.io/buildah/copier` (`Stat`, `Eval`, `Mkdir`, `Get`, `Put`).
  - Storage/idmap/ignore: `idtools`, `fileutils.PatternMatcher`, `userns`.
  - Network/TLS/retry: `net/http`, `tlsconfig`, `tlsclientconfig`, `common/pkg/retry`.
  - Metadata/digest/history: `opencontainers/go-digest`, OCI history types.
- **Integration role**
  - Feeds `Builder.ContentDigester` to support cache/history reproducibility.
  - Implements Dockerfile `ADD`/`COPY` behavior details expected by higher layers (`imagebuildah` stage execution).
  - `--link` path appends `LinkedLayer` metadata and persists builder state via `b.Save()`.
- **Risks / sharp edges**
  - `InsecureSkipTLSVerify` can intentionally disable cert validation.
  - Complex destination resolution (file vs dir, rename path, `WORKDIR`-relative behavior) is correctness-critical.
  - Ignore pattern exception logic (`includeDirectoryAnyway`) is explicitly heuristic and wildcard-sensitive.
  - Concurrent pipe/goroutine copy paths make error handling subtle (multierror aggregation is essential).
- **Study notes**
  - Read in order: `AddAndCopyOptions` -> `getURL()` -> `Add()` main flow -> `--link` epilogue.
  - Cross-check changelog items for this file’s evolution: `ADD/COPY --link`, proxy support, timestamp/checksum handling, git-source support.

## [sources/virtualization-containers/podman/vendor/go.podman.io/buildah/btrfs_installed_tag.sh](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/buildah/btrfs_installed_tag.sh)
- **Purpose**: Build-time capability probe; checks whether `<btrfs/ioctl.h>` is available to the C preprocessor.
- **Important symbols/config**
  - Uses `${CPP:-${CC:-cc} -E}` plus `${CPPFLAGS}`.
  - Emits `exclude_graphdriver_btrfs` if the header check fails.
- **Dependencies**
  - Host toolchain (`cc`/`cpp`) and system headers.
- **Integration role**
  - Controls conditional build tags/features so btrfs graphdriver code is excluded on systems without dev headers.
- **Risks**
  - Environment/toolchain differences can change probe result; missing compiler or nonstandard header locations can disable btrfs support unexpectedly.
- **Study notes**
  - This is a minimal “compile test as feature flag” script; behavior is binary and side-effect free.

## [sources/virtualization-containers/podman/vendor/go.podman.io/buildah/buildah.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/buildah/buildah.go)
- **Purpose**: Defines the main Buildah library API surface and persistent `Builder` state model.
- **Important symbols/config**
  - Constants: `Package`, `Version`, `containerType`, `stateFile`.
  - Core structs: `Builder`, `BuilderInfo`, `BuilderOptions`, `ImportOptions`, `ImportFromImageOptions`.
  - API entry points: `NewBuilder`, `ImportBuilder`, `ImportBuilderFromImage`, `OpenBuilder`, `OpenBuilderByPath`, `OpenAllBuilders`, `(*Builder).Save()`.
  - Aliased policy/config types from `define` (`PullPolicy`, `NetworkConfigurationPolicy`, `CommonBuildOptions`, etc.).
- **Dependencies**
  - Storage backend: `go.podman.io/storage`.
  - Image/config types: OCI v1 and Docker V2 image structs.
  - Network abstraction: `common/libnetwork/types`.
  - State persistence: JSON marshal/unmarshal + atomic write (`ioutils.AtomicWriteFile`).
- **Integration role**
  - Serves as the durable control-plane object for all build operations; other files mutate this struct and call `Save()`.
  - Performs builder discovery and filtering by state file/type marker to distinguish Buildah-managed containers from others.
- **Risks / sharp edges**
  - State compatibility hinges on `containerType`/JSON layout; incompatible changes can orphan existing builder metadata.
  - `GetBuildInfo` sorts `b.Capabilities` in place, mutating object state during read/inspect.
  - Open-by-path scans all containers and tolerates partial corruption; operationally robust but potentially expensive.
- **Study notes**
  - Treat this file as the canonical “domain model + lifecycle entrypoints” reference before diving into operation-specific files (`add.go`, run/commit code).

## [sources/virtualization-containers/podman/vendor/go.podman.io/buildah/changelog.txt](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/buildah/changelog.txt)
- **Purpose**: Release history ledger for vendored Buildah, from early 1.x to v1.42.0 (2025-10-17).
- **Important signals**
  - Recent lines directly tied to studied code: `ADD/COPY --link`, git source support, timestamp and checksum behavior, proxy/TLS/cert improvements, copy destination fixes.
  - Frequent dependency/security churn (`containers/{common,image,storage}`, `runc`, `docker`, `golang.org/x/*`).
  - Ongoing behavioral alignment with Dockerfile semantics plus rootless/userns/network hardening.
- **Integration role**
  - Explains why `add.go`/`buildah.go` have layered compatibility logic and many option flags: these are accumulated compatibility and security increments.
- **Risks**
  - Vendored code may diverge from upstream quickly due to high release velocity.
  - Backports/cherry-picks can be hard to reason about without mapping code to specific changelog entries.
- **Study notes**
  - For source research, use this file as a timeline index: start from versions mentioning target subsystem (`add/copy`, `builder state`, `copier`, `rootless`) and then inspect corresponding code paths.

