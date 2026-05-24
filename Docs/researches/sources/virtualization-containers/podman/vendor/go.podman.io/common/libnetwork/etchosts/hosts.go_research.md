# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/etchosts/hosts.go

Source group: `group-035602-6fe5f673d93b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/etchosts/hosts.go`

- **Purpose:** Core `/etc/hosts` file construction and mutation logic for containers: create fresh hosts file (`New`), append entries (`Add`), conditional append for network-connect semantics (`AddIfExists`), and removal (`Remove`).
- **Important symbols/configuration:**
  - Constants: `HostContainersInternal`, `HostGateway`, `host.docker.internal`, `localhost`.
  - Data model: `HostEntry {IP, Names}` and `HostEntries`.
  - `Params` drives `New`: `BaseFile`, `ExtraHosts`, `ContainerIPs`, `HostContainersInternalIP`, `TargetFile`.
  - `parseExtraHosts` supports `name1;name2:ip` and resolves `host-gateway` to `HostContainersInternalIP`.
  - `parseHostsFile` strips comments/whitespace, ignores lines with fewer than 2 fields, and tolerates missing default base hosts file.
- **Dependencies:** stdlib (`os`, `bufio`, `strings`, `slices`, etc.) plus `go.podman.io/common/pkg/config` for `DefaultHostsFile`.
- **Integration role:** Implements Podman’s effective host-entry merge policy:
  - Order in `New`: extra hosts, base-file entries, then container/system entries.
  - Always injects localhost IPv4/IPv6 entries.
  - Adds `host.containers.internal`/`host.docker.internal` when host internal IP is known.
  - Prevents overriding user-provided names by deduping on hostname before adding container/system names.
- **Risks/edge cases:**
  - No concurrency protection; callers must serialize writes.
  - `Add`/`Remove` are non-atomic by design (inode preservation for bind mounts), so partial-write risk exists.
  - Name-based dedupe can retain conflicting IP mappings if same hostname appears with different IPs.
  - No strict IP validation; malformed IP strings can be written as-is.
  - `AddIfExists` intentionally writes duplicates once any expected entry matches (by IP + any one name).
- **Study notes:** Key behavioral pivots are `checkIfEntryExists` (partial-match semantics), `addEntriesIfNotExists` (name ownership protection), and `formatLine` (canonical output format).

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/etchosts/ip.go`

- **Purpose:** Selects the IP backing `host.containers.internal` and derives network-based host entries.
- **Important symbols/configuration:**
  - `HostContainersInternalOptions` inputs include config, network status, interface, exclusion list, preferred IP, and host-network flag.
  - `GetHostContainersInternalIP` priority:
    1. `containers.conf` override (`none` disables, explicit value wins).
    2. Auto mode + gvproxy machine: DNS resolve `host.containers.internal` (cached via `sync.OnceValue`).
    3. Host netns: `127.0.0.1`.
    4. `PreferIP`.
    5. Rootless: `util.GetLocalIPExcluding`.
    6. Rootful bridge networks: prefer IPv4 gateway, fallback IPv6 gateway.
    7. Final fallback: local IP excluding list.
  - `GetNetworkHostEntries` emits host entries for all subnet interface IPs with supplied names.
- **Dependencies:** `net`, `sync`, `logrus`, `types`, `util`, `config`, `machine`, `unshare`.
- **Integration role:** Feeds `hosts.go` with resolved host-internal IP and per-network entries used during container start/connect.
- **Risks/edge cases:**
  - `opts.Conf` must be non-nil (documented), otherwise panic risk.
  - Non-deterministic map iteration over `NetStatus` can change which eligible gateway is selected first.
  - `sync.OnceValue` caches first DNS result/errors for process lifetime; no refresh if environment changes.
  - Wrapper comment notes nil `networkInterface` with non-nil `netStatus` can panic.
- **Study notes:** Behavior is strongly environment-sensitive (rootless/rootful, machine gvproxy, bridge driver inspection); test matrix should include each branch.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/etchosts/util.go`

- **Purpose:** Resolves which base hosts file to use before generating container `/etc/hosts`.
- **Important symbols/configuration:**
  - `GetBaseHostFile(confValue, imageRoot)` supports:
    - `""` -> `config.DefaultHostsFile`
    - `"none"` -> no base file (`""`)
    - `"image"` -> image-root `/etc/hosts` via secure path join
    - other -> literal custom path
- **Dependencies:** `github.com/cyphar/filepath-securejoin` and `go.podman.io/common/pkg/config`.
- **Integration role:** Configuration adapter used upstream to supply `Params.BaseFile` into host-file generation.
- **Risks/edge cases:**
  - `"image"` path resolution depends on valid `imageRoot`; errors propagate.
  - Unrecognized/typo values are treated as literal paths (may fail later at open/read time).
- **Study notes:** `securejoin` use is the key safety mechanism here, preventing symlink/path traversal issues when targeting image filesystem paths.

