# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/slirp4netns/slirp4netns.go

Source group: `group-035609-b9e2dd116734`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/slirp4netns/const.go`
- **Purpose:** Defines package-level identity (`BinaryName`) and the public return type for `Setup()`.
- **Important symbols/configuration:** `BinaryName = "slirp4netns"` is used for helper-binary lookup; `SetupResult` returns spawned process `Pid`, selected `Subnet`, and whether `IPv6` was enabled.
- **Dependencies:** Standard library `net` for `*net.IPNet`.
- **Integration role:** This is the small API surface other Podman networking code consumes after slirp setup.
- **Risks:** Minimal; correctness depends on callers treating `Subnet` as potentially nil and `Pid` lifecycle as externally managed when no exit pipe is used.
- **Study notes:** Treat `SetupResult` as the handoff contract from setup logic to later DNS/gateway/IP derivation and teardown paths.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/slirp4netns/const_linux.go`
- **Purpose:** Linux-specific constants for slirp defaults and IPv6 tuning.
- **Important symbols/configuration:**  
  `ipv6ConfDefaultAcceptDadSysctl` (`/proc/sys/net/ipv6/conf/default/accept_dad`), `defaultMTU = 65520`, `defaultSubnet = 10.0.2.0/24`.
- **Dependencies:** Linux procfs/sysctl layout assumptions.
- **Integration role:** Feeds option defaults in parsing/setup and default IP/gateway/DNS calculations.
- **Risks:** Hardcoded procfs path and large MTU assume compatible kernel/runtime behavior.
- **Study notes:** `defaultSubnet` is the baseline used unless `cidr=` is explicitly provided.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/slirp4netns/slirp4netns.go`
- **Purpose:** Core orchestration for rootless slirp networking: parse options, probe slirp capabilities, spawn `slirp4netns`, wait for readiness, optionally configure port forwarding (slirp API socket or `rootlessport` helper), and compute derived network addresses.
- **Important symbols/configuration:**  
  `SetupOptions` (inputs for binary lookup, netns path, ports, exit pipes, pdeathsig), `networkOptions` (parsed `cidr`, `mtu`, `enable_ipv6`, `outbound_addr*`, `port_handler`, loopback policy), `slirpFeatures` (capability detection by `--help` output), `Setup()` (main entrypoint), `waitForSync()` (FD-based readiness with timeout), `SetupRootlessPortMappingViaRLK()` / `setupRootlessPortMappingViaSlirp()` (two forwarding backends), `GetIP`/`GetGateway`/`GetDNS` + `addToIP` (address derivation).
- **Dependencies:**  
  Stdlib: process/file/net/syscall/json/time/sync.  
  External: `logrus`, Podman common packages `config`, `types`, `netns`, `rootlessport`, `servicereaper`, `util`.
- **Integration role:** Sits between Podman engine config and helper binaries, translating config/CLI options into actual helper invocation and readiness guarantees; returns runtime metadata used by higher-level network status/port management.
- **Risks:**  
  Capability probing via string search on `slirp4netns --help` is brittle to upstream output changes.  
  Option parser is strict `key=value`; unknown/malformed options fail setup immediately.  
  IPv6 sysctl optimization mutates namespace sysctl and relies on goroutine timing/waitgroups; failure is only warned, not fatal.  
  `waitForSync()` uses polling and has a noted FIXME (can wait until timeout even if process already exited).  
  `addToIP()` assumes IPv4 (`To4()` indexing); unsafe if called with non-IPv4 subnet.  
  Slirp API response read is fixed-size single read (2048 bytes), assuming compact JSON reply.
- **Study notes:**  
  Port handling mode is selected by `port_handler=` (`slirp4netns` API socket vs `rootlesskit` helper).  
  Default behavior enables IPv6 and disables host loopback unless overridden.  
  Log files are created then unlinked immediately, preserving FD logging without filesystem cleanup burden.

