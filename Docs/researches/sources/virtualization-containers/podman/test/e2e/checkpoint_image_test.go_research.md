# Research: sources/virtualization-containers/podman/test/e2e/checkpoint_image_test.go

Source group: `group-034828-cb83a25a5e5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/e2e/artifact_created_test.go`
- **Purpose:** Verifies artifact creation timestamps are emitted and preserved correctly in OCI annotations.
- **Important symbols/config:** Local helper `createArtifactFile(size)`; annotation key `org.opencontainers.image.created`; RFC parse with `time.RFC3339Nano`; `--append` behavior check.
- **Dependencies:** Ginkgo/Gomega; Podman e2e harness (`podmanTest.PodmanExitCleanly`, `InspectArtifact`); filesystem/time packages.
- **Integration role:** Guards artifact metadata contract used by `artifact inspect` and append workflows.
- **Risks:** Time-window assertions can be flaky on slow/clock-skewed systems; relies on annotation presence in manifest.
- **Study notes:** Complements broader artifact tests by isolating timestamp semantics.

## `sources/virtualization-containers/podman/test/e2e/artifact_mount_test.go`
- **Purpose:** Tests runtime mounting of artifact blobs into containers across single/multi-blob and filtering modes.
- **Important symbols/config:** Mount options `type=artifact` with `dst`, `title`, `digest`, `name`; conflict checks for duplicate destinations; restart behavior after artifact deletion/recreation.
- **Dependencies:** Shared artifact constants (`ARTIFACT_SINGLE`, `ARTIFACT_MULTI`, etc.); ALPINE image; podman run/exec/restart paths.
- **Integration role:** Validates artifact mount resolution, filename derivation, and lifecycle interaction with container runtime.
- **Risks:** SELinux is intentionally disabled (`--security-opt=label=disable`) due known issue; hardcoded digests/content couple tests to fixture immutability.
- **Study notes:** Strong negative coverage for destination conflicts and “artifact removed while mounted” behavior.

## `sources/virtualization-containers/podman/test/e2e/artifact_test.go`
- **Purpose:** Main end-to-end suite for `podman artifact` CLI: add/append/list/inspect/push/pull/rm/extract and auth flows.
- **Important symbols/config:** Constants for test artifacts in quay; checks for format fields (`.Digest`, `.VirtualSize`, `.Created`, `.CreatedAt`); options `--append`, `--type`, `--file-type`, `--annotation`, `--authfile`, `--creds`, `--retry`; helpers `digestToFilename`, `readFileToString`.
- **Dependencies:** Ginkgo/Gomega; OCI annotation constants (`imgspec.AnnotationTitle`); registry setup/auth helpers; random port utilities.
- **Integration role:** Primary contract test matrix for artifact UX and store/registry interoperability.
- **Risks:** Heavy reliance on external/fixture images and local registry startup; remote vs local stderr/stdout differences; many timing-sensitive and error-message exact-match assertions.
- **Study notes:** Includes security-path test (`ARTIFACT_EVIL`) preventing path traversal-like titles during extraction.

## `sources/virtualization-containers/podman/test/e2e/attach_test.go`
- **Purpose:** Verifies `podman attach` behavior for invalid targets, container state constraints, latest selection, and signal proxying.
- **Important symbols/config:** `attach`, `container attach`, `--sig-proxy=false`, latest container handling with remote fallback.
- **Dependencies:** `syscall` signals; helper images (`CITEST_IMAGE`); harness helpers (`RunTopContainer`, running count checks).
- **Integration role:** Confirms CLI semantics and process/signal handling during interactive attach.
- **Risks:** Timing-based checks (`sleep` then signal) can flake under load; output matching depends on periodic echo loop.
- **Study notes:** Explicitly captures remote-mode difference where `-l` is not used.

## `sources/virtualization-containers/podman/test/e2e/build_test.go`
- **Purpose:** Broad regression suite for `podman build`, spanning cache, contexts, secrets, ignore files, metadata, output, arch/os/isolation, sbom, and remote edge cases.
- **Important symbols/config:** Flags such as `--pull-*`, `--squash*`, `--http-proxy`, `--timestamp`, `--device`, `--build-context`, `--metadata-file`, `--output`, `--sbom-*`; remote-only and serial test markers.
- **Dependencies:** Buildah `define.Version`; gexec for external commands; many fixture Dockerfiles under `build/`; remote service restart helpers.
- **Integration role:** Core end-to-end validation of Podman’s build frontend and buildah-backed behavior, including compatibility and security-related edge cases.
- **Risks:** Very high external dependency surface (network URLs, GitHub repo/archive availability, host devices like `/dev/fuse`, environment, remote daemon state); potential flakiness from long-running and stateful cache tests.
- **Study notes:** Contains strong regression tests tied to specific issues (secrets leakage, ignore-file symlink safety, cache prune/reset correctness).

