# Research: sources/virtualization-containers/conmon/.github/workflows/integration.yml

Source group: `group-028266-52b4f031e550`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/conmon/.github/workflows/coverage.yml`

- **Purpose**: Runs test coverage in CI for pushes to `main`, version tags `v*`, and PRs.
- **Important symbols/config**:
  - Workflow name: `coverage`.
  - Trigger scopes: `push` (`main`, `v*`) + `pull_request`.
  - `permissions: {}` (explicitly minimal token permissions).
  - Job `coverage` installs tooling via `apt` and runs `sudo make test-coverage`.
  - Creates `/var/run/crio` before tests, implying runtime path dependency.
  - `all-done` job depends on `coverage` as a completion sentinel.
- **Dependencies**:
  - GitHub Actions: `actions/checkout@v6`.
  - System packages: `gcovr`, `libglib2.0-dev`, `libseccomp-dev`, `libsystemd-dev`, `pkg-config`, `bats`, `socat`.
  - Project Make target: `test-coverage`.
- **Integration role**: Coverage gate for repository health; validates that coverage-oriented tests can run in a clean Ubuntu runner with expected runtime dirs.
- **Risks**:
  - Heavy reliance on `sudo` and distro package availability/version drift.
  - No artifact upload/report publishing in this file; coverage output may be non-persistent unless handled by `make`.
  - Runtime directory creation is manual and could diverge from test expectations.
- **Study notes**:
  - Inspect `Makefile` target `test-coverage` to see report format/output location.
  - Check whether coverage thresholds are enforced or only generated.

---

## FILE: `sources/virtualization-containers/conmon/.github/workflows/integration.yml`

- **Purpose**: Executes integration testing in two tracks: conmon-native tests and CRI-O compatibility tests.
- **Important symbols/config**:
  - Workflow name: `integration`.
  - Triggers: `push` on `main` and `v*`, plus `pull_request`.
  - Jobs:
    - `conmon`: runs `sudo hack/github-actions-setup`, creates `/var/run/crio`, then `sudo make test-binary`.
    - `cri-o`: matrix on `go-version: [stable, oldstable]` and `critest: [0,1]`; uses `actions/setup-go@v6` with `cache: false`.
      - Builds CRI-O in GOPATH path.
      - Removes selected `.bats` tests before run.
      - Runs `./test/test_runner.sh` with `RUN_CRITEST` and `JOBS='2'`.
    - `all-done`: depends on both jobs.
- **Dependencies**:
  - Actions: `actions/checkout@v6`, `actions/setup-go@v6`.
  - Local script: `hack/github-actions-setup`.
  - Go toolchain + CRI-O source layout in GOPATH.
  - Make targets in both this repo and CRI-O (`all`, `test-binaries`).
- **Integration role**: Key cross-project compatibility verification; ensures conmon changes still work within CRI-O test flows across Go versions and critest mode.
- **Risks**:
  - Mutating CRI-O test set (`rm -f` of bats files) may hide regressions outside explicitly accepted exclusions.
  - GOPATH-based assumptions may be fragile as ecosystem leans module-first.
  - `cache: false` increases runtime and can amplify CI flakiness due to longer jobs.
  - Broad `sudo` usage and custom setup script make behavior opaque without script review.
- **Study notes**:
  - Review `hack/github-actions-setup` to understand environment pinning.
  - Validate rationale/ownership for each skipped CRI-O test file.
  - Check whether `stable/oldstable` map to deterministic Go versions over time.

---

## FILE: `sources/virtualization-containers/conmon/.github/workflows/static.yml`

- **Purpose**: Builds and publishes multi-arch static `conmon` binaries on tag pushes and manual dispatch.
- **Important symbols/config**:
  - Workflow name: `static-binary`.
  - Triggers: `push` tags `v*`, `workflow_dispatch`.
  - Job `static-binary`:
    - `timeout-minutes: 360`.
    - Matrix targets: `amd64`, `arm64`, `ppc64le`, `riscv64`, `s390x` with per-arch Nix file.
    - Installs `podman`, runs `docker.io/nixos/nix:2.15.0`.
    - Uses `CACHIX_AUTH_TOKEN` secret and pushes build closure (excluding `conmon`) to Cachix.
    - Copies `result/bin` and uploads `bin/conmon` artifact per arch.
  - `all-done` depends on build matrix completion.
- **Dependencies**:
  - Actions: `actions/checkout@v6`, `actions/upload-artifact@v4`.
  - Tools/services: `podman`, Nix in container, Cachix (`cachix use/push`), secret `CACHIX_AUTH_TOKEN`.
  - Repo Nix definitions under `nix/default*.nix`.
- **Integration role**: Release-oriented artifact pipeline; central path for reproducible static binaries across architectures.
- **Risks**:
  - External service dependency (Cachix) and secret availability can fail builds.
  - Complex one-liner shell in container increases debugging difficulty.
  - Artifact path expects `bin/conmon`; if build layout changes, upload will silently break workflow intent.
  - Six-hour timeout suggests potentially expensive/fragile long-running builds.
- **Study notes**:
  - Verify each `nix/default-*.nix` target is maintained and reproducible.
  - Confirm whether artifacts are later attached to GitHub Releases or consumed by downstream automation.

---

## FILE: `sources/virtualization-containers/conmon/.github/workflows/validate.yml`

- **Purpose**: Enforces C formatting checks on CI.
- **Important symbols/config**:
  - Workflow name: `validate`.
  - Triggers: `push` on `main`, `release-*`, `v*`; plus `pull_request`.
  - Job `lint` installs `clang-format`, runs `make fmt`, then `git diff --exit-code`.
  - `all-done` depends on `lint`.
- **Dependencies**:
  - Action: `actions/checkout@v6`.
  - System package: `clang-format`.
  - Make target: `fmt`.
- **Integration role**: Style gate to keep C code formatting consistent before merge/release branch updates.
- **Risks**:
  - Formatting standard is implicit in `make fmt`; drift can occur if local/dev versions differ from CI package.
  - No additional static analysis here (format only), so semantic linting is out of scope.
- **Study notes**:
  - Inspect `make fmt` implementation and formatter config file (if present) to document exact style baseline.
  - Consider whether release branches need same strictness versus backport velocity.

