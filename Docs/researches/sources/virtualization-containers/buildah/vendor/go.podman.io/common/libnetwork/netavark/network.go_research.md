# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/netavark/network.go

Source group: `group-027899-1c46c439673d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/netavark/config.go`

**Purpose**
- Implements network CRUD/update logic for netavark-backed networks, including validation, driver-specific create behavior, plugin driver handoff, and persistence to JSON files.

**Important symbols / configuration**
- `networkCreate(...)`: core creation pipeline (defaults, ID generation, common validation, driver dispatch, subnet/route checks, commit).
- `NetworkUpdate(...)`: only updates `NetworkDNSServers` currently; validates IP format and deduplicates.
- `createIpvlanOrMacvlan(...)`: enforces macvlan/ipvlan option and IPAM constraints.
- `validateIPAMDriver(...)`: allows `""`, `host-local`, `dhcp`, `none` (with subnet restrictions).
- Plugin helpers: `createPlugin`, `getPlugin`, `getAllPlugins`.
- Constants/options from `types` drive accepted keys (`MTUOption`, `VLANOption`, `ModeOption`, etc.).

**Dependencies**
- Internal utilities: `internalutil.CommonNetworkCreate`, `CreateBridge`, `ValidateSubnets`, `ValidateRoutes`, option parsers.
- External: `stringid.GenerateNonCryptoID`, `net.ParseIP`, filesystem ops (`os`, `filepath`), `slices`.

**Integration role**
- Acts as the control plane for persisted network definitions consumed later by setup/teardown execution (`run.go`/`exec.go`).
- Bridges user-facing API (`types.ContainerNetwork` methods) with driver-specific network construction rules.

**Risks / edge cases**
- `commitNetwork`: on `os.MkdirAll` failure returns `nil` instead of error (likely bug: silent persistence failure path).
- Network ID uniqueness loop relies on `getNetwork(id)` error semantics; partial-ID matching behavior could have edge ambiguities.
- Plugin create contract only checks name/ID/driver immutability; other fields can be altered by plugin by design.

**Study notes**
- Trace create flow in order: defaults → common validation → driver option validation → subnet/route validation → commit.
- Compare bridge-vs-vlan/unmanaged conflict logic; these branches intentionally relax subnet/bridge conflict checks.

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/netavark/const.go`

**Purpose**
- Defines backend-local constants for default bridge naming and lock path.

**Important symbols / configuration**
- `defaultBridgeName = "podman"` (used to derive default interface names).
- `defaultRootLockPath = "/run/lock/netavark.lock"` (global rootful lock file).

**Dependencies**
- None besides package usage from `network.go`.

**Integration role**
- Provides stable defaults used during backend initialization and network naming.

**Risks / edge cases**
- Hardcoded rootful lock path assumes host filesystem semantics/permissions.

**Study notes**
- Cross-check usage in `NewNetworkInterface` and `DefaultInterfaceName`.

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/netavark/exec.go`

**Purpose**
- Encapsulates process execution for `netavark` binary and external plugins, including JSON stdin/stdout protocol and structured error decoding.

**Important symbols / configuration**
- `netavarkError`: wraps exit code, decoded JSON `"error"` message, and underlying cause.
- `getRustLogEnv()`: maps logrus level to `RUST_LOG=netavark=<level>`.
- `execNetavark(...)`: composes env (`PATH`, `RUST_BACKTRACE`, `NETAVARK_DNS_PORT`, `NETAVARK_FW`) and invokes `execBinary`.
- `execBinary(...)`: pipe setup, JSON encode/decode, stderr routing, exit error decode path.

**Dependencies**
- `os/exec`, `encoding/json`, `logrus`, env/process primitives.
- Assumes netavark/plugin CLIs speak JSON over stdio for request/response/error.

**Integration role**
- Single execution chokepoint used by setup/teardown/update and plugin create paths.

**Risks / edge cases**
- On non-`ExitError` failures, returns generic wrapper; diagnostics depend on underlying error text.
- If child emits unexpected stdout on failure, strict `DisallowUnknownFields` can suppress intended error payload decoding.
- Manual pipe lifecycle is careful but sensitive to future refactors (hang risk if close ordering changes).

