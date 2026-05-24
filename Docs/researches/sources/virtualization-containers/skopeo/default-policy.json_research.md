# Research: sources/virtualization-containers/skopeo/default-policy.json

Source group: `group-037200-b0688f5e9dc0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/.cirrus.yml`
- **Purpose:** Primary Cirrus CI pipeline for PR/branch gating, multi-platform build/test, docs checks, and VM-image metadata keepalive.
- **Important symbols/config:** Global env anchors (`GOPATH`, `GOSRC`, `SKOPEO_PATH`), CI images (`IMAGE_SUFFIX`, `FEDORA_CONTAINER_FQIN`, `SKOPEO_CIDEV_CONTAINER_FQIN`), task filters (`only_if` for PR/docs/release branching), matrix test variants (`BUILDTAGS`: default, `containers_image_openpgp`, `containers_image_sequoia`).
- **Dependencies:** Cirrus CI features (GCE instances, macOS persistent workers, containerized tasks), `contrib/cirrus/runner.sh`, Fedora/Quay images, encrypted GCP credentials.
- **Integration role:** Central quality gate; `success_task` aggregates critical tasks, while `meta_task` updates VM image “last-used” metadata for infra lifecycle.
- **Risks/study notes:** Complex conditional execution can silently skip coverage; `ostree-rs-ext_task` explicitly warns of flakiness; duplicated logic with `containers/image` CI requires manual sync drift control.

## FILE: `sources/virtualization-containers/skopeo/.git`
- **Purpose:** Gitdir indirection file for a nested repository/submodule checkout.
- **Important symbols/config:** `gitdir: ../../../.git/modules/sources/virtualization-containers/skopeo`.
- **Dependencies:** Parent repo’s `.git/modules/...` layout.
- **Integration role:** Makes this path behave as an embedded Git working tree managed by the superproject.
- **Risks/study notes:** Moving/copying directory without superproject metadata breaks Git operations.

## FILE: `sources/virtualization-containers/skopeo/.gitignore`
- **Purpose:** Excludes generated binaries/docs/completions and local IDE artifacts.
- **Important symbols/config:** Ignores `bin`, `/skopeo`, `docs/*.1`, `/completions/`, `.idea`, temp outputs.
- **Dependencies:** Build outputs from Makefile targets.
- **Integration role:** Keeps VCS clean for generated artifacts.
- **Risks/study notes:** If new generators produce files outside ignored paths, accidental commits can occur.

## FILE: `sources/virtualization-containers/skopeo/.golangci.yml`
- **Purpose:** Lint/format policy for `golangci-lint` v2 config schema.
- **Important symbols/config:** Enables `gofumpt` formatter; `staticcheck` with `all` checks minus `ST1000`/`ST1005`; excludes `std-error-handling` preset.
- **Dependencies:** `golangci-lint` version in Makefile (`2.12.2`) should remain compatible with this schema.
- **Integration role:** Used by `make validate-local` and CI validation tasks.
- **Risks/study notes:** Tight staticcheck policy can cause churn on dependency/API updates; schema/version mismatch can break CI fast.

## FILE: `sources/virtualization-containers/skopeo/.packit.yaml`
- **Purpose:** Packit automation for downstream packaging/testing across Fedora, ELN, CentOS Stream, and Koji.
- **Important symbols/config:** Multiple `copr_build`, `tests`, `propose_downstream`, `koji_build` jobs; package variants (`fedpkg`, `centpkg`); custom version extraction from `version/version.go`.
- **Dependencies:** Packit service, COPR repos, Testing Farm artifacts, Fedora/CentOS dist-git, `rpm/skopeo.spec`.
- **Integration role:** Parallel non-blocking packaging validation and release sync path alongside Cirrus.
- **Risks/study notes:** Explicit note says Packit does not block main Cirrus workflow; branch/target lists are manually maintained and can age quickly.

