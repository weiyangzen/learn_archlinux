# Research: sources/virtualization-containers/podman/pkg/machine/connection/connection_test.go

Source group: `group-034737-72ae45161e51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/pkg/machine/connection/add.go`

**Purpose**
- Adds machine-related SSH connection entries to Podman’s connection config during machine init, unless ignition is externally provided.

**Important symbols / configuration**
- `AddSSHConnectionsToPodmanSocket(...)`
  - Early-exits when `opts.IgnitionPath` is set (prints informational message, skips connection creation).
  - Builds two connections via `createConnections`: rootless (`name`) and rootful (`name-root`).
  - Reorders connection slice when `opts.Rootful` so the rootful entry is inserted first (important because first insert can become default).
  - Calls `addConnection(cons, identityPath, opts.IsDefault)`.
- `createConnections(...)`
  - Rootless URI: `/run/user/<uid>/podman/podman.sock` using provided `remoteUsername`.
  - Rootful URI: `/run/podman/podman.sock` as user `root`.
  - Host is `LocalhostIP`, port is stringified.

**Dependencies**
- Internal: `addConnection`, `makeSSHURL`, `LocalhostIP` from same package.
- External: `define.InitOptions`, `fmt`, `strconv`.

**Integration role**
- Entry point for initial machine connection registration; prepares the pair and delegates actual config mutation to `connection.go`.

**Risks / edge cases**
- Uses `fmt.Println` side-effect for ignition-path case (CLI/output coupling).
- Correct default behavior relies on insertion ordering and downstream config semantics.
- Fails if `identityPath` is empty (enforced in `addConnection`).

**Study notes**
- Rootful/rootless default selection is encoded indirectly by array order, not explicit default assignment logic alone.

---

## `sources/virtualization-containers/podman/pkg/machine/connection/connection.go`

**Purpose**
- Central connection-config mutation utilities for machine SSH endpoints: add, update ports, default switching, and removal/default re-selection.

**Important symbols / configuration**
- Build tag: `//go:build amd64 || arm64`.
- `const LocalhostIP = "127.0.0.1"`.
- `type connection { name string; uri *url.URL }`.
- `addConnection(cons, identity, isDefault)`
  - Requires non-empty `identity`.
  - Uses `config.EditConnectionConfig` transaction callback.
  - Rejects overwriting existing connection names.
  - Marks destinations as `IsMachine: true`.
  - If `isDefault && i==0`, sets default; also sets default when map is initially nil.
- `UpdateConnectionPairPort(...)`
  - Recomputes both rootless/rootful URIs and replaces their destinations (machine flag + identity).
- `UpdateConnectionIfDefault(rootful, name, rootfulName)` and `updateConnection(...)`
  - Flips default between rootless and rootful counterpart only when current default matches one side.
- `RemoveConnections(machines, names...)`
  - Deletes named connections.
  - Recomputes default via `setNewDefaultConnection`.
  - If chosen default destination is machine-backed and machine exists in `machines`, normalizes default to current rootful/rootless mode.
- `setNewDefaultConnection(...)`
  - Errors if any requested name is missing.
  - Clears default if deleted.
  - Prefers `define.DefaultMachineName` if present; else first map entry.
- `makeSSHURL(host, path, port, userName)`
  - Builds `ssh://user@host[:port]/path`, using `net.JoinHostPort` when port exists.

**Dependencies**
- External: `go.podman.io/common/pkg/config` (connection file schema + edit API), `go.podman.io/podman/v6/pkg/machine/define`.
- Stdlib: `errors`, `fmt`, `net`, `net/url`.

**Integration role**
- Low-level state manager for Podman machine connection lifecycle; likely called by machine init/start/stop/reconfigure/remove flows.

**Risks / edge cases**
- `UpdateConnectionPairPort` writes into `cfg.Connection.Connections[...]` without nil-map guard (assumes map initialized elsewhere).
- `setNewDefaultConnection` chooses “first map entry” fallback, which is non-deterministic map iteration order.
- Removal is all-or-error per name presence; partial missing names abort operation.
- Default correction in `RemoveConnections` depends on `machines` map accuracy.

**Study notes**
- Default-selection semantics are split across add-time ordering and remove-time repair logic.
- “Machine-ness” (`IsMachine`) is a key discriminator for post-removal default adjustments.

---

## `sources/virtualization-containers/podman/pkg/machine/connection/connection_test.go`

**Purpose**
- Unit tests for `makeSSHURL` construction behavior.

**Important symbols / configuration**
- `Test_makeSSHURL`
  - Case 1: no port → host unchanged.
  - Case 2: with port → host formatted via `net.JoinHostPort`.
  - Asserts full `url.URL` struct equality using `testify/assert`.

**Dependencies**
- Stdlib: `net`, `net/url`, `testing`.
- External test lib: `github.com/stretchr/testify/assert`.

**Integration role**
- Guards URL-shaping logic used by all connection creation/update paths.

**Risks / test gaps**
- No coverage for unusual inputs (empty username, IPv6 host, empty path, invalid/odd port strings).
- No tests for higher-level behaviors (`addConnection`, default switching, removal semantics).

**Study notes**
- Current tests validate deterministic URL field composition, not config mutation side effects.