**Study notes**
- Follow failure branches in `execBinary` to understand user-visible error strings and exit-code exposure behavior by log level.

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/netavark/ipam.go`

**Purpose**
- Implements persistent IP allocation/deallocation via BoltDB for host-local style IPAM.

**Important symbols / configuration**
- DB schema:
  - per-network bucket
  - per-subnet bucket: `ip -> containerID` plus `lastIP`
  - `ids` bucket: `containerID -> []ip` JSON
- Core methods: `allocIPs`, `getAssignedIPs`, `deallocIPs`, `removeNetworkIPAMBucket`.
- Allocation engine: `getFreeIPFromBucket(...)` (range handling, wraparound, gateway skip).
- Gate: `requiresIPAMAlloc(...)` (only for `""`/`host-local` with subnets present).

**Dependencies**
- `go.etcd.io/bbolt`, libnetwork `util` IP helpers (`NextIP`, `PrevIP`, `Cmp`, normalization), `types`.

**Integration role**
- Supplies deterministic IP state across setup/teardown lifecycles and container restarts.

**Risks / edge cases**
- Allocation is transaction-safe but linear probing can degrade with dense/subnet exhaustion.
- Correctness depends on caller passing consistent `NetworkOptions`/container IDs.
- DB corruption or manual file tampering can break lookup/deallocation invariants.

**Study notes**
- Understand `lastIP` rollover logic; it is key to fairness and avoiding repeated low-address reuse.
- Verify behavior differences for IPv4 broadcast exclusion vs IPv6 range handling.

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/netavark/network.go`

**Purpose**
- Defines `netavarkNetwork` backend state and initialization/loading logic for network configs and default network behavior.

**Important symbols / configuration**
- `netavarkNetwork` fields: config/run dirs, binaries, firewall, plugin dirs, lock, map cache, rootless netns handle, IPAM DB path.
- `NewNetworkInterface(...)`: rootless detection via `unshare.UsernsEnvName=="done"`, lock setup, defaults from `containers.conf`, subnet parsing.
- `loadNetworks()`: modtime cache invalidation + JSON file loading/validation + fallback in-memory default network creation.
- `parseNetwork(...)`: normalizes nil maps, enforces 64-char ID, validates subnets.
- `createDefaultNetwork()`: fixed default network ID and bridge name pattern.
- `getNetwork(...)`: name or prefix-ID lookup with ambiguity check.
- `NetworkInfo()`: resolves package/program versions for netavark/aardvark binaries.

**Dependencies**
- Internal rootless netns utility, config/version packages, lockfile, logrus, network type validators.

**Integration role**
- Central backend object lifecycle; other files assume `n.networks` is loaded and guarded by `n.lock`.

**Risks / edge cases**
- Cache invalidation keyed only to config-dir modtime; unusual filesystem behaviors could miss updates.
- Default network exists in memory even if absent on disk; operationally convenient but can surprise file-based tooling.
- Prefix-ID lookup can fail with ambiguity as network count grows.

**Study notes**
- Track lock discipline: many public methods lock then call `loadNetworks()` then operate on map.
- Distinguish rootless-netns mode from generic “rootless” checks; code intentionally uses env sentinel.

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/netavark/run.go`

**Purpose**
- Runs runtime networking operations (`setup`, `teardown`, `update`) by translating high-level options into netavark CLI calls.

**Important symbols / configuration**
- `netavarkOptions`: embeds `types.NetworkOptions` plus resolved network definitions map (`network_info` JSON key).
- `Setup(...)`: validate options, allocate IPs, execute netavark setup (optionally in rootless netns), rollback IPs on failure.
- `Teardown(...)`: best-effort fetch assigned IPs, run netavark teardown, always attempt IP deallocation.
- `getCommonNetavarkOptions(...)`: `--config`, `--rootless`, `--aardvark-binary`, optional `--plugin-directory`.
- `convertNetOpts(...)`: dedup network names, resolve definitions, detect plugin requirement.
- Rootless helpers: `RunInRootlessNetns`, `RootlessNetnsInfo`.

**Dependencies**
- `execNetavark` from `exec.go`, IPAM methods from `ipam.go`, option validation from `internal/util`, `logrus`.

**Integration role**
- Runtime execution bridge between persisted network config + container request and actual host namespace wiring.

**Risks / edge cases**
- Teardown continues after IP lookup failure to avoid interface leaks; can still leave IPAM inconsistency if both teardown and dealloc fail.
- Setup enforces result count equality; mismatched plugin/binary behavior surfaces as hard error.
- Plugin option forwarding depends on newer netavark support when `needPlugin=true`.

**Study notes**
- Read with `exec.go` to understand full request/response contract and error propagation.
- Failure-handling design is intentional: prioritize cleanup and avoiding permanent IP leaks.

