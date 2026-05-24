# Research: sources/virtualization-containers/runc/.github/workflows/scheduled.yml

Source group: `group-037022-c0e26dec2083`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/.github/workflows/scheduled.yml`

**Purpose**
- Central scheduler that periodically triggers other workflows on maintained branches (`main`, `release-1.3`), working around GitHub’s default behavior where `schedule` runs only on default branch workflow definitions.

**Important symbols / configuration**
- `on.schedule.cron: '0 0 * * 0,2,4'` (00:00 UTC on Sunday/Tuesday/Thursday).
- Manual trigger via `workflow_dispatch`.
- `permissions`: `contents: read`, `actions: write` (write required to dispatch workflows).
- Matrix dispatches:
  - `branch`: `main`, `release-1.3`
  - `wf_id`: `validate.yml`, `test.yml`
- Uses `actions/github-script@v9` and `github.rest.actions.createWorkflowDispatch`.

**Dependencies**
- GitHub API access via `secrets.GITHUB_TOKEN`.
- Target workflows must exist on target branches and be dispatchable.

**Integration role**
- Acts as CI orchestration glue: kicks off validation and test pipelines for non-default maintained branches on a recurring schedule.

**Risks**
- Hardcoded branch list can drift when release branches change.
- Hardcoded workflow filenames can break if files are renamed.
- Silent coverage gaps if dispatch fails for one matrix cell (no explicit retry/backoff logic).

**Study notes**
- This pattern is a common multi-branch scheduling workaround in Actions.
- Good candidate for automation around branch lifecycle updates.


### `sources/virtualization-containers/runc/.github/workflows/test.yml`

**Purpose**
- Main CI test workflow for runc: build + unit/integration testing across architectures, Go versions, rootless mode, race detector, CRIU variants, cross-compile scenario, and distro matrix via Lima VMs.

**Important symbols / configuration**
- Triggers: push to `main`/`release-*`, tags `v*`, PRs, manual.
- Global env:
  - `LIBPATHRS_VERSION: 0.2.4`
  - `CGO_CFLAGS: -g -O2 -Werror`
  - `RUNC_ALLOW_UNSAFE_TESTS: yes`
- `test` job matrix dimensions:
  - OS: `ubuntu-24.04`, `ubuntu-24.04-arm`
  - Go: `1.25.x`, `1.26.x`
  - feature toggles: `libpathrs`, `rootless`, `race`, `criu`
  - explicit excludes to cap expensive jobs.
- Uses pseudo-TTY (`script -e -c ...`) due Actions terminal limitations.
- Rootless/systemd integration paths are explicitly tested.
- `cross-i386` job validates 32-bit behavior via i386 cross-build/test path.
- `lima` job validates non-Ubuntu distro behavior in VM templates.
- `all-done` aggregates required jobs.

**Dependencies**
- Ubuntu apt packages (`libseccomp-dev`, `uidmap`, `lld`, CRIU deps, toolchains).
- External repos/services:
  - OpenSUSE CRIU repo
  - `checkpoint-restore/criu` source build for `criu-dev`
  - `bats-core/bats-action`
  - `lima-vm/lima-actions`
- Local scripts/make targets: `script/check-config.sh`, `script/build-libpathrs.sh`, `script/setup_rootless.sh`, `make localunittest`, `make localintegration`.

**Integration role**
- Provides functional confidence across runtime modes and OS environments.
- Complements `validate.yml` (static checks) with runtime behavior coverage.
- `all-done` serves as a merge-gate simplification point.

**Risks**
- Matrix complexity and long runtime can increase flakiness/cost.
- External package repos (CRIU/openSUSE/PPA) are supply-chain and availability risk.
- Some failures are allowed (`continue-on-error` for `criu-dev` integration), reducing strictness for that slice.
- Heavy reliance on privileged operations (`sudo`, AppArmor/systemd mutations) may be runner-sensitive.

**Study notes**
- Useful example of balancing broad coverage with exclusions and selective tolerance.
- The Lima section is key for distro-specific runtime behavior beyond GitHub-host baseline.


### `sources/virtualization-containers/runc/.github/workflows/validate.yml`

**Purpose**
- Validation/lint/release-integrity workflow: enforces style, dependency hygiene, commit policy, build tag correctness, release packaging sanity, and integration-side tooling checks.

**Important symbols / configuration**
- Triggers mirror main CI (`push` on main/release/tags, PR, manual).
- Global env:
  - `GO_VERSION: 1.25`
  - `LIBPATHRS_VERSION: 0.2.4`
- Major jobs:
  - `keyring`: `make validate-keyring`
  - `lint`: `golangci-lint-action@v9` + extra PR-to-main lint rules
  - `modernize`: `go fix` + `modernize@latest` with clean diff enforcement
  - `compile-buildtags`: compile with/without build tags including `runc_nocriu`
  - `codespell`, `shfmt`, `shellcheck`, `space-at-eol`
  - `deps`: verify module state; forbid `toolchain`, `exclude`, `replace` in `go.mod`
  - `commit`: PR commit subject length policy (max 72)
  - `cfmt`: C formatting via `indent`
  - `check-go`: ensures Dockerfile Go version is both supported upstream and present in test matrix
  - `release`: changelog check + dockerized multi-arch release build + artifact upload
  - `get-images`: validates generated integration image script freshness
  - `conmon`: cross-project integration test with pinned `containers/conmon@v2.2.1`
  - `all-done`: aggregation gate.
- Includes checksum verification for downloaded binaries (`shellcheck`, `bashbrew`).

**Dependencies**
- Extensive apt tooling + Go setup.
- Third-party actions: `golangci-lint-action`, `tim-actions/*`, `lumaxis/shellcheck-problem-matchers`, `upload-artifact`.
- Network calls to `go.dev`, GitHub releases, conmon repo.
- Local make/script targets across formatting, release, and integration checks.

**Integration role**
- Serves as policy and quality gate layer alongside `test.yml`.
- Encodes repository standards (formatting, commit discipline, module rules, release reproducibility).
- `check-go` links Docker build baseline to CI test coverage to prevent version drift.

**Risks**
- Many external moving parts (actions, latest analyzers, remote metadata APIs) can introduce non-deterministic failures.
- `modernize@latest` may change behavior over time.
- Release job is heavyweight and can bottleneck CI if unstable.
- Pinning conmon ref helps stability but may lag compatibility updates.

**Study notes**
- Strong example of “defense in depth” CI: static analysis, policy checks, build checks, and cross-repo integration.
- `all-done` is useful for branch protection simplification when job graph is large.

