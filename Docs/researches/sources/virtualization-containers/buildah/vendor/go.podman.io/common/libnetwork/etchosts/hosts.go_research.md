# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/etchosts/hosts.go

Source group: `group-027896-0e0da8fa3273`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/etchosts/hosts.go`

- **Purpose**: Implements `/etc/hosts` lifecycle operations for containers: create (`New`), append (`Add`), conditional append (`AddIfExists`), and remove (`Remove`), plus parsing/formatting helpers.
- **Important symbols/configuration**:
  - `HostEntry{IP, Names}` and `HostEntries` are the core data model.
  - `Params` controls creation flow: `BaseFile`, `ExtraHosts`, `ContainerIPs`, `HostContainersInternalIP`, `TargetFile`.
  - Constants: `HostContainersInternal`, `HostGateway`, `host.docker.internal`, `localhost`.
  - `parseExtraHosts()` supports `name1;name2:ip` and replaces `host-gateway` with `HostContainersInternalIP`.
  - `newHost()` always seeds localhost entries (`127.0.0.1`, `::1`) and optionally `host.containers.internal` + `host.docker.internal`.
  - `parseHostsFile()` strips comments/whitespace and tolerates missing default hosts file (`config.DefaultHostsFile`).
- **Dependencies**:
  - Standard libs: `os`, `bufio`, `strings`, `slices`, `io`.
  - Podman common config: `go.podman.io/common/pkg/config`.
- **Integration role**:
  - Used by container/network orchestration to materialize container-visible hosts mapping while trying not to override user-provided names.
  - `AddIfExists()` supports podman network connect behavior where duplicate hostnames across network IPs are intentional.
- **Risks/edge cases**:
  - `Add`/`Remove` are explicitly non-atomic (inode preservation for bind mounts), so concurrent writers can race.
  - `Remove` match semantics are broad: same IP + any one matching hostname removes full line.
  - Parsing discards comments and original formatting; rewrite paths lose manual formatting details.
  - `AddIfExists` checks only one matching expected entry, then appends all `newEntries`.
- **Study notes**:
  - Dedup logic is name-based (`addEntriesIfNotExists`), not IP-based.
  - Creation order is user/base entries first, container-derived entries second (only for free names).
  - Good file to trace when debugging `host.containers.internal` or duplicate-hostname behavior.

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/etchosts/ip.go`

- **Purpose**: Determines the IP to bind to `host.containers.internal` and builds host entries from runtime network status.
- **Important symbols/configuration**:
  - `HostContainersInternalOptions` drives selection: config, net status/interface, exclude list, preferred IP, host-net mode.
  - `GetHostContainersInternalIP()` priority:
    1. `containers.conf` explicit value (except `""` auto / `"none"` disable),
    2. gvproxy-machine DNS lookup (cached once) when auto mode,
    3. host network => `127.0.0.1`,
    4. `PreferIP`,
    5. rootless local IP excluding list,
    6. rootful bridge gateway (prefer IPv4, fallback IPv6),
    7. final local IP fallback.
  - `GetHostContainersInternalIPExcluding()` is a convenience wrapper.
  - `GetNetworkHostEntries()` emits one `HostEntry` per subnet IP in `netStatus`.
- **Dependencies**:
  - Networking/runtime: `net`, `sync`, `unshare`, `types.ContainerNetwork`, `util`.
  - Environment/config: `config`, `machine`, logging via `logrus`.
- **Integration role**:
  - Supplies the host-side IP used by `hosts.go` generation and extra-host substitutions (`host-gateway` path).
  - Couples runtime network inspection with container hostfile population.
- **Risks/edge cases**:
  - Comment warns: invalid `netStatus`/`networkInterface` combinations can panic in wrapper usage scenarios.
  - Iteration over `map` (`NetStatus`) is non-deterministic; if multiple eligible bridge gateways exist, chosen gateway can vary.
  - gvproxy resolution failures degrade to warning + empty string; downstream behavior depends on callers.
- **Study notes**:
  - Rootless/rootful paths diverge significantly; rootless avoids bridge-gateway inspection.
  - `sync.OnceValue` memoizes DNS result for process lifetime, including failure outcome.

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/etchosts/util.go`

- **Purpose**: Resolves which base hosts file should seed container host generation.
- **Important symbols/configuration**:
  - `GetBaseHostFile(confValue, imageRoot)` interprets `containers.conf`-style values:
    - `""` => `config.DefaultHostsFile`,
    - `"none"` => disable base file (`""`),
    - `"image"` => `<imageRoot>/etc/hosts` via secure join,
    - otherwise => literal path from config.
- **Dependencies**:
  - `github.com/cyphar/filepath-securejoin` for symlink-safe path resolution.
  - `go.podman.io/common/pkg/config` for default hosts path.
- **Integration role**:
  - Feeds `Params.BaseFile` used by `hosts.go` creation flow.
  - Encapsulates config interpretation and path safety in one utility.
- **Risks/edge cases**:
  - `"image"` mode depends on valid `imageRoot`; secure join errors are surfaced.
  - Arbitrary custom path is accepted as-is (trusts upstream config validation/policy).
- **Study notes**:
  - Security-sensitive part is specifically the `"image"` branch; `SecureJoin` avoids traversal/symlink surprises when resolving `/etc/hosts` inside image root.

