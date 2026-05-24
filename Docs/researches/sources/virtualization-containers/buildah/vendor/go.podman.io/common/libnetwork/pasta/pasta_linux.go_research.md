# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/pasta/pasta_linux.go

Source group: `group-027901-f68454e500ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/pasta/pasta_linux.go`

- **Purpose**
  - Implements Linux-side orchestration for launching `pasta` (user-mode networking) against a target container netns.
  - Builds CLI args from config + runtime port mappings, starts `pasta`, handles compatibility fallback, then inspects netns interfaces to return usable IP/DNS/host-mapping metadata.

- **Important symbols / configuration**
  - `SetupOptions`: input contract (`Config`, `Netns`, `Ports`, `ExtraOptions`).
  - `Setup`: main flow:
    - resolve binary via `Config.FindHelperBinary(BinaryName, true)`,
    - call `createPastaArgs`,
    - execute `pasta` (loop used only for one compatibility retry),
    - collect interface IPs inside netns,
    - emit `SetupResult` with filtered forward/map addresses by detected IP family.
  - Constants:
    - `dnsForwardOpt`, `mapGuestAddrOpt`
    - default link-local IPs: `169.254.1.1` (`--dns-forward`), `169.254.1.2` (`--map-guest-addr`).
  - `createPastaArgs`:
    - merges `containers.conf` pasta options + CLI `ExtraOptions`,
    - strips pseudo-option `--map-gw` and toggles `--no-map-gw` behavior,
    - parses explicit option presence (`-t/-u/-T/-U`, debug flags, forward/map args),
    - appends port-forward rules from `types.PortMapping`,
    - auto-adds defaults (`--dns-forward`, `--map-guest-addr`) if absent,
    - enforces explicit “none” disables for unspecified classes (`-t/-u/-T/-U`),
    - appends `--quiet` unless debug/trace requested, and `--netns`.
  - `filterIPFamily`: keeps only forward/map IPs matching actually detected IPv4/IPv6 availability.

- **Dependencies**
  - Stdlib: `net`, `os/exec`, `slices`, `strings`, `errors`, `fmt`.
  - Podman common libs:
    - `types.PortMapping` for published ports,
    - `util.IsIPv4/IsIPv6`,
    - `config.Config` (binary lookup + pasta options),
    - `netns.WithNetNSPath` for namespace-scoped interface inspection.
  - Logging: `logrus`.

- **Integration role**
  - Acts as adapter between higher-level container network setup and the external `pasta` process.
  - Produces data needed by downstream host/container name resolution logic (`resolv.conf` ordering, `host.containers.internal` mapping).

- **Risks / edge cases**
  - Compatibility fallback depends on exact stderr text (`"unrecognized option '--map-guest-addr"`), which is brittle to upstream message changes/localization.
  - Assumes the last two args are removable fallback pair; safe only because function intentionally appends map-guest default last.
  - Static link-local defaults can still conflict in unusual environments.
  - Port protocol parsing accepts only `tcp`/`udp`; any other token hard-fails setup.
  - Interface enumeration excludes IPv6 link-local on purpose; if only link-local IPv6 exists, IPv6-related returned metadata may be empty.
  - Uses `--quiet`, but non-critical pasta output still logged as info; potential log noise.

- **Study notes**
  - Verify expected `types.PortMapping` invariants (`Range`, port bounds, protocol casing) at call sites.
  - Track when minimum supported pasta version allows removing the `--map-guest-addr` fallback path.
  - Confirm how callers consume `DNSForwardIPs`/`MapGuestAddrIPs` ordering when both families are present.

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/pasta/types.go`

- **Purpose**
  - Defines minimal shared types/constants for pasta integration.

- **Important symbols / configuration**
  - `BinaryName = "pasta"`: canonical helper binary identifier used in lookup.
  - `SetupResult`:
    - `IPAddresses []net.IP`: addresses discovered in netns after setup.
    - `DNSForwardIPs []string`: addresses used for `--dns-forward` and intended resolv.conf insertion.
    - `MapGuestAddrIPs []string`: addresses for `--map-guest-addr` (host alias use-case).
    - `IPv6 bool`: whether non-link-local IPv6 connectivity/addressing was detected.

- **Dependencies**
  - Stdlib `net` only.

- **Integration role**
  - Output contract consumed by higher layers that finalize container DNS and host alias configuration.

- **Risks / edge cases**
  - Field comments imply usage expectations, but no schema/versioning guard; behavior coupling relies on caller conventions.
  - `IPv6` is derived from runtime address observation, not explicit pasta config flags.

- **Study notes**
  - Useful checkpoint: audit consumers of `SetupResult` to confirm they treat `DNSForwardIPs`/`MapGuestAddrIPs` as potentially multi-valued and family-filtered.

