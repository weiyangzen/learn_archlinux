# Research: sources/virtualization-containers/moby/daemon/libnetwork/support/support.sh

Source group: `group-032600-3e1bc5fadcf9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/libnetwork/support/Dockerfile`
- **Purpose**: Builds a privileged troubleshooting container for Docker/libnetwork diagnostics.
- **Important symbols/config**:
  - Base image: `docker:18-dind`.
  - Adds Alpine `edge/main` and `edge/testing` repositories.
  - Installs network/debug tooling: `util-linux`, `bridge-utils`, `iptables`, `iproute2`, `ipvsadm`, `conntrack-tools`, `jq`, `bash`.
  - Copies `*.sh` into `/bin`, default command `CMD /bin/run.sh`.
- **Dependencies**: Docker-in-Docker base, Alpine package repos, shell scripts present at build time.
- **Integration role**: Runtime wrapper image that provides required binaries for `support.sh` and entrypoint orchestration via `run.sh`.
- **Risks**:
  - `docker:18-dind` is very old; behavior may diverge from modern engines.
  - Pulling from Alpine `edge` reduces reproducibility and may introduce package churn.
  - `COPY *.sh` can accidentally include unintended scripts.
- **Study notes**:
  - Confirm whether tooling still matches current libnetwork diagnostics expectations.
  - Consider pinning versions or moving to a maintained base for consistent output.

## `sources/virtualization-containers/moby/daemon/libnetwork/support/README`
- **Purpose**: One-line invocation example for the diagnostics container.
- **Important symbols/config**:
  - Requires `/var/run` bind mount, `--network host`, and `--privileged`.
  - Example image tag: `dockereng/network-diagnostic:support.sh`.
- **Dependencies**: Host Docker socket and host networking privileges.
- **Integration role**: Operator-facing run instruction for collecting node/network state.
- **Risks**:
  - Image name/tag may be stale or environment-specific.
  - `--privileged` + host network grants broad host access.
- **Study notes**:
  - Validate that example aligns with actual built/published image for this repo.

## `sources/virtualization-containers/moby/daemon/libnetwork/support/run.sh`
- **Purpose**: Entry script that refreshes `support.sh` from upstream before execution.
- **Important symbols/config**:
  - Downloads from `https://raw.githubusercontent.com/docker/libnetwork/master/support/support.sh`.
  - On success: replace local `support.sh` and `chmod +x`.
  - On failure: fallback to bundled version.
- **Dependencies**: `wget`, outbound network access to GitHub, writable working directory.
- **Integration role**: Keeps diagnostics logic close to upstream without rebuilding image.
- **Risks**:
  - Non-reproducible behavior across runs (script can change upstream).
  - No integrity pin/checksum/signature.
  - `master` branch dependency can break unexpectedly.
- **Study notes**:
  - Useful for rapid support updates, but weak for controlled incident forensics due to drift.

## `sources/virtualization-containers/moby/daemon/libnetwork/support/support.sh`
- **Purpose**: Collects host, overlay network namespace, and container network diagnostics; prints summary and optional SSD consistency checks.
- **Important symbols/config**:
  - Flag parsing: `-s` enables `SSD=true`.
  - Tool env overrides: `DOCKER`, `NSENTER`, `BRIDGE`, `IPTABLES`, `IPVSADM`, `IP`, `SSDBIN`, `JQ`.
  - Paths/counters: `NSDIR=/var/run/docker/netns`, `networks`, `containers`, `ip_overlap`.
  - Functions:
    - `die()` (defined but not used).
    - `echo_and_run()` logs command and executes via `eval`.
    - `check_ip_overlap()` scans `EndpointIP|VIP` duplicates.
  - Feature detection: `docker network inspect --verbose` support check.
  - Main data collection:
    - Host iptables/routes/addresses.
    - Overlay networks + `ingress_sbox` namespace details.
    - Per-netns bridge FDB, iptables tables, IPVS state.
    - Per-container inspect + netns routing/neigh/iptables/IPVS for running containers.
    - Optional `ssd` checks per overlay network.
- **Dependencies**: Linux namespaces, Docker daemon/socket access, privileged capabilities, iptables/ipvs tooling, jq, bash process substitution.
- **Integration role**: Core diagnostics payload used by support container to snapshot libnetwork dataplane/control-plane state.
- **Risks**:
  - Requires high privileges and host visibility; strong security exposure if misused.
  - Uses `eval` in `echo_and_run`; command-construction safety depends on inputs.
  - `check_ip_overlap()` ignores its argument and reads global `inspect_output`, making behavior implicit.
  - Several unquoted expansions may behave poorly on unexpected whitespace/null values.
  - Output volume is high; can be noisy on large clusters.
- **Study notes**:
  - Script is operationally oriented: broad capture over strict error handling.
  - The `--verbose` capability probe suggests compatibility across Docker versions.
  - Summary counters help quick triage (`processed networks`, `IP overlap`, `running containers`).

