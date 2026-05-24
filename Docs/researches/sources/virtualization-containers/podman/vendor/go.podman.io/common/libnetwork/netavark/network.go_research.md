# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/netavark/network.go

Source group: `group-035605-3296bd07dcd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/netavark/config.go`
- **Purpose:** Implements network CRUD/list/inspect/update logic and persists network definitions as JSON files in the netavark config directory.
- **Important symbols/config:**
  - `networkCreate`, `NetworkCreate`, `NetworkRemove`, `NetworkList`, `NetworkInspect`, `NetworkUpdate`.
  - `commitNetwork` writes `<network-name>.json`.
  - `sliceRemoveDuplicates` and DNS server add/remove validation in `NetworkUpdate`.
  - Plugin-driver detection via `builtinDrivers` + `execNetavark("create")`.
- **Dependencies:** `types.Network*`, `internal/util` (free names/subnets/interface names), `config.SubnetPool`, `stringid`, filesystem APIs, `execNetavark`.
- **Integration role:** Core control-plane layer between Podman’s network API and netavark binary; prepares input context (`Used`, subnet pools, names/interfaces), normalizes returned network, persists state.
- **Risks:**
  - `commitNetwork`: `os.MkdirAll` failure returns `nil` instead of error (likely bug; silently ignores directory creation failure).
  - Duplicate checks are O(n²) (`slices.Contains` in loops), probably acceptable at current scale.
  - Network ID collision handling depends on `getNetwork` lookup correctness and 1000-attempt cap.
- **Study notes:** Error mapping for `"network already exists"` wraps with `types.ErrNetworkExists`; default network creation path differs (`defaultNet=true` avoids persistence).

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/netavark/const.go`
- **Purpose:** Defines backend constants used across netavark integration.
- **Important symbols/config:**
  - `defaultBridgeName = "podman"` (base for bridge interface naming).
  - `defaultRootLockPath = "/run/lock/netavark.lock"` (global lock path for rootful mode).
- **Dependencies:** Consumed by `network.go`.
- **Integration role:** Centralizes naming/locking defaults to keep rootful/rootless behavior consistent.
- **Risks:** Hardcoded lock path assumes expected runtime filesystem layout/permissions.
- **Study notes:** Rootless mode overrides lock path to per-config-dir lock.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/netavark/exec.go`
- **Purpose:** Executes netavark process, streams JSON stdin/stdout, and normalizes errors/log environment.
- **Important symbols/config:**
  - `execNetavark`, `execBinary`.
  - `netavarkError` (captures JSON `"error"` and exit code).
  - `getRustLogEnv`, `NETAVARK_DNS_PORT`, `NETAVARK_FW`, optional `RUST_BACKTRACE=1`.
  - PATH augmentation to include `/usr/sbin`.
- **Dependencies:** `os/exec`, `logrus`, JSON encode/decode, process pipes.
- **Integration role:** Single execution abstraction used by create/setup/teardown/update paths; enforces consistent env and error shape.
- **Risks:**
  - Assumes netavark writes machine-readable JSON error on non-zero exit for rich decoding.
  - Pipe/EOF sequencing is carefully handled; regressions here can deadlock/hang.
- **Study notes:** Syslog mode mirrors stderr into logrus (`io.MultiWriter`) for centralized logging.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/netavark/ipam.go`
- **Purpose:** Implements host-local IPAM persistence/assignment using BoltDB.
- **Important symbols/config:**
  - Buckets: per-network bucket, per-subnet bucket, `ids` bucket mapping `containerID -> []IP`, `lastIP` cursor key.
  - `allocIPs`, `getAssignedIPs`, `deallocIPs`, `removeNetworkIPAMBucket`, `requiresIPAMAlloc`.
  - `getFreeIPFromBucket` handles range, wrap-around, gateway skip, IPv4 broadcast exclusion.
- **Dependencies:** `bbolt`, `types.NetworkOptions`, `libnetwork/util` IP helpers (`NextIP`, `PrevIP`, `Cmp`, `NormalizeIP`, `LastIPInSubnet`).
- **Integration role:** State layer coordinating IP lifecycle across setup/teardown and network deletion.
- **Risks:**
  - DB corruption/missing buckets can block teardown cleanup paths.
  - Allocation fairness is simple round-robin by `lastIP`; fragmentation and long scans possible in dense subnets.
  - `requiresIPAMAlloc` relies on `network.IPAMOptions["driver"]` string key consistency.
- **Study notes:** Design intentionally continues teardown even after IP lookup failure to avoid leaking interfaces, then tries IP deallocation best-effort.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/netavark/network.go`
- **Purpose:** Defines `netavarkNetwork` backend object, initialization, network loading/parsing/default network synthesis, and metadata reporting.
- **Important symbols/config:**
  - `netavarkNetwork` fields: config/run dirs, binaries, lock, plugin dirs, default network/subnets, rootless netns, firewall/dns/rootless port forwarder.
  - `NewNetworkInterface` builds backend from `InitConfig` and `containers.conf`.
  - `loadNetworks`, `parseNetwork`, `createDefaultNetwork`, `getNetwork`.
  - `NetworkInfo` gathers package/program versions for netavark/aardvark.
- **Dependencies:** `rootlessnetns`, `lockfile`, `unshare.UsernsEnvName`, `types`, `config`, `version`, filesystem.
- **Integration role:** Entry point/factory and in-memory source-of-truth loader with lazy reload based on config-dir mtime.
- **Risks:**
  - Reload trigger is directory mtime-based; edge cases could miss changes on some filesystems/update patterns.
  - Default network has fixed ID by design; external assumptions must tolerate this invariant.
  - `getNetwork` supports partial ID; ambiguity returns error.
- **Study notes:** Rootless detection intentionally checks re-exec env (`UsernsEnvName=done`) rather than generic rootless detection.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/netavark/run.go`
- **Purpose:** Runs setup/teardown/update operations against netavark and prepares runtime options.
- **Important symbols/config:**
  - `Setup`, `Teardown`, `execUpdate`.
  - `convertNetOpts` resolves network names to full configs and detects plugin requirement.
  - `getCommonNetavarkOptions` builds shared CLI args (`--config`, `--rootless`, `--aardvark-binary`, optional `--plugin-directory`).
  - Rootless helpers: `RunInRootlessNetns`, `RootlessNetnsInfo`.
- **Dependencies:** `types.SetupOptions/TeardownOptions/NetworkOptions`, `util.ValidateSetupOptions`, `config.RootlessPortForwarderPasta`, `logrus`.
- **Integration role:** Data-plane orchestration layer: validates options, manages IPAM lifecycle, calls netavark in normal or rootless-netns wrapper.
- **Risks:**
  - Setup allocates IPs before netavark call; relies on deferred rollback on failure.
  - Teardown continues despite IP lookup errors to avoid interface leaks; may leave IPAM inconsistency if both teardown and cleanup fail.
  - Result length check protects against partial/invalid netavark responses.
- **Study notes:** Pasta rootless mode strips `HostIP` from port mappings intentionally to match pasta splice behavior and avoid incorrect destination-IP constrained rules.

