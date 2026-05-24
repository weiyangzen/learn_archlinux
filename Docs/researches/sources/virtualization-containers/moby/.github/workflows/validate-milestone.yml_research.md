# Research: sources/virtualization-containers/moby/.github/workflows/validate-milestone.yml

Source group: `group-032307-e51d5b6089db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/.github/workflows/.dco.yml`
- **Purpose:** Reusable workflow that enforces DCO/signoff validation via `hack/validate/dco`.
- **Important symbols/configuration:** `on: workflow_call`; `ALPINE_VERSION=3.22`; computes `VALIDATE_BRANCH` from PR base ref or branch ref; full git history checkout (`fetch-depth: 0`).
- **Dependencies:** `actions/checkout`, `actions/github-script`; Docker runner; Alpine container installs `bash git openssh-client`.
- **Integration role:** Baseline gate reused by many top-level workflows (`ci`, `test`, `arm64`, `vm`, `windows-*`, etc.).
- **Risks:** Depends on Docker availability on runner; `Dump context` may expose noisy metadata in logs; branch detection logic is JS-based and must stay aligned with GitHub event payloads.
- **Study notes:** Good example of centralizing policy checks; branch/ref resolution is key for correct DCO diff scope.

## FILE: `sources/virtualization-containers/moby/.github/workflows/.test-unit.yml`
- **Purpose:** Reusable Linux unit-test workflow with two modes (default and `firewalld`) plus report summarization.
- **Important symbols/configuration:** Go/tool versions (`GO_VERSION`, `TESTSTAT_VERSION`); matrix `mode`; `continue-on-error` relaxed outside PRs; uses GHA cache scope variants via `CACHE_DEV_SCOPE`.
- **Dependencies:** Local `setup-runner` action; `docker/setup-buildx-action`; `docker/bake-action`; Codecov; artifact upload/download; `teststat`.
- **Integration role:** Called by top-level `test.yml` to run unit suite consistently and publish machine-readable test artifacts.
- **Risks:** Long timeout (120m) and multiple external actions; cache scope mismatch can cause stale/ineffective caches; Codecov upload behavior varies by secret availability.
- **Study notes:** Report packing pattern (`find ... | tar`) and separate `unit-report` job are reused across other workflows.

## FILE: `sources/virtualization-containers/moby/.github/workflows/.test.yml`
- **Purpose:** Reusable Linux integration pipeline covering docker-py, flaky integration, integration matrix, and integration-cli matrix.
- **Important symbols/configuration:** Input `storage` (`graphdriver`/`snapshotter`) drives env (`DOCKER_GRAPHDRIVER`, firewall modes); dynamic matrix generation via `github-script` and `gotestlist`; tracing collection (`otelcol`).
- **Dependencies:** Local actions `setup-runner`, `setup-tracing`; Buildx/Bake/QEMU; Codecov; `teststat`; `gotestlist`.
- **Integration role:** Core heavy CI executor for top-level `test.yml`, handling most Linux integration signal and coverage artifacts.
- **Risks:** High complexity and many matrix branches increase flake/debug cost; dynamic matrix script correctness is critical; artifact naming/hash logic must remain stable for report jobs.
- **Study notes:** Useful reference for selective test slicing (`TESTFLAGS -test.run`) and mode-specific env wiring (`rootless`, `systemd`, `firewalld`, `nftables`).

## FILE: `sources/virtualization-containers/moby/.github/workflows/.vm.yml`
- **Purpose:** Reusable VM-based integration testing (via Lima guest) for scenarios not well covered on host runners.
- **Important symbols/configuration:** Inputs `template` and optional `integration_dir`; matrix includes default and `rootless`; explicit guest kernel module loading and dockerd install in VM.
- **Dependencies:** `lima-vm/lima-actions/setup`, `actions/cache`, `teststat`, artifact tooling.
- **Integration role:** Backing workflow called by `vm.yml` to validate cgroup/kernel-specific behavior in EL8-like environments.
- **Risks:** Heavy dependence on guest OS quirks (AlmaLinux kernel branches, fuse-overlayfs fallback); manual provisioning steps can drift; VM startup/install failures can be flaky.
- **Study notes:** Captures important compatibility workarounds (`DOCKER_IGNORE_BR_NETFILTER_ERROR`, rootless graphdriver fallback).

## FILE: `sources/virtualization-containers/moby/.github/workflows/.windows.yml`
- **Purpose:** Reusable Windows CI workflow: build binaries, run unit tests, run integration/integration-cli matrix across runtime/storage combinations.
- **Important symbols/configuration:** Inputs `os`, `storage`, `send_coverage`; Windows base tags (`ltsc2022`/`ltsc2025`); matrix excludes `snapshotter+builtin`; service-based dockerd startup with runtime flags.
- **Dependencies:** Windows Docker daemon/service controls, PowerShell scripts, `gotestlist`, Codecov, artifact/report jobs.
- **Integration role:** Central Windows test harness called by `windows-2022.yml` and `windows-2025.yml`.
- **Risks:** Most operationally complex workflow; service registry/env propagation and daemon replacement are brittle; long jobs and many retries indicate potential runner instability.
- **Study notes:** Strong source for Windows-specific daemon lifecycle handling and telemetry setup parity with Linux.