## FILE: `sources/virtualization-containers/skopeo/CODE-OF-CONDUCT.md`
- **Purpose:** Points project behavior policy to CNCF Code of Conduct.
- **Important symbols/config:** Single external policy link.
- **Dependencies:** CNCF governance document availability.
- **Integration role:** Repository-level community standards reference.
- **Risks/study notes:** External-link-only policy means changes upstream alter effective policy without local diff visibility.

## FILE: `sources/virtualization-containers/skopeo/CONTRIBUTING.md`
- **Purpose:** Contributor process doc for issues, PR expectations, DCO sign-off, dependency workflows, and communication channels.
- **Important symbols/config:** Enforces sign-off (`git commit -s`), asks for tests/docs in PRs, includes advanced temporary `go.mod replace` flow for `container-libs` coordination.
- **Dependencies:** GitHub issues/PRs, Podman LLM policy, Go modules tooling, project make targets.
- **Integration role:** Defines contribution quality bar and cross-repo coordination pattern with `containers/container-libs`.
- **Risks/study notes:** Procedural complexity around temporary replace branches is error-prone; strong candidate for onboarding checklist extraction.

## FILE: `sources/virtualization-containers/skopeo/GOVERNANCE.md`
- **Purpose:** Governance pointer to Podman governance with local override.
- **Important symbols/config:** Declares local `MAINTAINERS.md` as source of truth for this repo’s maintainers.
- **Dependencies:** Podman governance doc and local maintainers file.
- **Integration role:** Clarifies authority boundaries between project-wide and repo-local roles.
- **Risks/study notes:** Dual-source model can confuse contributors if Podman and local files diverge.

## FILE: `sources/virtualization-containers/skopeo/LICENSE`
- **Purpose:** Apache License 2.0 legal terms for code and contributions.
- **Important symbols/config:** Standard Apache-2.0 grants/disclaimers, patent clause, redistribution requirements.
- **Dependencies:** None (self-contained legal text).
- **Integration role:** Governs usage, redistribution, contribution licensing.
- **Risks/study notes:** No project-specific exceptions; compliance depends on keeping NOTICE/attribution flows correct in downstream packaging.

## FILE: `sources/virtualization-containers/skopeo/MAINTAINERS.md`
- **Purpose:** Lists maintainers/reviewers/community managers and affiliation.
- **Important symbols/config:** Role table; note that Podman-level file remains authoritative for some global roles.
- **Dependencies:** Governance policy and GitHub identities.
- **Integration role:** Practical reviewer/approval routing map.
- **Risks/study notes:** Must stay synchronized with active maintainership; stale entries can slow reviews.

## FILE: `sources/virtualization-containers/skopeo/Makefile`
- **Purpose:** Primary build/test/lint/install orchestration for local dev and CI.
- **Important symbols/config:** Build tags (`BUILDTAGS`, `DISABLE_CGO`, openpgp/sequoia-related flags), dynamic runtime detection (`podman` vs `docker`), containerized test targets, validation (`golangci-lint`, vet, doc checks), install paths and completions.
- **Dependencies:** Go toolchain, `hack/*` scripts, container runtime, CI dev container image (`hack/get_fqin.sh`), optional `go-md2man`, distro libs for CGO.
- **Integration role:** Canonical command surface invoked by Cirrus/Packit and developers.
- **Risks/study notes:** Behavior differs between local/container/CI paths; destructive test warning implies environment sensitivity; tool bootstrapping via curl installer is a supply-chain surface.

## FILE: `sources/virtualization-containers/skopeo/README.md`
- **Purpose:** User-facing project overview, capabilities, transports, common commands, and quick examples.
- **Important symbols/config:** Core operations (`inspect`, `copy`, `delete`, `sync`, auth flows), transport URI schemes (`docker://`, `oci:`, `dir:`, `docker-archive:`, etc.).
- **Dependencies:** External registries, auth config paths, related docs/manpages.
- **Integration role:** Entry point for adopters and contributors; maps commands to detailed manpages.
- **Risks/study notes:** Example output digests/timestamps are illustrative and can become stale; ensure command semantics align with current CLI behavior.

