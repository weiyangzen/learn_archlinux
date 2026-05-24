# Research: sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/imagebuilder.spec

Source group: `group-035436-1aebc2f45ed1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/.gitignore`
- **Purpose:** Ignores the built `imagebuilder` binary at repo root.
- **Important config/symbols:** Single rule `/imagebuilder`.
- **Dependencies:** Tied to `Makefile build` output path (`go build ./cmd/imagebuilder` writes `./imagebuilder` by default).
- **Integration role:** Keeps generated local binary out of version control in vendored source snapshots.
- **Risks:** If build output path changes, ignore rule may become stale.
- **Study notes:** Very minimal hygiene file; confirms expected local build artifact name.

## `sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/.travis.yml`
- **Purpose:** Legacy CI definition for cross-arch Linux validation with Docker-backed tests.
- **Important config/symbols:** `os: linux`, `arch: amd64/arm64`, `dist: noble`, `go: "1.25.5"`, `DOCKER_API_VERSION=1.44`, pre-pull of many base images.
- **Dependencies:** Travis CI runtime, Docker service, external registries (`mirror.gcr.io`, `public.ecr.aws`, Fedora registry), `make` targets.
- **Integration role:** Exercises `make build`, `make test`, and long conformance tests in `./dockerclient`.
- **Risks:** Heavy network/image dependency; registry availability and tag drift can break CI; long conformance runtime.
- **Study notes:** `chmod -R go-w ./dockerclient/testdata` suggests tests assert read-only fixtures.

## `sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/LICENSE`
- **Purpose:** Apache 2.0 licensing terms and copyright notices.
- **Important config/symbols:** Standard Apache-2.0 grant, patent clause, redistribution conditions, disclaimer; copyrights Docker (2013-2016) and OpenShift.
- **Dependencies:** Governs legal use/distribution of this vendored code.
- **Integration role:** Enables Podman to vendor and redistribute under compliant terms.
- **Risks:** Downstream modifications must preserve notices and license obligations.
- **Study notes:** Check for NOTICE requirements when packaging derivative distributions.

## `sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/Makefile`
- **Purpose:** Local developer and CI task entrypoints.
- **Important config/symbols:** Targets `build`, `test`, `test-conformance`, `vendor`; module commands with `GO111MODULE=on`.
- **Dependencies:** Go toolchain, `./cmd/imagebuilder`, test suites (including `./dockerclient` with `conformance` tag).
- **Integration role:** Canonical commands referenced by CI (`.travis.yml`) and maintainers.
- **Risks:** `vendor` mutates dependency tree and can cause churn if run with different Go versions.
- **Study notes:** Conformance timeout differs between Makefile (`45m`) and README example (`30m`).

## `sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/OWNERS`
- **Purpose:** OpenShift-style code ownership metadata.
- **Important config/symbols:** `approvers` list of maintainers.
- **Dependencies:** Used by OpenShift/Kubernetes-style review automation, not runtime.
- **Integration role:** Signals governance/approval responsibility upstream.
- **Risks:** Stale owner list can slow reviews or misroute responsibility.
- **Study notes:** Useful for tracing upstream maintenance contacts.

## `sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/README.md`
- **Purpose:** Project intent, usage, API example, and conformance test instructions.
- **Important config/symbols:** Claims Dockerfile->OCI/Docker-compatible image build without invoking `docker build`/`buildah bud`; supports mounts/secrets, multi-Dockerfile (`-f`), Podman pull via `docker-daemon:` transport.
- **Dependencies:** Go install path, Docker daemon storage model, optional Podman import flow.
- **Integration role:** Defines expected behavior and user-facing constraints that code in `builder.go`/`dispatchers.go` implements.
- **Risks:** Stated “99.9% compatible” indicates known edge-case divergence from Docker; docs may lag implementation.
- **Study notes:** Conformance recipe enumerates baseline images and API version assumptions, useful for reproducing behavior regressions.

## `sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/builder.go`
- **Purpose:** Core state machine and execution orchestration for parsed Dockerfile steps.
- **Important symbols/configuration:** `Builder`, `Stage/Stages`, `Executor` interface, `Run/Copy/File` structs, `evaluateTable` dispatch wiring, `ParseDockerignore`, `From`/`FromImage`, `Run()` execution pipeline, ARG scoping (`HeadingArgs`, `GlobalAllowedArgs`, `AllowedArgs`).
- **Dependencies:** `fsouza/go-dockerclient` config/image types; OpenShift Dockerfile parser/command packages; BuildKit parser heredoc type.
- **Integration role:** Bridges syntax resolution (`evaluator.go`) and command handlers (`dispatchers.go`) with concrete executor backends (real client, log/noop).
- **Risks:** Complex ARG inheritance across multi-stage builds; stage lookup by name/index can be error-prone; ONBUILD injection modifies AST dynamically; volume preservation semantics depend on executor correctness.
- **Study notes:** `extractHeadingArgsFromNode` mutates AST by removing leading ARGs; `Run()` drains `Pending*` queues per step; `VolumeSet` normalizes overlapping paths.