## FILE: `sources/virtualization-containers/moby/.github/workflows/arm64.yml`
- **Purpose:** Top-level ARM64 workflow for build, unit, and integration testing on native ARM runners.
- **Important symbols/configuration:** Runs on `ubuntu-24.04-arm`; gates with reusable `.dco`; dev cache scope `dev-arm64`; validates artifacts for `binary` and `dynbinary`.
- **Dependencies:** Reuses local setup actions and standard Buildx/Bake/QEMU/Codecov/teststat chain.
- **Integration role:** Architecture-specific quality gate complementing x86 Linux CI.
- **Risks:** ARM runner availability/perf can impact queue times; cross-arch test behavior may differ subtly from primary CI lanes.
- **Study notes:** Mirrors Linux test pattern closely, so diffs vs `test.yml` highlight ARM-specific adjustments only.

## FILE: `sources/virtualization-containers/moby/.github/workflows/bin-image.yml`
- **Purpose:** Builds and optionally pushes `moby/moby-bin` container images with semver/tag metadata.
- **Important symbols/configuration:** Uses external reusable workflow `docker/github-builder/.../bake.yml`; rich `meta-tags` strategy for branches/PR/`docker-v*` tags; OIDC permission for attestations.
- **Dependencies:** External workflow version-pinned by SHA; Docker Hub credentials (`DOCKERHUB_MOBYBIN_*`).
- **Integration role:** Release/distribution pipeline for packaged binary image outputs.
- **Risks:** External workflow dependency and secret-managed push path are critical points; tag rules must remain aligned with release conventions.
- **Study notes:** Good example of separating build orchestration into centrally maintained Docker org workflow.

## FILE: `sources/virtualization-containers/moby/.github/workflows/buildkit.yml`
- **Purpose:** Validates Moby/BuildKit interoperability by building Moby binaries and running BuildKit integration tests on Linux and Windows.
- **Important symbols/configuration:** Resolves BuildKit ref dynamically (`hack/buildkit-ref`); matrix over workers/packages; disables specific features via `BUILDKIT_TEST_DISABLE_FEATURES`.
- **Dependencies:** Buildx/Bake/QEMU; `crazy-max/ghaction-github-runtime`; artifact handoff from `build-linux`; Windows build/test toolchain.
- **Integration role:** Cross-repo contract test ensuring engine changes do not break BuildKit behavior.
- **Risks:** Multi-repo checkout/ref logic can break if script/output changes; broad matrix is expensive; windows branch adds additional operational risk.
- **Study notes:** Key file for understanding BuildKit compatibility policy and test selection boundaries.

## FILE: `sources/virtualization-containers/moby/.github/workflows/ci.yml`
- **Purpose:** General CI for build artifacts, cross builds, vulnerability scan, and dind image build.
- **Important symbols/configuration:** Includes `validate-dco`, `build`, dynamic `binary-cross` matrix, `govulncheck` with SARIF upload, and `build-dind`.
- **Dependencies:** Buildx/Bake; `docker/bake-action/subaction/matrix`; CodeQL SARIF uploader for vuln results.
- **Integration role:** Broad non-test CI lane focusing on build integrity and security scanning.
- **Risks:** `govulncheck` SARIF upload only on non-PR in canonical repo may hide PR-only findings from UI; cross build matrix relies on bake target metadata.
- **Study notes:** Distinct from `test.yml`; this is build/security-centric rather than integration/unit-heavy.

## FILE: `sources/virtualization-containers/moby/.github/workflows/codeql.yml`
- **Purpose:** Scheduled and event-driven CodeQL static analysis for Go code.
- **Important symbols/configuration:** Triggers on push/PR/tags plus weekly cron (`0 9 * * 4`); `fetch-depth: 2`; standard init/autobuild/analyze steps.
- **Dependencies:** `github/codeql-action` suite and Go setup action.
- **Integration role:** Security analysis lane feeding GitHub security events.
- **Risks:** `autobuild` can miss custom build nuances; 10-minute timeout may be tight if project size/tooling changes.
- **Study notes:** Minimal, conventional CodeQL setup; easy place to extend with custom queries if needed.

## FILE: `sources/virtualization-containers/moby/.github/workflows/labeler.yml`
- **Purpose:** Auto-assign PR labels based on path/rules.
- **Important symbols/configuration:** Uses `pull_request_target`; permissions limited to `pull-requests: write`; `sync-labels: false`.
- **Dependencies:** `actions/labeler`.
- **Integration role:** Metadata automation for triage without running PR code.
- **Risks:** `pull_request_target` needs strict non-checkout discipline (currently respected); misconfigured label rules can silently misclassify PRs.
- **Study notes:** Security comment (`zizmor` ignore note) documents rationale for safe trigger use.

