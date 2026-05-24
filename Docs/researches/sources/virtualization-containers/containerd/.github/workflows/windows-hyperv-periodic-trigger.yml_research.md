# Research: sources/virtualization-containers/containerd/.github/workflows/windows-hyperv-periodic-trigger.yml

Source group: `group-028281-01ef056b2df6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/.github/workflows/api-release.yml`
- **Purpose:** Publishes API-only GitHub releases when tags matching `api/v*` are pushed.
- **Important symbols/config:** Trigger `push.tags=api/v*`; `check` job validates signed tag and extracts `stringver`; `release` job creates release named `containerd API <version>` with prerelease detection on `beta`/`rc`.
- **Dependencies:** `actions/checkout`, `actions/upload-artifact`, `actions/download-artifact`, `softprops/action-gh-release`, git tag metadata format.
- **Integration role:** Parallel release lane for API versioning, separate from main binary release workflow.
- **Risks:** Signature check logic is shell-fragile (`git tag -v` output parsing); release-notes extraction assumes stable `git tag -l -n` formatting; downloaded artifact path handling must match `body_path`.
- **Study notes:** Compare behavior and hardening vs `release.yml` (which includes explicit SSH signer file setup and attestation flow).

## FILE: `sources/virtualization-containers/containerd/.github/workflows/buf-breaking.yml`
- **Purpose:** PR-time protobuf API compatibility gate for `api/**/*.proto` and `api/buf.yaml`.
- **Important symbols/config:** `breaking` runs unless PR has label `breaking-api-change`; lint/format/comment disabled.
- **Dependencies:** `bufbuild/buf-action@v1`, Buf version `1.63.0`, PR label metadata.
- **Integration role:** Focused API stability check independent from broader CI.
- **Risks:** Label-based bypass is intentional but can weaken governance; branch scope limited to `main` and `release/**`.
- **Study notes:** Complements `ci.yml` `protos` job (`make check-protos`) by adding compatibility diff checks.

## FILE: `sources/virtualization-containers/containerd/.github/workflows/build-test-images.yml`
- **Purpose:** Manually builds/pushes Windows-related volume test images using an Azure-hosted Windows helper VM.
- **Important symbols/config:** `workflow_dispatch` inputs for target project, Azure image/size/location; dynamic resource group `ctrd-test-image-build-${{ github.run_id }}`; remote Docker TLS over `2376`.
- **Dependencies:** Azure credentials/secrets, `azure/login`, `azure/CLI`, Docker install, repo PowerShell setup scripts, Make targets under `integration/images/*`.
- **Integration role:** Produces multi-arch test image artifacts used by integration suites rather than normal product releases.
- **Risks:** High operational complexity (SSH/SCP, VM reboot timing, TLS setup); plaintext-ish command composition; external infra flakiness/cost; cleanup depends on final `always()` step.
- **Study notes:** Good candidate for refactoring shared Azure/Windows bootstrap logic with `windows-periodic*.yml`.

## FILE: `sources/virtualization-containers/containerd/.github/workflows/ci.yml`
- **Purpose:** Primary PR/merge-queue validation pipeline across linting, build, proto checks, and broad integration coverage.
- **Important symbols/config:** Triggers on `pull_request` and `merge_group`; global `GOTOOLCHAIN=local`; required-jobs aggregator `results`; extensive job matrices (OS, cgroup driver, runtime).
- **Dependencies:** Internal setup scripts (`script/setup/*`), multiple GH actions, Vagrant/libvirt stack, Podman, cri-tools, CNI/runc/seccomp installers.
- **Integration role:** Main quality gate and merge protection backbone for containerd.
- **Risks:** Very large surface area and runtime; many external moving parts (apt repos, Vagrant boxes, cloud images) can introduce flaky non-code failures; conditional exclusions for private repos may hide regressions.
- **Study notes:** The `results` job is key for stable branch protection naming despite matrix churn; Linux/Windows/Vagrant/userns lanes intentionally cover different failure classes.

## FILE: `sources/virtualization-containers/containerd/.github/workflows/codeql.yml`
- **Purpose:** Static security analysis (CodeQL) on pushes/PRs to `main` and release branches.
- **Important symbols/config:** Runs only on canonical repo (`if github.repository == 'containerd/containerd'`); `security-events: write` for SARIF upload.
- **Dependencies:** `github/codeql-action/init` and `analyze`, Go toolchain install, build prerequisites (`libseccomp-dev`, `make`).
- **Integration role:** Security scanning lane complementary to functional CI.
- **Risks:** Scan quality depends on successful build and language autodetection; single runner OS may miss platform-specific code paths.
- **Study notes:** Explicitly pinned action SHAs improve supply-chain control.

