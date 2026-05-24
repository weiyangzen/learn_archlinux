# Research: sources/virtualization-containers/moby/daemon/network/network_mode_windows.go

Source group: `group-032627-a5135786b772`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/network/filter.go`

**Purpose**  
Implements network filtering logic for `docker network ls`-style listing and prune selection, including argument validation and per-network match evaluation.

**Important symbols / config**
- `acceptedFilters`: allowed keys for general listing (`dangling`, `driver`, `id`, `label`, `name`, `scope`, `type`).
- `pruneFilters`: stricter allowed keys for prune (`label`, `label!`, `until`).
- `Filter`: stateful matcher around `filters.Args`, with flags:
  - `filterByUse`, `danglingOnly` for attachment/predefined checks.
  - `until` cutoff time.
  - `IDAlsoMatchesName` compatibility toggle.
- `FilterNetwork` interface: minimum network data surface needed by matcher.
- `NewFilter`, `NewPruneFilter`, `newFilter`: validate and normalize args; parse `dangling`, `type`, `until`.
- `Matches`: central predicate.
- `matchesUse`, `matchesType`, `validateNetworkTypeFilter`.

**Dependencies**
- `daemon/internal/filters` for generic filter parsing/matching.
- `daemon/internal/timestamp` for `until` parsing (supports relative/absolute forms).
- `errdefs.InvalidParameter` for API-shaped validation errors.
- `IsPredefined()` from `network_mode*.go`.

**Integration role**
- Shared filtering primitive likely consumed by daemon network list/prune handlers.
- `NewPruneFilter` enforces prune-specific contract and injects implicit dangling behavior (`filterByUse=true`, `danglingOnly=true`).

**Risks / behavior edges**
- `matchesType` returns on first recognized type; with multiple `type` values, order can change outcome (not an OR across all values).
- `IDAlsoMatchesName` can broaden `id` search unexpectedly if callers toggle it.
- `until` uses `time.Now()` at parse time for relative timestamps; results are time-sensitive.
- List filter intentionally rejects `label!`/`until`; prune filter rejects non-prune keys.

**Study notes**
- Read alongside call sites to confirm when `IDAlsoMatchesName` is enabled.
- Compare `matchesUse` and `matchesType` semantics with CLI/API docs for multi-value filters.

---

## `sources/virtualization-containers/moby/daemon/network/filter_test.go`

**Purpose**  
Table-driven unit coverage for filter construction and matching behavior on Unix builds.

**Important symbols / config**
- `mockFilterNetwork`: test double implementing `FilterNetwork`.
- Fixture `networks`: mixes predefined/custom networks, scopes, labels, attachments, and created timestamps.
- Test matrix covers:
  - Valid/invalid key handling.
  - `dangling`, `driver`, `name`, `id`, `scope`, `type`, `label`.
  - Prune-only behaviors (`label!`, `until`, implicit dangling).
  - `IDAlsoMatchesName` compatibility mode.

**Dependencies**
- `gotest.tools/v3/assert`, `cmp` for assertions.
- API network constants (`host`, `bridge`, `none`) and internal `filters.Args`.

**Integration role**
- Locks down current filter contract and error messages.
- Acts as regression guard for API-level filtering semantics.

**Risks / test gaps**
- No explicit case for multiple `type` values (possible order-sensitive behavior in `matchesType`).
- Uses `time.Local` fixtures; usually stable, but timezone-sensitive expectations can be subtle.
- No concurrency tests for filter object usage (likely fine, object is value-based).

**Study notes**
- Useful spec source: shows that list mode rejects `until` and `label!`, prune mode rejects `id`.
- Confirms prune includes implicit dangling filtering even with empty args.

---

## `sources/virtualization-containers/moby/daemon/network/network_mode.go`

**Purpose**  
Platform-neutral façade exposing daemon default network name and predefined-network classification.

**Important symbols / config**
- `DefaultNetwork`: exported constant aliasing OS-specific `defaultNetwork`.
- `IsPredefined(network string)`: exported helper delegating to OS-specific `isPreDefined`.

**Dependencies**
- Build-tag-selected implementations in `network_mode_unix.go` / `network_mode_windows.go`.

**Integration role**
- Central dependency for filter logic (`matchesUse`, `matchesType`) and potentially other network classification paths.

**Risks**
- Inline TODO notes cross-platform alignment concerns; predefined semantics differ by OS.

**Study notes**
- Treat this as boundary layer; real behavior is in build-specific files.

---

## `sources/virtualization-containers/moby/daemon/network/network_mode_unix.go`

**Purpose**  
Unix-specific definition of default network and predefined-network detection.

**Important symbols / config**
- `defaultNetwork = network.NetworkBridge`.
- `isPreDefined`: true for `bridge`, `host`, `none`, or `default` network modes.

**Dependencies**
- `api/types/container` (`NetworkMode` helpers).
- `api/types/network` constants.

**Integration role**
- Drives Unix behavior for “builtin/custom” filter type and dangling-use logic.

**Risks**
- Inclusion of `IsDefault()` may classify additional aliases as predefined; verify intended mapping in `NetworkMode` implementation.

**Study notes**
- Check container `NetworkMode` helper methods to understand exact string equivalence/alias handling.

---

## `sources/virtualization-containers/moby/daemon/network/network_mode_windows.go`

**Purpose**  
Windows-specific default network and predefined classification.

**Important symbols / config**
- `defaultNetwork = network.NetworkNat`.
- `isPreDefined`: any mode that is **not** user-defined is considered predefined.

**Dependencies**
- `api/types/container` / `api/types/network`.

**Integration role**
- Windows branch of same classification contract used by shared filter logic.

**Risks**
- Broader predicate (`!IsUserDefined`) may diverge significantly from Unix predefined set; behavior differences are expected but can surprise cross-platform tooling/tests.

**Study notes**
- Compare `IsUserDefined()` semantics against Unix `IsBridge/IsHost/IsNone/IsDefault` for parity decisions.

---

## `sources/virtualization-containers/moby/daemon/network/settings.go`

**Purpose**  
Defines daemon-side network settings persistence structures and a synchronized attachment-to-load-balancer-IP store.

**Important symbols / config**
- `Settings`: container network runtime/persisted state (`SandboxID`, `Networks`, `Ports`, `Service`, `HasSwarmEndpoint`).
- `EndpointSettings`: wraps API `EndpointSettings` with daemon-internal persisted fields:
  - `IPAMOperational`
  - `DesiredMacAddress`
- `AttachmentStore` with methods:
  - `ResetAttachments(map[string]string)` parse CIDRs and replace map.
  - `ClearAttachments()`
  - `GetIPForNetwork(networkID)`.

**Dependencies**
- `net` for `IP`/`ParseCIDR`.
- `sync.Mutex` for thread safety.
- API `networktypes`, cluster `ServiceConfig`.
- `pkg/errors` for wrapped parse errors.

**Integration role**
- Data model bridge between daemon internals and API-exposed structures.
- `AttachmentStore` supports swarm/load-balancer endpoint resolution per network ID.

**Risks**
- `ResetAttachments` clears all mappings first; a single bad CIDR wipes/reinitializes state.
- Returned `net.IP` is a slice reference; callers can mutate shared underlying bytes.
- Uses `Mutex` (not `RWMutex`), so read-heavy contention may grow under scale.

**Study notes**
- Track where `AttachmentStore` is instantiated to confirm initialization lifecycle and mutation expectations.
- Audit callers for defensive copying of `net.IP` if immutability is required.

