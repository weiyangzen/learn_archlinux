# Research: sources/virtualization-containers/podman/cmd/podman/networks/disconnect.go

Source group: `group-034577-5e83e0a3a6aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/cmd/podman/networks/connect.go`
- **Purpose:** Implements `podman network connect`, attaching one container to one network with optional static addressing metadata.
- **Important symbols/config:** `networkConnectCommand`, global `networkConnectOptions`, temp globals `ipv4`, `ipv6`, `macAddress`; flags `--alias`, `--ip`, `--ip6`, `--mac-address`.
- **Dependencies:** Cobra CLI wiring; `registry.ContainerEngine().NetworkConnect`; `entities.NetworkConnectOptions`; `types.HardwareAddr` for MAC conversion.
- **Integration role:** Command-layer adapter from CLI args/flags into domain `NetworkConnect` API call (`args[0]=network`, `args[1]=container`).
- **Risks/edge cases:** Global mutable option/flag vars can retain state if command object reused in-process; static IPs appended from both v4/v6 with no family cross-check at this layer; MAC parse errors surface directly.
- **Study notes:** Good file to map CLI-to-domain data flow patterns used by sibling network subcommands.

### `sources/virtualization-containers/podman/cmd/podman/networks/create.go`
- **Purpose:** Implements `podman network create` with driver, IPAM, subnet/range/gateway/route, DNS, labels/options handling.
- **Important symbols/config:** `networkCreateOptions`; flags like `--driver`, `--opt`, `--subnet`, `--gateway`, `--ip-range`, `--route`, `--ipam-driver`, `--disable-dns`, `--ignore`, `--dns`, `--internal`.
- **Dependencies:** `types.Network` model; `parse.GetAllLabels` (used for both labels and driver opts); `types.ParseCIDR`; `util.FirstIPInSubnet`/`LastIPInSubnet`; `registry.ContainerEngine().NetworkCreate`.
- **Integration role:** Richest network CLI constructor; normalizes legacy/driver-specific input (`macvlan`/`ipvlan` `parent` option into `NetworkInterface`) before handing off to backend.
- **Risks/edge cases:** Validation is mostly count/parse based (no deep semantic checks here); route parser allows optional metric but loose CSV split; `--gateway/--ip-range` rejected without `--subnet`; IPAM driver only set if flag explicitly changed.
- **Study notes:** `parseRoute` and `parseRange` are reusable parsing references for other networking flags; this file defines most user-facing network-create behavior.

### `sources/virtualization-containers/podman/cmd/podman/networks/disconnect.go`
- **Purpose:** Implements `podman network disconnect`, removing a container from a network.
- **Important symbols/config:** `networkDisconnectOptions` with `--force`; `networkDisconnectCommand`.
- **Dependencies:** Cobra + pflag; `registry.ContainerEngine().NetworkDisconnect`; `entities.NetworkDisconnectOptions`.
- **Integration role:** Minimal wrapper mapping `NETWORK CONTAINER` into backend disconnect call.
- **Risks/edge cases:** Same global options pattern; force semantics deferred to engine.
- **Study notes:** Mirrors `connect.go` structure closely, useful for symmetry checks.

### `sources/virtualization-containers/podman/cmd/podman/networks/exists.go`
- **Purpose:** Implements `podman network exists` as an exit-code probe.
- **Important symbols/config:** `networkExistsCommand`; exit code set to `1` when response is false.
- **Dependencies:** `registry.ContainerEngine().NetworkExists`; `registry.SetExitCode`.
- **Integration role:** Script-friendly existence check without formatted payload output.
- **Risks/edge cases:** Relies on caller reading process exit status; backend errors still returned as command errors.
- **Study notes:** Good example of Podman command that signals state primarily via exit code, not stdout.

### `sources/virtualization-containers/podman/cmd/podman/networks/inspect.go`
- **Purpose:** Implements `podman network inspect` with optional Go-template/JSON formatting.
- **Important symbols/config:** `inspectOpts *entities.InspectOptions`; `--format`; sets `inspectOpts.Type = common.NetworkType`.
- **Dependencies:** Shared `inspect.Inspect` dispatcher; autocomplete against `entities.NetworkInspectReport`.
- **Integration role:** Thin type-specific front-end to generic inspect subsystem.
- **Risks/edge cases:** Global pointer reused across invocations; behavior largely inherited from shared inspect package.
- **Study notes:** Central place to trace how network inspect plugs into broader object-inspection architecture.

