# Research: sources/virtualization-containers/moby/.github/actions/setup-runner/action.yml

Source group: `group-032304-0a927b650ace`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/.github/actions/setup-runner/action.yml`

### Purpose
Composite GitHub Action that prepares a CI runner for Moby test workflow jobs by loading required kernel modules and reconfiguring Docker daemon behavior (including IPv6 and experimental features) before tests run.

### Important symbols / configuration
- `runs.using: composite`: this action is a reusable multi-step shell setup block.
- Kernel module setup step:
  - `modprobe ip_vs`, `ipv6`, `ip6table_filter`
  - Reloads `overlay` with `redirect_dir=off` via `modprobe -r overlay` then `modprobe overlay redirect_dir=off`
- Docker daemon config mutation:
  - Ensures `/etc/docker/daemon.json` exists (`{}` if absent).
  - Uses `jq` merge to force:
    - `"experimental": true`
    - `"live-restore": true`
    - `"ipv6": true`
    - `"fixed-cidr-v6": "2001:db8:1::/64"`
  - Restarts Docker service.
- Diagnostic checks:
  - `./contrib/check-config.sh || true` (non-blocking)
  - `docker info` (visibility into effective daemon/runtime state)

### Dependencies
- Runner must support `sudo`, `modprobe`, `service`, `docker`, `jq`, and `bash`.
- Assumes Linux runner with loadable modules and system Docker service.
- Assumes repo contains `./contrib/check-config.sh`.

### Integration role
- Likely consumed by `.github/workflows/test.yml` jobs to normalize runner/kernel/docker state before integration/networking/container tests.
- Especially relevant for tests sensitive to overlayfs behavior and IPv6 daemon networking.

### Risks / caveats
- `modprobe -r overlay` can fail if module in use; action has no explicit fallback.
- Directly edits host `/etc/docker/daemon.json`, potentially clobbering incompatible existing config keys/values.
- Docker restart can disrupt pre-existing containers/services on shared/self-hosted runners.
- `check-config.sh` failures are ignored (`|| true`), so misconfiguration may be masked until later test failures.
- Fixed IPv6 CIDR is static; could conflict with other runner/network assumptions.

### Study notes
- This is environment-shaping infrastructure, not app logic; failures here can produce broad, hard-to-diagnose downstream test instability.
- `jq '.+{...}'` indicates additive/override merge semantics, preserving unrelated daemon settings while forcing specific keys.
- Overlay `redirect_dir=off` suggests compatibility tuning for filesystem semantics expected by Moby tests.

