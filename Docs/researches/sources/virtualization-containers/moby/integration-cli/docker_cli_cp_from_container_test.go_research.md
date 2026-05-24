# Research: sources/virtualization-containers/moby/integration-cli/docker_cli_cp_from_container_test.go

Source group: `group-032692-9d69c277a161`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_build_test.go`

- **Purpose**
  - Massive integration suite for `docker build` behavior in the **classic builder** path.
  - Validates Dockerfile parsing, instruction semantics, context handling, cache invalidation/hits, platform differences (Linux/Windows), security boundaries, multi-stage behavior, build args, events, and CLI flags.

- **Important symbols / configuration**
  - `DockerCLIBuildSuite` with `SetUpTest` forcing `DOCKER_BUILDKIT=0` (classic builder coverage).
  - `testRequires(...)` gates almost every OS/runtime-sensitive scenario.
  - Core helpers used repeatedly: `cli.BuildCmd`, `cli.DockerCmd`, `inspectField*`, `fakecontext`, `fakestorage`, `fakegit`, `getIDByName`.
  - Local utility: `compareDirectoryEntries` checks daemon temp-dir cleanup consistency.
  - Shared sub-helper: `testContextTar` tests tarred stdin contexts across compression modes.

- **Dependencies**
  - Internal test harness: `integration-cli/cli`, `integration-cli/cli/build`, `internal/testutil/*`.
  - Dockerfile command list from BuildKit parser package (`frontend/dockerfile/command`) for “missing args” coverage.
  - External assertion/runtime libs: `gotest.tools/*`, digest, archive/compression modules.

- **Integration role**
  - Acts as long-lived regression net for classic-builder compatibility guarantees.
  - Encodes many historical bugfixes (via issue references) as executable contract tests.
  - Cross-cuts builder/parser/cache/image-config/event subsystems and registry/network interactions.

- **Risks / fragility**
  - Very high flake risk: timing (`sleep`, async container states), event ordering, output-string matching, network/registry availability.
  - Many tests assert exact CLI output text and step logs; brittle against UX/message changes.
  - Platform divergence is extensive; behavior branches can hide regressions on less-tested paths.
  - Contains multiple `FIXME` and skipped tests tied to classic builder deprecation and migration debt.

- **Study notes**
  - Best read by theme: env expansion, ADD/COPY semantics, `.dockerignore`, cache, multi-stage, ARG/SHELL, events/security.
  - Strong signal areas: symlink breakout defenses, inaccessible context pre-checks, digest/history leakage for build-args.
  - Migration pressure is explicit: many tests should move to `docker/cli` e2e or unit-level parser coverage.

---

## FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_build_unix_test.go`

- **Purpose**
  - Unix-only build integration extensions for resource constraints, ownership, and client-disconnect cancellation behavior.

- **Important symbols / configuration**
  - Build tag: `//go:build !windows`.
  - `TestBuildResourceConstraintsAreUsed`: verifies build-time `HostConfig` limits (`--memory`, `--cpu-*`, `--ulimit`) are applied to build containers but not leaked into final runtime containers.
  - `TestBuildCancellationKillsSleep`: validates server-side build cancellation when client process dies, via event observation and `die` event.
  - `isKilled(err)` helper normalizes process-killed detection from `exec.ExitError`/`syscall.WaitStatus`.

- **Dependencies**
  - Docker API type `container.Ulimit` for decoding inspect payload.
  - External process control (`os/exec`) and event-observer helpers from suite context.
  - Same CLI build harness (`cli`, `build`, `fakecontext`).

- **Integration role**
  - Bridges CLI flags to daemon runtime config behavior and checks lifecycle correctness under abrupt client termination.
  - Captures Linux-specific guarantees not representable in generic build tests.

- **Risks / fragility**
  - Cancellation test is explicitly “hairy”: race-prone event timing and output parsing (`Running in <id>`).
  - Depends on classic-builder/event plumbing (`TODO(buildkit)` callout).
  - Requires host capabilities (`cpuCfsQuota`) and deterministic event delivery.

- **Study notes**
  - If debugging resource leak reports, start with `TestBuildResourceConstraintsAreUsed`.
  - If debugging stuck/cancelled builds, inspect `TestBuildCancellationKillsSleep` assumptions before daemon logic.

---

## FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_by_digest_test.go`

- **Purpose**
  - Validates image reference workflows by digest (`name@sha256:...`) across pull/run/build/tag/list/inspect/delete and failure modes.

- **Important symbols / configuration**
  - Constants: `remoteRepoName`, `repoName` (private registry scoped).
  - Helpers:
    - `setupImage` / `setupImageWithTag`: creates/pushes test image and parses pushed digest.
    - `pushDigestRegex`, `digestRegex`: parse CLI output digest lines.
  - Security-focused tests mutate registry blobs (`TempMoveBlobData`, `WriteBlobContents`) to ensure digest verification catches tampering.

- **Dependencies**
  - Registry-backed suite context (`DockerRegistrySuite`) and registry test helper object (`s.reg`).
  - `ocispec.Manifest` + digest libraries for manifest/layer manipulation.
  - `api/types/image` for inspect JSON checks.

- **Integration role**
  - Enforces content-addressability semantics and digest trust chain behavior.
  - Covers UX/behavior coupling for digest display (`images --digests`) and ancestor filtering.

- **Risks / fragility**
  - Heavy dependence on private registry harness and storage driver specifics.
  - Snapshotter-vs-graphdriver behavior diverges; multiple conditional assertions/skip branches.
  - Regex/output matching on human-readable CLI text can break on formatting changes.

- **Study notes**
  - Two high-value security regressions: altered manifest and altered layer pull-failure paths.
  - Digest/tag deletion tests are key for understanding reference bookkeeping semantics.

---

## FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_commit_test.go`

- **Purpose**
  - Integration coverage for `docker commit`: lifecycle correctness, filesystem fidelity, option-driven config mutation.

- **Important symbols / configuration**
  - `DockerCLICommitSuite` with shared teardown/timeout hooks.
  - Behavioral tests:
    - Commit finished/running/paused containers.
    - `-p=false` no-pause flow.
    - Preserve hardlinks/TTY usability/bind-mount scenarios.
    - `--change` instruction injection (`ENV`, `LABEL`, `CMD`, `WORKDIR`, `ENTRYPOINT`, `USER`, `VOLUME`, `ONBUILD`) and label override behavior.

- **Dependencies**
  - `cli.DockerCmd`, `inspectField`, standard assertion libs.
  - Platform helpers (`testRequires`, runtime checks, path-prefix helper).

- **Integration role**
  - Confirms commit produces runnable images and correct config deltas without mutating source container metadata unexpectedly.
  - Serves as regression tests for commit-time Dockerfile-like changes.

- **Risks / fragility**
  - Some platform/runtime combinations already marked broken/skipped.
  - Assertions rely on exact string forms and env ordering differences across OSes.
  - Hardlink/inode checks are Linux-specific and filesystem-sensitive.

- **Study notes**
  - `TestCommitChange` is the densest spec of commit mutation semantics.
  - `TestCommitChangeLabels` explicitly verifies image-label changes do not back-propagate to container config.

---

## FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_cp_from_container_test.go`

- **Purpose**
  - Exhaustive matrix tests for `docker cp` **from container to host**, especially path-shape semantics and symlink destination behavior.

- **Important symbols / configuration**
  - Uses `DockerCLICpSuite` helpers: `makeTestContainer`, `runDockerCp`, path constructors, and content/symlink assertions.
  - Explicit A–J case matrix for combinations of:
    - source file vs dir vs dir-contents-only,
    - destination exists/doesn’t,
    - destination file vs dir,
    - trailing separator behavior.
  - Dedicated symlink-target preservation test (`TestCpFromSymlinkDestination`).

- **Dependencies**
  - Local cp test helper utilities (not shown here) and filesystem ops.
  - Linux-only gating for path/symlink consistency.

- **Integration role**
  - Black-box validates CLI `docker cp` behavior against archive-package copy rules and error contracts.
  - Prevents regressions in nuanced destination resolution logic.

- **Risks / fragility**
  - Error-type assertions (`isCpDirNotExist`, `isCpCannotCopyDir`) depend on stable error mapping/wrapping.
  - Symlink and trailing-separator semantics can differ across platforms/filesystems; tests are Linux-gated.

- **Study notes**
  - The A–J grid is a compact behavioral spec for copy semantics; useful baseline when changing copy/archive internals.
  - Symlink-target tests are critical for safety: copy should follow target for data writes without replacing link nodes.

