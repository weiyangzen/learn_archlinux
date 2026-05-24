# Research: sources/virtualization-containers/buildah/tests/conformance/selinux_unsupported_test.go

Source group: `group-027458-d7215c47b402`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/tests/conformance/README.md`

- **Purpose**
  - Operator guide for running Buildah-vs-Docker conformance tests.
  - Defines what “conformance” means here: build equivalent images with both builders, then compare outputs.

- **Important config/symbols**
  - Requires Docker engine available and running, with API/features compatible with Docker >= 19.03.
  - Documents pre-pull base images and one helper binary build (`make tests/conformance/testdata/mount-targets/true`).
  - Key test flags:
    - `-compare-layers` for instruction-by-instruction comparison.
    - `-run` for test filtering.
    - Build tags from `./btrfs_installed_tag.sh`.

- **Dependencies**
  - External daemon dependency: Docker service.
  - Go test runner + Buildah test tree conventions.

- **Integration role**
  - Entry point for contributors/CI maintainers to run this suite consistently.

- **Risks**
  - Drift in base image tags/digests can cause flaky failures.
  - Docker daemon version/API mismatch can silently change behavior vs expected baseline.
  - Rootless environments need `buildah unshare`/`podman unshare`; otherwise false negatives.

- **Study notes**
  - Treat this README as the operational contract; `conformance_test.go` implements the actual compare logic.

---

## FILE: `sources/virtualization-containers/buildah/tests/conformance/conformance_test.go`

- **Purpose**
  - Core conformance harness comparing Buildah, Docker, and optionally OpenShift `imagebuilder` outputs.
  - Verifies:
    - Config parity (Docker-format and OCI-converted config JSON).
    - Filesystem parity after replaying image layers.

- **Important symbols/configuration**
  - **Global skip lists**:
    - `originalSkip`, `ociSkip`, `fsSkip` define tolerated differences (timestamps, history, diff IDs, etc.).
  - **Execution flags (`TestMain`)**:
    - `-compare-layers`, `-compare-imagebuilder`, `-testdata`, output dirs, log level.
  - **Main flow**:
    - `TestConformance` iterates `internalTestCases`.
    - `testConformanceInternal` prepares temp context/storage, probes xattr support, chooses builder mode variants.
    - `testConformanceInternalBuild` executes builds, saves reports, then compares.
  - **Build backends**:
    - `buildUsingDocker`, `buildUsingBuildah`, `buildUsingImagebuilder`.
    - Docker API version pinned to `1.51` for predictable feature negotiation.
  - **Comparison/reporting pipeline**:
    - `saveReport` stores Dockerfile/log/manifest/config/fs summary.
    - `summarizeLayer` + `applyLayerToFSTree` normalize layers into comparable filesystem tree.
    - `compareJSON`, `configCompareResult`, `fsCompareResult` produce diff diagnostics.
  - **Test matrix (`internalTestCases`)**
    - Very broad coverage: COPY/ADD semantics, `.dockerignore`, ownership/permissions, xattrs, BuildKit-only features (`--exclude`, `--parents`, heredoc, mounts), ARG/ENV precedence, scratch compat toggles.

- **Dependencies**
  - Build/runtime libs: `go.podman.io/buildah`, `go.podman.io/image`, `go.podman.io/storage`.
  - Docker client libs: `github.com/fsouza/go-dockerclient`, `github.com/moby/moby/client`.
  - Parsing/build helpers: `github.com/openshift/imagebuilder`.
  - Assertions/logging: `testify`, `logrus`.
  - Heavy reliance on live Docker daemon and local storage driver capabilities.

- **Integration role**
  - Serves as parity gate for Buildah behavior against Docker semantics.
  - Captures regressions and compatibility tradeoffs (`Compat*` flags) as explicit test dimensions.
  - Generates artifacts useful for debugging toolchain differences.

- **Risks**
  - **Potential bug in `TestCommit` derived path**: second commit appears to call `builder.Commit(...)` instead of `derivedBuilder.Commit(...)`, which may commit wrong container state for derived tests.
  - Xattr tests are environment-sensitive; selective skips can mask portability issues.
  - `compareJSON` mutates its second map (`delete(b,k)`), so reuse of same map object across comparisons would be unsafe (currently mostly avoided by re-reading or one-shot usage).
  - Test determinism depends on remote image availability and Docker daemon behavior/version.
  - Large matrix + external daemon makes failures expensive to triage without saved artifacts.

- **Study notes**
  - For understanding failures, start from saved report dirs (`Dockerfile`, `build.log`, `manifest.json`, `config.json`, `oci-config.json`, `fs.json`).
  - `fsSkip`/compat toggles are key to distinguishing intended divergence from regressions.
  - BuildKit-vs-classic Docker behavior is explicitly modeled; many cases should be interpreted in that context.

---

## FILE: `sources/virtualization-containers/buildah/tests/conformance/selinux_linux_test.go`

- **Purpose**
  - Linux-specific helper for transient mount labeling in tests.

- **Important symbols/configuration**
  - `selinuxMountFlag()` returns `":Z"` when SELinux is enabled (`selinux.GetEnabled()`), else empty string.

- **Dependencies**
  - `github.com/opencontainers/selinux/go-selinux`.

- **Integration role**
  - Used by test cases that mount host paths into build contexts so labels are valid on SELinux-enabled systems.

- **Risks**
  - If SELinux state is misdetected, mount tests may fail due to label/permission issues.

- **Study notes**
  - Tiny but important portability shim for Linux host security model.

---

## FILE: `sources/virtualization-containers/buildah/tests/conformance/selinux_unsupported_test.go`

- **Purpose**
  - Non-Linux fallback implementation of `selinuxMountFlag()`.

- **Important symbols/configuration**
  - Build tag: `//go:build !linux`.
  - Always returns empty string.

- **Dependencies**
  - None beyond Go build tags.

- **Integration role**
  - Keeps conformance package buildable/runnable on non-Linux targets without SELinux linkage.

- **Risks**
  - Non-Linux behavior may diverge for mount-related tests; this file intentionally disables SELinux-specific labeling logic.

- **Study notes**
  - Together with the Linux file, this is a clean platform split avoiding conditional logic spread in core test code.