## FILE: `sources/virtualization-containers/skopeo/ROADMAP.md`
- **Purpose:** Strategic direction note: keep Skopeo thin, push heavy feature work into `containers/image`.
- **Important symbols/config:** Priority themes (OCI artifacts, composefs, partial pull, perf/stability, binary size).
- **Dependencies:** `containers/image` library evolution.
- **Integration role:** Sets scope boundaries for feature proposals in this repo.
- **Risks/study notes:** Explicitly deprioritizes competing with larger mirroring solutions; helps reject out-of-scope CLI bloat.

## FILE: `sources/virtualization-containers/skopeo/SECURITY.md`
- **Purpose:** Security disclosure pointer to shared Containers policy.
- **Important symbols/config:** External link to `containers/common` SECURITY policy.
- **Dependencies:** Upstream policy document.
- **Integration role:** Centralizes vulnerability reporting workflow across related projects.
- **Risks/study notes:** External reference model means process changes occur outside this repo’s review stream.

## FILE: `sources/virtualization-containers/skopeo/default-policy.json`
- **Purpose:** Default image signature policy installed by `make install`.
- **Important symbols/config:** Global `"insecureAcceptAnything"` default plus `docker-daemon` override.
- **Dependencies:** containers/image policy engine semantics.
- **Integration role:** Baseline trust policy for fresh installs unless users harden `/etc/containers/policy.json`.
- **Risks/study notes:** Intentionally permissive default can surprise security-sensitive users; hardening guidance should be emphasized in operational docs.

## FILE: `sources/virtualization-containers/skopeo/default.yaml`
- **Purpose:** Template/default `registries.d` configuration for signature lookaside settings.
- **Important symbols/config:** `default-docker` key and commented examples for `lookaside` / `lookaside-staging`.
- **Dependencies:** containers/image registry config parser and sigstore layout expectations.
- **Integration role:** Installed starter config to guide signature storage/read paths.
- **Risks/study notes:** Mostly comments/placeholders; misconfiguration of URLs/filesystem schemes can break signing workflows.

## FILE: `sources/virtualization-containers/skopeo/go.mod`
- **Purpose:** Go module manifest for Skopeo.
- **Important symbols/config:** Module path `go.podman.io/skopeo`; `go 1.25.6`; tight coupling to synchronized pseudo-versions of `go.podman.io/common`, `image/v5`, and `storage`.
- **Dependencies:** Large graph across OCI, Docker/Moby, sigstore, crypto, telemetry, CLI libs.
- **Integration role:** Defines compile/runtime API surface and version alignment with container stack libraries.
- **Risks/study notes:** Toolchain requirement may outpace older environments; pseudo-version pinning indicates snapshot coupling and can complicate bisects/upgrades.

## FILE: `sources/virtualization-containers/skopeo/go.sum`
- **Purpose:** Integrity lockfile for module dependency checksums.
- **Important symbols/config:** Hash entries for all direct/indirect module versions in `go.mod`.
- **Dependencies:** Go module checksum database and fetched module artifacts.
- **Integration role:** Reproducibility and tamper detection in builds/CI.
- **Risks/study notes:** Manual edits are unsafe; drift from `go.mod` should be regenerated via `go mod tidy/vendor` workflow.

## FILE: `sources/virtualization-containers/skopeo/install.md`
- **Purpose:** Installation/build guide across distros, container usage, and source build modes.
- **Important symbols/config:** Package-manager install commands, source build prerequisites, container build path (`make binary`), static-build caveats and unsupported status.
- **Dependencies:** Distro package ecosystems, CGO libraries (`gpgme`, `libassuan`, `btrfs`), Go toolchain, Podman for containerized builds.
- **Integration role:** Operational onboarding doc for users and developers.
- **Risks/study notes:** Version-floor mismatch risk: doc says Go 1.23 minimum while `go.mod` requires 1.25.6; this should be reconciled to prevent setup failures.

