# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/slirp4netns/slirp4netns.go

Source group: `group-027903-c11edc975685`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/slirp4netns/const.go`

- **Purpose:** Defines package-level identity (`BinaryName`) and the public result contract for slirp setup.
- **Important symbols/configuration:**
  - `BinaryName = "slirp4netns"`: helper binary name used for lookup/execution.
  - `SetupResult`:
    - `Pid`: spawned slirp4netns process PID.
    - `Subnet *net.IPNet`: effective subnet used.
    - `IPv6 bool`: whether IPv6 mode is enabled.
- **Dependencies:** Go stdlib `net` only.
- **Integration role:** Shared API surface for callers of `Setup(...)`; consumers use `SetupResult` for lifecycle and network info.
- **Risks:** `Subnet` is a pointer and may be `nil` in misuse paths if callers ignore errors elsewhere; PID lifecycle management is external.
- **Study notes:** This file is intentionally minimal and stable; most behavior sits in `slirp4netns.go`.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/slirp4netns/const_linux.go`

- **Purpose:** Linux-specific constants for runtime defaults and IPv6 sysctl handling.
- **Important symbols/configuration:**
  - `ipv6ConfDefaultAcceptDadSysctl`: `/proc/sys/net/ipv6/conf/default/accept_dad`.
  - `defaultMTU = 65520`: aggressive high MTU default for slirp path.
  - `defaultSubnet = "10.0.2.0/24"`: canonical slirp subnet fallback.
- **Dependencies:** None (constant-only file).
- **Integration role:** Feeds default option parsing, IP derivation helpers, and temporary IPv6 DAD tuning during setup.
- **Risks:** Sysctl path assumes Linux procfs semantics; if unavailable/misconfigured, IPv6 setup optimization degrades and may warn.
- **Study notes:** Build split keeps non-Linux builds free from Linux procfs constants.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/slirp4netns/slirp4netns.go`

- **Purpose:** Core Linux implementation for launching/configuring `slirp4netns`, synchronizing readiness, and setting up rootless port forwarding (either via slirp API socket or rootlesskit helper).
- **Important symbols/configuration:**
  - Feature detection:
    - `slirpFeatures`, `checkSlirpFlags(path)` parse `slirp4netns --help` for capability gating.
  - Option parsing:
    - `networkOptions`, `parseNetworkOptions(...)` merges engine defaults + CLI overrides.
    - Supports `cidr`, `port_handler`, `allow_host_loopback`, `enable_ipv6`, `outbound_addr`, `outbound_addr6`, `mtu`.
  - Command assembly:
    - `createBasicSlirpCmdArgs(...)` enforces feature/option compatibility.
  - Main entrypoint:
    - `Setup(opts *SetupOptions)` starts process, handles `-r` ready pipe, optional `-e` exit pipe, optional `--api-socket`, readiness wait, subnet selection, and port mapping path.
  - Port mapping:
    - `SetupRootlessPortMappingViaRLK(...)` uses `rootlessport` binary and JSON config over stdin.
    - `setupRootlessPortMappingViaSlirp(...)` + `openSlirp4netnsPort(...)` send `add_hostfwd` JSON commands over unix socket.
  - Address helpers:
    - `GetIP`, `GetGateway`, `GetDNS`, `addToIP`.
    - `GetRootlessPortChildIP(...)` chooses child address from slirp subnet or network status.
  - Process/readiness utilities:
    - `waitForSync(...)`, `closeQuiet(...)`, `logrusDebugWriter`.
- **Dependencies:**
  - Internal/common packages: `config`, `netns`, `rootlessport`, `servicereaper`, `util`, `types`.
  - External logging: `github.com/sirupsen/logrus`.
  - OS/syscall primitives: pipes, proc attrs, wait4, unix sockets.
- **Integration role:**
  - Bridges Podman/Buildah rootless networking config to actual helper processes.
  - Connects container netns lifecycle with helper process lifecycle and conmon-held exit pipes.
  - Provides deterministic slirp addressing and forwarding setup used by higher network stack layers.
- **Risks:**
  - Capability detection via `--help` string matching is brittle across upstream output changes/localization.
  - `waitForSync` has a known FIXME: may wait for timeout instead of immediate exit detection.
  - Sysctl DAD toggle relies on timely goroutine synchronization; failures are downgraded to warnings.
  - Uses unlinked temp log files; diagnostics depend on still-open FD during failures.
  - Port-forward loops over protocol/ranges can fail mid-batch, leaving partial forwarding state.
- **Study notes:**
  - Two forwarding modes are central: `port_handler=slirp4netns` (API socket) vs `rootlesskit` (separate helper).
  - IPv6 enablement is strict: `outbound_addr6` requires both IPv6 support and `enable_ipv6=true`.
  - `SetupOptions` is the main contract to trace callsites (especially pipe ownership and `Pdeathsig` thread-lock assumptions).

