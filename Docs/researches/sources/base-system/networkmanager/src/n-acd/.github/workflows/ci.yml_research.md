# Research: sources/base-system/networkmanager/src/n-acd/.github/workflows/ci.yml

Source group: `group-004079-9eabb133dd1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/n-acd/.github/workflows/ci.yml`

### Purpose
Defines GitHub Actions CI for `n-acd` with two execution modes:
1. default CI in `m32` mode
2. valgrind CI without `m32`

It runs on `push`, `pull_request`, and daily schedule (`0 0 * * *`).

### Important Symbols / Configuration
- Workflow name: `Continuous Integration`
- Triggers:
  - `push`
  - `pull_request`
  - `schedule` (daily cron)
- Jobs:
  - `ci` (`CI with Default Configuration`)
  - `ci-valgrind` (`CI through Valgrind`)
- Shared mechanics in both jobs:
  - Checkout `c-util/automation` at `ref: v1` into `automation/`
  - Build Docker image from `automation/src/ci-c-util` tagged `ci-c-util:v1`
  - Checkout project source into `source/`
  - Run `docker run --privileged -v "$(pwd)/source:/github/workspace" ci-c-util:v1 ...`
- Job-specific flags:
  - `ci`: `--m32=1 --source=/github/workspace`
  - `ci-valgrind`: `--source=/github/workspace --valgrind=1`

### Dependencies
- GitHub-hosted runner: `ubuntu-latest`
- Docker availability on runner
- External repo/version pin: `c-util/automation@v1`
- `actions/checkout@v2`

### Integration Role
Acts as the project’s automated quality gate using the upstream `ci-c-util` framework, but locally built to allow privileged container execution. It validates both normal and valgrind test paths and documents architecture/syscall constraints via job split.

### Risks / Fragility
- Uses older action version (`actions/checkout@v2`)
- Depends on external automation repo and Docker buildability at `v1`
- Requires `--privileged`, increasing CI security sensitivity
- `ubuntu-latest` can change underlying environment over time
- Comments indicate syscall/compat limitations (`bpf(2)` + valgrind + x86-64 32-bit compat), so coverage differs between jobs

### Study Notes
- The workflow intentionally duplicates setup steps across jobs; this is explicit rather than DRY.
- Key design choice: build CI container inside workflow instead of using a prebuilt action to retain required privileges.
- The two jobs encode known platform/tooling limitations directly in flags, which is useful context when interpreting failures.

