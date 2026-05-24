# Research: sources/base-system/networkmanager/src/n-dhcp4/.github/workflows/ci.yml

Source group: `group-004083-71ed21e46b5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/n-dhcp4/.github/workflows/ci.yml`

### Purpose
Defines GitHub Actions CI for `n-dhcp4` on `push`, `pull_request`, and a daily cron (`0 0 * * *`), using an external C-Util CI container rather than a standard action.

### Important Symbols / Configuration
- Workflow name: `Continuous Integration`
- Triggers:
  - `push`
  - `pull_request`
  - `schedule` daily at midnight UTC
- Single job: `ci` (`runs-on: ubuntu-latest`)
- Key steps:
  1. Checkout `c-util/automation` at `ref: v1` into `automation/`
  2. Build Docker image: `ci-c-util:v1` from `automation/src/ci-c-util`
  3. Checkout current repo into `source/`
  4. Run CI in container:
     - `--privileged`
     - bind mount `source -> /github/workspace`
     - args: `--m32=1 --source=/github/workspace`
- Explicit note disables valgrind use due to issues with `bpf(2)` syscalls.

### Dependencies
- GitHub-hosted runner with Docker available.
- External repo/version pin: `c-util/automation@v1`.
- `actions/checkout@v2` (legacy major version).
- Containerized CI logic in `ci-c-util` image.

### Integration Role
Acts as the project’s central automated validation entrypoint, delegating test/build orchestration to shared `c-util` CI tooling while injecting project sources via workspace mount.

### Risks
- Supply-chain and drift risk from external automation repo, even with tag pinning (`v1` may still move if retagged).
- Uses `--privileged`, increasing security exposure in CI.
- Reliance on Docker behavior and host architecture/emulation for `--m32=1`.
- `actions/checkout@v2` is outdated versus newer supported majors.

### Study Notes
- CI behavior is mostly defined outside this repo (`c-util/automation`), so deeper understanding requires reviewing `automation/src/ci-c-util` scripts and argument handling.
- Investigate what `--m32=1` enables in this project (likely 32-bit build/test path) and whether failures are architecture-sensitive.
- If modernizing, evaluate upgrading checkout action versions and reducing privilege scope without breaking bpf-related tests.