## FILE: `sources/virtualization-containers/moby/.github/workflows/test.yml`
- **Purpose:** Main Linux test orchestrator, combining reusable workflows and local validation/smoke jobs.
- **Important symbols/configuration:** Builds/caches dev images for modes (`""`, `systemd`, `firewalld`); calls `.test.yml` for storage matrix and `.test-unit.yml`; dynamic validate script matrix from `hack/validate`.
- **Dependencies:** Reusable local workflows, Buildx/Bake/QEMU, cache action, jq, make targets.
- **Integration role:** Primary CI entrypoint for most functional verification on push/PR.
- **Risks:** Inter-job cache key ties (`dev-image-${{ github.run_id }}`) require same workflow run continuity; many downstream dependencies can cascade failures.
- **Study notes:** Best “map” of Linux CI architecture; shows clear split between build-prep, test execution, validation, and smoke.

## FILE: `sources/virtualization-containers/moby/.github/workflows/validate-milestone.yml`
- **Purpose:** Ensures PR milestone matches `docker.next` value in `releases/versions.yaml`.
- **Important symbols/configuration:** Triggered on PR milestone/body-related events; reads changed files then resolves ref (PR head if versions file changed, else base branch).
- **Dependencies:** `actions/github-script` and GitHub REST API (`pulls.listFiles`, `repos.getContent`).
- **Integration role:** Maintainer policy check to keep release planning metadata consistent.
- **Risks:** Assumes YAML contains parseable `next:` line by simple string search; not a full YAML parse.
- **Study notes:** Explicitly documented as advisory rather than strict security gate.

## FILE: `sources/virtualization-containers/moby/.github/workflows/validate-pr.yml`
- **Purpose:** Policy checks for PR labels, changelog block correctness, and target-branch/title consistency.
- **Important symbols/configuration:** `check-labels` enforces `impact/*` coupled with `area/*` and `kind/*`; `check-changelog` parses fenced block ` ```markdown changelog `; `check-pr-branch` validates title prefix `[branch ...]`.
- **Dependencies:** Shell tooling (`awk`, `sed`, `wc`), GitHub event metadata.
- **Integration role:** Lightweight governance layer improving release-note and backport hygiene.
- **Risks:** String-based parsing can break with unexpected formatting; branch-title policy may require manual exceptions for edge workflows.
- **Study notes:** Useful to understand contributor-facing PR template/label contract.

## FILE: `sources/virtualization-containers/moby/.github/workflows/vm.yml`
- **Purpose:** Top-level VM workflow wrapper that calls reusable `.vm.yml` with selected template/integration scope.
- **Important symbols/configuration:** Current matrix includes Oracle Linux 8 template and restricted integration dirs to cgroup-relevant packages.
- **Dependencies:** `.dco.yml` and `.vm.yml`.
- **Integration role:** Narrow lane targeting cgroup v1/v2 compatibility signal while controlling runtime cost.
- **Risks:** Single-template strategy limits breadth; comments note known AlmaLinux test failures and future migration concerns.
- **Study notes:** Comments explain why EL8 is preserved (cgroup v1 coverage).

## FILE: `sources/virtualization-containers/moby/.github/workflows/windows-2022.yml`
- **Purpose:** Scheduled/manual wrapper invoking reusable Windows workflow for `windows-2022`.
- **Important symbols/configuration:** Daily cron (`0 10 * * *`); storage matrix (`graphdriver`, `snapshotter`); `send_coverage: true`.
- **Dependencies:** `.dco.yml`, `.windows.yml`, Codecov secret.
- **Integration role:** Continuous Windows LTSC 2022 validation lane, including coverage upload.
- **Risks:** Scheduled-only (no push/PR trigger) means regressions may surface later than main CI paths.
- **Study notes:** Distinguishes coverage behavior versus 2025 lane.

## FILE: `sources/virtualization-containers/moby/.github/workflows/windows-2025.yml`
- **Purpose:** Push/PR/manual wrapper invoking reusable Windows workflow for `windows-2025`.
- **Important symbols/configuration:** Same storage matrix; `send_coverage: false`; full push/PR coverage unlike 2022 workflow.
- **Dependencies:** `.dco.yml`, `.windows.yml`.
- **Integration role:** Main Windows next-gen runner validation path in active CI events.
- **Risks:** No Codecov upload from this lane can reduce visibility into 2025-specific coverage deltas.
- **Study notes:** Compare with `windows-2022.yml` to see intentional trigger/coverage policy differences.

## FILE: `sources/virtualization-containers/moby/.github/workflows/zizmor.yml`
- **Purpose:** Runs `zizmor` static analysis on workflow security posture.
- **Important symbols/configuration:** Delegates to external reusable workflow in `crazy-max/.github`; tuned thresholds `min-severity: medium`, `min-confidence: medium`, persona `pedantic`.
- **Dependencies:** External workflow and `security-events: write` permission.
- **Integration role:** Meta-CI guardrail focused on GitHub Actions security anti-patterns.
- **Risks:** External workflow dependency/version pin updates required; threshold tuning affects noise vs detection.
- **Study notes:** Complements CodeQL/govulncheck by targeting workflow-level, not application-code, risks.