## `sources/virtualization-containers/podman/test/e2e/buildx_inspect_test.go`
- **Purpose:** Checks `podman buildx inspect` output consistency and platform reporting.
- **Important symbols/config:** Compares plain inspect vs `--bootstrap`; parses `info` JSON `.Host.EmulatedArchitectures`; validates native `OS/Arch` is listed.
- **Dependencies:** `encoding/json`, `regexp`, `strings`; Podman `info` formatting output.
- **Integration role:** Ensures buildx frontend reflects builder platform capabilities correctly.
- **Risks:** Regex-output coupling to human-readable format sections (`Platforms:`).
- **Study notes:** Simple but high-signal parity test for bootstrap side effects.

## `sources/virtualization-containers/podman/test/e2e/checkpoint_image_test.go`
- **Purpose:** Validates checkpoint-to-image workflow (`container checkpoint --create-image`) and restore from that image.
- **Important symbols/config:** CRIU/runtime capability gating in `BeforeEach`; checkpoint image annotations (`io.podman.annotations.checkpoint.*`); restore by image and multiple restores.
- **Dependencies:** CRIU package checks; OCI runtime availability (`checkpoint --help`); random names; container status helpers.
- **Integration role:** Covers image-based checkpoint portability path, separate from file-export migration flow.
- **Risks:** Requires privileged/non-rootless environment and compatible runtime+CRIU; runtime-specific annotation assertions can vary.
- **Study notes:** Includes `podman run <checkpoint-image>` restore path, not just explicit `container restore`.

## `sources/virtualization-containers/podman/test/e2e/checkpoint_test.go`
- **Purpose:** Comprehensive checkpoint/restore matrix: by id/name/all, export/import, rootfs/volumes, TCP/file-lock nuances, runtime consistency, stats, ports, and pre-checkpoint workflows.
- **Important symbols/config:** Network-scoped helper `getRunString`; CRIU/runc gating; flags `--tcp-established`, `--tcp-close`, `--ignore-rootfs`, `--ignore-static-ip`, `--file-locks`, `--print-stats`, `--compress`, `--import-previous`, `--runtime`.
- **Dependencies:** CRIU stats/entities packages; random port util; network/socket operations; tar extraction via `SystemExec`.
- **Integration role:** Primary behavioral safety net for Podman’s checkpoint/restore subsystem and migration semantics.
- **Risks:** High flake potential from network timing, runtime/CRIU version variance, containerized CI constraints, and many exact stderr expectations; several tests skip known unstable areas.
- **Study notes:** Good source for runtime-compatibility rules and restore constraints (`--publish` limitations, named volume restore conflicts, runtime mismatch failure).

## `sources/virtualization-containers/podman/test/e2e/cleanup_test.go`
- **Purpose:** Tests `podman container cleanup` command behavior across id/name/latest/all and running/paused states.
- **Important symbols/config:** Remote mode skipped; `cleanup` is expected NOP for running/paused containers.
- **Dependencies:** Standard e2e harness and ALPINE fixtures.
- **Integration role:** Validates post-exit cleanup command ergonomics and non-destructive behavior for active containers.
- **Risks:** Minor state-coupling risk if prior tests leave containers unexpectedly.
- **Study notes:** Explicitly verifies paused container must be unpaused later to avoid teardown failures.

## `sources/virtualization-containers/podman/test/e2e/commit_test.go`
- **Purpose:** Exercises `podman commit`/`podman container commit` semantics, metadata mutation, config injection, squash, volume handling, secrets handling, and exposed ports propagation.
- **Important symbols/config:** Flags `--change`, `--config`, `--author`, `--message`, `--pause=false`, `--include-volumes`, `--iidfile`, `--quiet`; checks dockerfile-like change parsing including JSON entrypoint/CMD forms.
- **Dependencies:** Ginkgo/gexec; temp-file creation; image/container inspect JSON parsing.
- **Integration role:** Ensures container-to-image conversion preserves intended config while preventing sensitive runtime mounts/secrets from leaking.
- **Risks:** Assertions depend on exact stderr copy-progress text; volume include behavior differs in remote mode (explicitly skipped); stateful reuse of image names can interact with dirty stores.
- **Study notes:** Security-relevant checks confirm secret file/env mounts are not persisted into committed images.