### `sources/virtualization-containers/podman/cmd/podman/networks/list.go`
- **Purpose:** Implements `podman network ls/list` with quiet, JSON, and template/table output modes.
- **Important symbols/config:** `networkListOptions`, `filters`, `noTrunc`; flags `--format`, `--quiet`, `--no-trunc`, `--filter`, `--noheading`; `ListPrintReports` with `Labels()` and `ID()`.
- **Dependencies:** `registry.ContainerEngine().NetworkList`; `parse.FilterArgumentsIntoFilters`; report framework (`go.podman.io/common/pkg/report`); shared JSON library from package scope.
- **Integration role:** Presentation-heavy command translating raw `[]types.Network` into deterministic sorted output and multiple renderers.
- **Risks/edge cases:** `ID()` slices string (`n.Network.ID[:length]`) assuming sufficient ID length; global `noTrunc` affects rendering state; formatting behavior depends on report parser defaults.
- **Study notes:** Key file for output UX conventions and template/report plumbing patterns in Podman CLI.

### `sources/virtualization-containers/podman/cmd/podman/networks/network.go`
- **Purpose:** Defines the root `podman network` command and shared package-level wiring.
- **Important symbols/config:** `networkCmd`; package-global `json = registry.JSONLibrary()`; `containerConfig = registry.PodmanConfig().ContainersConfDefaultsRO`.
- **Dependencies:** Command registry and validation (`validate.SubCommandExists`).
- **Integration role:** Parent command registration and shared globals consumed by subcommands (e.g., JSON marshal lib, stop timeout defaults).
- **Risks/edge cases:** Package-level mutable/shared state patterns require care in tests or embedded usage.
- **Study notes:** Start here when mapping command tree structure and shared network command context.

### `sources/virtualization-containers/podman/cmd/podman/networks/prune.go`
- **Purpose:** Implements `podman network prune`, with optional confirmation prompt and filters.
- **Important symbols/config:** `force` (`-f`) skips prompt; `filter` array; `networkPruneOptions`.
- **Dependencies:** stdin prompt via `bufio`; filter parsing; `registry.ContainerEngine().NetworkPrune`; result rendering via `utils.PrintNetworkPruneResults`.
- **Integration role:** Destructive cleanup command that bridges user confirmation + backend prune + standardized prune output.
- **Risks/edge cases:** Prompt logic indexes first character (`strings.ToLower(answer)[0]`) and assumes non-empty input; non-`y` exits silently with nil error.
- **Study notes:** Important for understanding Podman’s interactive safety guard patterns in destructive commands.

### `sources/virtualization-containers/podman/cmd/podman/networks/reload.go`
- **Purpose:** Implements `podman network reload`, recreating container firewall/network rules.
- **Important symbols/config:** ABI-mode annotation; options `--all` and `--latest`; custom arg validator allows IDs/files/latest patterns.
- **Dependencies:** `registry.ContainerEngine().NetworkReload`; `utils.OutputErrors` aggregator.
- **Integration role:** Operational maintenance command for runtime networking refresh; prints successful container IDs while aggregating per-container failures.
- **Risks/edge cases:** Mixed success/failure behavior requires callers to inspect aggregated error output; scope semantics depend on `--all/--latest/args` combination validated elsewhere.
- **Study notes:** Shows partial-failure handling style where command may process many targets and report composite errors.

### `sources/virtualization-containers/podman/cmd/podman/networks/rm.go`
- **Purpose:** Implements `podman network rm/remove` with force-removal and optional stop timeout.
- **Important symbols/config:** `networkRmOptions` (`--force`), `--time` guarded by force, `setExitCode` mapping (`no such network` => 1, `in use` => 2).
- **Dependencies:** `registry.ContainerEngine().NetworkRm`; libpod error constants (`define.ErrNoSuchNetwork`, `define.ErrNetworkInUse`); `utils.OutputErrors`.
- **Integration role:** Deletion workflow with nuanced force/idempotency behavior and explicit exit-code policy for automation.
- **Risks/edge cases:** Error matching uses both `errors.Is` and string contains (backend wrapping variability); timeout converted to `uint` only when flag changed.
- **Study notes:** Critical for scripting semantics: force suppresses missing-network errors both top-level and per-item.

### `sources/virtualization-containers/podman/cmd/podman/networks/update.go`
- **Purpose:** Implements `podman network update` for DNS server additions/removals on existing networks.
- **Important symbols/config:** `networkUpdateOptions` fields `AddDNSServers` (`--dns-add`) and `RemoveDNSServers` (`--dns-drop`).
- **Dependencies:** `registry.ContainerEngine().NetworkUpdate`; Cobra/completion.
- **Integration role:** Targeted mutator command with narrow scope compared to create/rm; prints network name on success.
- **Risks/edge cases:** No local conflict/duplication validation between add/drop lists; backend owns final validation and mutation behavior.
- **Study notes:** Useful entry point for understanding which network properties are mutable post-create in current CLI surface.