## FILE: `sources/virtualization-containers/containerd/.github/workflows/fuzz.yml`
- **Purpose:** PR fuzz testing via OSS-Fuzz CI plus native `go test -fuzz` smoke coverage.
- **Important symbols/config:** Two jobs: `ci_fuzz` (build/run fuzzers, upload crashes) and `go_test_fuzz` (scripted local fuzz harness checks).
- **Dependencies:** `google/oss-fuzz/infra/cifuzz` actions, repo fuzz scripts, Go toolchain.
- **Integration role:** Finds parser/edge-case bugs that unit/integration tests can miss.
- **Risks:** `continue-on-error: true` for fuzzer run can reduce blocking strictness; fuzz duration (`300s`) is shallow for deep state exploration.
- **Study notes:** Split design provides both corpus-driven OSS-Fuzz integration and native Go fuzz entrypoint validation.

## FILE: `sources/virtualization-containers/containerd/.github/workflows/images.yml`
- **Purpose:** Manual mirroring of upstream images into `ghcr.io/containerd/*`.
- **Important symbols/config:** `workflow_dispatch` inputs `upstream` and optional `image`; computes default mirror name from source tail.
- **Dependencies:** containerd build/install in workflow, `ctr` commands, GHCR auth via actor + `GITHUB_TOKEN`.
- **Integration role:** Maintains test image availability/proximity for containerd testing ecosystems.
- **Risks:** Mapping logic may produce unintended target names for complex upstream refs; background `containerd` lifecycle and logging are basic; push permissions concentrated in workflow run context.
- **Study notes:** Useful operational utility workflow, not a CI gate.

## FILE: `sources/virtualization-containers/containerd/.github/workflows/links.yml`
- **Purpose:** Broken-link checks for markdown docs.
- **Important symbols/config:** Scheduled daily + manual + self-PR-path trigger; `lychee` args exclude `vendor` and `releases`.
- **Dependencies:** `lycheeverse/lychee-action`, network reachability.
- **Integration role:** Documentation hygiene and early link rot detection.
- **Risks:** External site/transient network failures can produce noise; coverage scoped to `*.md`.
- **Study notes:** `jobSummary: true` helps fast triage from Actions UI.

## FILE: `sources/virtualization-containers/containerd/.github/workflows/nightly.yml`
- **Purpose:** Daily cross-platform build artifact generation (Linux multi-arch + Windows amd64).
- **Important symbols/config:** Scheduled midnight UTC; builds per `GOOS/GOARCH` with cross toolchains; uploads per-arch artifacts.
- **Dependencies:** crossbuild toolchain packages, repo Makefile build targets, upload-artifact action.
- **Integration role:** Continuous binary-build health check beyond PR gating, with artifact outputs for inspection.
- **Risks:** No explicit test execution; build-only signal can miss runtime regressions; dependency install drift may break nightlies.
- **Study notes:** Includes riscv64/s390x/ppc64le coverage not always exercised in standard developer paths.

## FILE: `sources/virtualization-containers/containerd/.github/workflows/node-e2e.yml`
- **Purpose:** Reusable workflow to run Kubernetes node e2e against containerd build.
- **Important symbols/config:** `workflow_call` input `k8s_version`; custom containerd `config.toml` with CRI runtime config; focused/skip regex for node tests.
- **Dependencies:** Checkout of both containerd and kubernetes repos, system packages, setup scripts for seccomp/runc/CNI, Kubernetes `make test-e2e-node`.
- **Integration role:** Higher-fidelity ecosystem compatibility check (containerd as kubelet runtime).
- **Risks:** Very environment-sensitive (disk cleanup, systemd, swap state, large upstream test suite); skip list can hide known flaky/problematic areas.
- **Study notes:** Called from `ci.yml` as `node-e2e`, making it part of required status via the `results` aggregator.

## FILE: `sources/virtualization-containers/containerd/.github/workflows/release.yml`
- **Purpose:** Main release pipeline for tagged versions and branch/PR build validation.
- **Important symbols/config:** Trigger on `v*` tags and `main`/`release/**`; jobs `check` (signed tag + notes), `build` (matrix Docker buildx package generation), `release` (GitHub release + attestations).
- **Dependencies:** Docker buildx, runtime action, attestation action, artifact upload/download, release action, release Dockerfile/tooling.
- **Integration role:** Canonical binary distribution path with provenance output.
- **Risks:** Complex matrix and packaging scripts; release-notes extraction depends on tag annotation formatting; tag verification logic still shell-sensitive.
- **Study notes:** Stronger supply-chain posture than API release workflow due to artifact provenance attestation and explicit release asset publishing.

