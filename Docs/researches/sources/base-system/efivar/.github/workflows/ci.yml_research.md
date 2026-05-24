# Research: sources/base-system/efivar/.github/workflows/ci.yml

Source group: `group-001998-3855c19adef6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/efivar/.github/workflows/ci.yml`

### Purpose
Defines GitHub Actions CI for `efivar` pull requests and main-branch pushes. It validates build, tests, and ABI stability across multiple Linux container environments.

### Important Symbols / Configuration
- Workflow name: `pull-request`
- Triggers:
  - `push` on `main`
  - `pull_request` targeting `main`
- Job: `linux`
  - Runner: `ubuntu-latest`
  - Matrix axis: `container` = `f43`, `f44`, `f45`, `centos9`, `centos10`
  - `fail-fast: false` keeps other matrix jobs running even if one fails
  - Job container image: `vathpela/efi-ci:${{ matrix.container }}-x64`
- Steps:
  - `actions/checkout@v3`
  - `make all test`
  - `make abicheck`

### Dependencies
- GitHub Actions infrastructure
- `actions/checkout@v3`
- Prebuilt container images under `vathpela/efi-ci:*`
- Project `Makefile` targets: `all`, `test`, `abicheck`

### Integration Role
Acts as the project’s PR gate and baseline regression detector. Matrix coverage suggests support expectations across Fedora-like and CentOS-like build/test environments, with ABI compatibility treated as a first-class contract via `abicheck`.

### Risks
- Container image availability/tag drift can break CI independently of source changes.
- `ubuntu-latest` host updates may introduce subtle behavior changes.
- `actions/checkout@v3` is not the newest major; future deprecations/security policy changes may require upgrade.
- ABI check quality depends entirely on correctness/strictness of `make abicheck` tooling/baselines.

### Study Notes
- Key compatibility signal is ABI enforcement, not just compile/test pass.
- Matrix indicates distro-version variability is intentional; failures in one distro should be interpreted as portability issues, not necessarily universal breakage.
- `fail-fast: false` is useful for gathering full cross-distro failure data in a single run.

