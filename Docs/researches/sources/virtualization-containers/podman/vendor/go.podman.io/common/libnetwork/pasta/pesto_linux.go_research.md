# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/pasta/pesto_linux.go

Source group: `group-035607-8d8df6d288a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/pasta/pasta_linux.go`

- **Purpose:** Starts and configures `pasta` for container netns connectivity, builds CLI args from config/CLI/port mappings, handles compatibility fallback for older `pasta`, and returns resolved in-netns IP metadata for later host/DNS integration.
- **Important symbols/config:**
  - `SetupOptions` (`Config`, `Netns`, `Ports`, `ExtraOptions`) is the input contract.
  - `Setup()` is the orchestration path: binary lookup, arg construction, process launch, fallback retry, netns address discovery, result assembly.
  - `createPastaArgs()` composes arguments, applies defaults (`--dns-forward 169.254.1.1`, `--map-guest-addr 169.254.1.2`, `--no-map-gw`, `--quiet`, `-t/-u/-T/-U none`).
  - `filterIPFamily()` keeps DNS/map-guest IPs aligned to active IPv4/IPv6 families.
  - Compatibility guard: on exit code `1` with `unrecognized option '--map-guest-addr'`, removes default map-guest args and retries once.
- **Dependencies:** `config.FindHelperBinary`, `types.PortMapping`, `util.IsIPv4/IsIPv6`, `netns.WithNetNSPath`, `logrus`, `os/exec`, `net`.
- **Integration role:** Core setup path for rootless/rootful networking using `pasta`; exports `SetupResult` values used to populate container DNS and `host.containers.internal` behavior.
- **Risks/edge cases:**
  - Port protocol parser errors on unsupported protocols; caller must sanitize mappings.
  - Fallback logic assumes last two args are default map-guest pair; fragile if future arg ordering changes.
  - `--quiet` still may emit output; current logging treats it as info-level noise.
  - IPv6 link-local addresses intentionally excluded from `IPAddresses`; avoids unusable `/etc/hosts` entries but may surprise consumers expecting all addresses.
- **Study notes:** Track semantics of `--map-gw` pseudo-option handling (removed pre-exec, influences `--no-map-gw`), and understand why default forwarding addresses are link-local and family-filtered post netns inspection.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/pasta/pesto_linux.go`

- **Purpose:** Dynamically updates forwarding rules on an already-running `pasta` instance via `pesto` control socket (`-c` model), mainly for incremental container lifecycle updates.
- **Important symbols/config:**
  - `PestoBinaryName = "pesto"`.
  - `PestoAddPorts()` validates socket and applies `--add`.
  - `PestoDeletePorts()` applies `--delete`; no-op when socket missing.
  - `pestoModifyPorts()` resolves binary, converts mappings to CLI args, executes command.
  - `portMappingsToPestoArgs()` translates `types.PortMapping` to `-t/-u` rules; expands empty `HostIP` to dual-stack binds (`0.0.0.0/` and `[::]/`).
- **Dependencies:** `config.FindHelperBinary`, `types.PortMapping`, `os/exec`, `logrus`, `strings`.
- **Integration role:** Runtime port-forward mutator for rootless bridge flows; complements static startup behavior from `pasta_linux.go` by avoiding full network teardown/recreate.
- **Risks/edge cases:**
  - SCTP/other protocols fail conversion (`unsupported protocol`) despite top comment saying “silently skipped”; behavior mismatch worth reconciling.
  - Treats `Range==0` as `1`; callers relying on explicit zero semantics should verify.
  - IPv6 host IP detection is string-colon based; valid for typical literals but not strict parser-based validation.
  - Any `pesto` stderr/stdout on failure is surfaced, but success output is only debug-logged.
- **Study notes:** Confirm CLI contract of final positional `socketPath` and whether idempotency guarantees are from `pesto` itself; align comment/docs with actual unsupported-protocol error behavior.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/pasta/types.go`

- **Purpose:** Defines shared constants and result structure for `pasta` setup.
- **Important symbols/config:**
  - `BinaryName = "pasta"` used for helper binary resolution.
  - `SetupResult` fields: `IPAddresses`, `DNSForwardIPs`, `MapGuestAddrIPs`, `IPv6`.
- **Dependencies:** Go `net` package (`net.IP`).
- **Integration role:** Data handoff object from setup logic to higher-level networking code that writes resolver/hosts content and tracks protocol-family availability.
- **Risks/edge cases:** Comments contain minor naming inconsistencies (`DNSForwardIP` singular in comment vs field plural), which can confuse downstream expectations.
- **Study notes:** `SetupResult` is intentionally minimal and transport-oriented; consumers should not infer interface names or route state from it.