## `sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/constants.go`
- **Purpose:** Shared constants for base-image and default PATH behavior.
- **Important symbols/configuration:** `NoBaseImageSpecifier = "scratch"`, `defaultPathEnv`.
- **Dependencies:** Used in `dispatchers.go` (`FROM scratch` logic) and `builder.go` (`FromImage` PATH injection).
- **Integration role:** Centralizes Docker-compatible defaults.
- **Risks:** PATH default is Unix-centric; Windows handling intentionally diverges elsewhere.
- **Study notes:** Small but behaviorally important for empty-env base images.

## `sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/dispatchers.go`
- **Purpose:** Implements per-instruction Dockerfile semantics (`ENV`, `FROM`, `RUN`, `COPY`, etc.).
- **Important symbols/configuration:** `builtinArgDefaults` for `TARGET*`/`BUILD*`; strict flag validation for `ADD/COPY/RUN/FROM/HEALTHCHECK`; heredoc processing (`processHereDocs`); `arg()` policy disallowing redefinition of `TARGETPLATFORM`/`BUILDPLATFORM`.
- **Dependencies:** `go-dockerclient` run config types, BuildKit command/parser/shell packages, `containerd/platforms`, `containerd/errdefs`, internal signal validation.
- **Integration role:** Mutation layer for `Builder` state and pending operations consumed by `Builder.Run()`.
- **Risks:** Parser/flag compatibility drift versus newer Dockerfile syntax; platform-specific behavior splits (Windows shell/process rules); unsupported flags return hard errors.
- **Study notes:** `FROM --after` and `Builder.After` are recorded but delegated to caller for dependency handling.

## `sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/doc.go`
- **Purpose:** Package-level summary.
- **Important symbols/configuration:** Declares goal: build without per-instruction layers, single-layer style; TODO notes incomplete Windows support.
- **Dependencies:** Documentation only.
- **Integration role:** High-level design contract for the package.
- **Risks:** May over-simplify current behavior if code evolved.
- **Study notes:** Confirms architectural difference from classic Docker layer-by-layer builder.

## `sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/evaluator.go`
- **Purpose:** Converts parsed AST nodes into executable `Step` objects with env interpolation and metadata.
- **Important symbols/configuration:** `Step` struct; `replaceEnvAllowed`; `allowWordExpansion`; `Resolve()` ONBUILD special-case and flag/arg extraction.
- **Dependencies:** OpenShift parser AST model; BuildKit heredoc types; `ProcessWord/ProcessWords` from shell parser.
- **Integration role:** Pre-dispatch normalization layer before `Builder.Run()` hits `evaluateTable`.
- **Risks:** Env replacement only for allowlisted instructions; word-splitting behavior differences can surprise users (`EXPOSE $foo` vs quoted forms).
- **Study notes:** `platformSupports()` check happens during resolve, not during instruction execution.

## `sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/imagebuilder.spec`
- **Purpose:** RPM spec for packaging `imagebuilder` binary.
- **Important symbols/configuration:** `%global golang_version 1.19`, GOPATH-based build layout, `go install ./cmd/imagebuilder`, installs to `%{_bindir}/imagebuilder`.
- **Dependencies:** RPM build macros/tooling, Go compiler, source tarball from upstream import path.
- **Integration role:** Distribution packaging path for RPM ecosystems.
- **Risks:** GOPATH-era packaging may lag modern module workflows; pinned Go baseline may diverge from upstream CI/runtime expectations.
- **Study notes:** Includes license/doc installation and placeholder changelog; bundled dependency macro hook present.

## `sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/internals.go`
- **Purpose:** Internal helper utilities for path/env handling, platform checks, and duration parsing.
- **Important symbols/configuration:** `platformSupports`, `makeAbsolute`, `mergeEnv`, `parseOptInterval`, `handleJSONArgs`.
- **Dependencies:** Standard library only.
- **Integration role:** Shared primitives used across resolver and dispatchers to keep behavior consistent.
- **Risks:** `mergeEnv` dedupes by first-seen key index with override replacement; malformed env entries without `=` still pass through logic paths.
- **Study notes:** `platformSupports` currently blocks several instructions only on Windows and is explicitly “short-term”.

## `sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/shell_parser.go`
- **Purpose:** Shell-like variable expansion and tokenization engine for Dockerfile argument processing.
- **Important symbols/configuration:** `ProcessWord`, `ProcessWords`, `processDollar` supporting `${var}`, `${var:+...}`, `${var:-...}`, `${var:?...}`, prefix/suffix strip (`#`,`%`), and substitution (`/` forms).
- **Dependencies:** Standard library (`text/scanner`, `path.Match`, unicode helpers).
- **Integration role:** Core interpolation behavior used by evaluator/dispatchers for ARG/ENV expansion and flag processing.
- **Risks:** Bash-approximation is partial by design; unsupported substitution modifiers error out; pattern matching semantics depend on `path.Match` quirks.
- **Study notes:** Quoting/escaping behavior is carefully differentiated between single quotes, double quotes, and bare words, affecting post-expansion splitting.