## FILE: `sources/virtualization-containers/containerd/.github/workflows/scorecards.yml`
- **Purpose:** Weekly OSSF Scorecards supply-chain security analysis plus SARIF upload.
- **Important symbols/config:** Triggers on main push, schedule, and branch protection rule events; default `permissions: read-all` with narrowed writes for reporting.
- **Dependencies:** `ossf/scorecard-action`, `upload-artifact`, `codeql-action/upload-sarif`.
- **Integration role:** Meta-security health signal for repository practices and CI hardening.
- **Risks:** `publish_results: false` disables public badge publishing; score interpretation requires context (advisory, not direct test failure).
- **Study notes:** Complements CodeQL by targeting repo/process security posture rather than code dataflow issues.

## FILE: `sources/virtualization-containers/containerd/.github/workflows/stale.yml`
- **Purpose:** Automated stale management for selected issue/PR labels.
- **Important symbols/config:** 90 days to stale, 7 days to close, scoped labels `status/more-info-needed,status/needs-update,needs-rebase`; debug-only on PR-triggered workflow edits.
- **Dependencies:** `actions/stale` with issue/PR write permissions.
- **Integration role:** Maintainer workflow hygiene to reduce inactive backlog.
- **Risks:** Auto-closure can hide unresolved but important items if labeling discipline is weak.
- **Study notes:** Scoped labels reduce blanket automation and keep behavior intentional.

## FILE: `sources/virtualization-containers/containerd/.github/workflows/windows-hyperv-periodic-trigger.yml`
- **Purpose:** Scheduled/manual trigger wrapper for Hyper-V Windows periodic integration tests.
- **Important symbols/config:** `uses: containerd/containerd/.github/workflows/windows-hyperv-periodic.yml@main`; forwards Azure secrets.
- **Dependencies:** Reusable workflow support, upstream workflow availability on `main`.
- **Integration role:** Decouples scheduler from heavy test implementation and centralizes invocation policy.
- **Risks:** Hardcoded `@main` can diverge from branch-under-test; forks cannot easily reuse without edits.
- **Study notes:** Mirrors design pattern used by non-Hyper-V Windows periodic trigger.

## FILE: `sources/virtualization-containers/containerd/.github/workflows/windows-hyperv-periodic.yml`
- **Purpose:** Full Azure-based Windows Hyper-V integration + CRI + critest periodic run.
- **Important symbols/config:** Workflow-call secrets required; matrix currently `ltsc2022`; Hyper-V-specific containerd runtime config (`runhcs-wcow-hypervisor`); staged success tracking via step outputs and final github-script gate.
- **Dependencies:** Azure CLI/login, SSH/SCP, Windows PowerShell setup scripts, remote builds of containerd/hcsshim/cri-tools, `go-junit-report`, `xmlstarlet`.
- **Integration role:** Specialized long-running compatibility lane for Hyper-V/container runtime behavior not covered by standard CI.
- **Risks:** High flake potential (cloud provisioning, reboots, remote network, NAT setup); plaintext default password in env (comment says temporary); several `continue-on-error` steps rely on later synthetic failure detection.
- **Study notes:** Explicit cleanup and artifact normalization show operational maturity, but workflow is complex and costly to maintain.

## FILE: `sources/virtualization-containers/containerd/.github/workflows/windows-periodic-trigger.yml`
- **Purpose:** Scheduled/manual trigger wrapper for standard Windows periodic integration workflow.
- **Important symbols/config:** Calls `windows-periodic.yml@main` with Azure secrets; repo guard `if: github.repository == 'containerd/containerd'`.
- **Dependencies:** Reusable workflow, secret propagation.
- **Integration role:** Orchestrates periodic Windows validation outside PR path.
- **Risks:** Same branch pinning/fork portability limitations as Hyper-V trigger.
- **Study notes:** Lightweight control-plane file; test logic resides in called workflow.

## FILE: `sources/virtualization-containers/containerd/.github/workflows/windows-periodic.yml`
- **Purpose:** Azure-hosted Windows integration, CRI integration, and critest periodic validation (non-Hyper-V lane).
- **Important symbols/config:** Matrix-driven Windows image config; remote NAT creation; CI stage success tracking with output flags; log/JUnit extraction from remote VM.
- **Dependencies:** Azure login/CLI, SSH tooling, repo scripts, cri-tools build, github-script, xmlstarlet.
- **Integration role:** Main periodic Windows runtime confidence signal, complementary to PR Windows jobs in `ci.yml`.
- **Risks:** Similar infrastructure fragility as Hyper-V workflow; hardcoded admin password placeholder; remote cloning over HTTP for containerd repo in VM steps.
- **Study notes:** Structurally similar to Hyper-V workflow, suggesting potential deduplication into shared reusable actions/scripts.

