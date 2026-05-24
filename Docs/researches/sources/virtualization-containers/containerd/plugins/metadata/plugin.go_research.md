# Research: sources/virtualization-containers/containerd/plugins/metadata/plugin.go

Source group: `group-028573-04e9bc53d0ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/plugins/metadata/plugin.go`

### Purpose
Registers and initializes containerd’s `MetadataPlugin` implementation backed by BoltDB (`ID: "bolt"`). It wires metadata DB startup to content store, event publisher, and snapshotters, then returns an initialized `metadata.DB`.

### Important Symbols / Configuration
- `const boltOpenTimeout = "io.containerd.timeout.bolt.open"`
  - Timeout key used for Bolt open lock wait.
- `init()` (first): `timeout.Set(boltOpenTimeout, 0)`
  - Default open timeout is indefinite (wait forever unless overridden).
- `type BoltConfig`
  - `ContentSharingPolicy` (`shared` or `isolated`), TOML key `content_sharing_policy`.
  - `NoSync` (`toml:"no_sync"`): enables `bbolt` async-ish behavior (`NoSync`, `NoGrowSync`) for performance with crash-loss risk.
- `Validate()`
  - Rejects unknown sharing policy with `errdefs.ErrInvalidArgument`.
- Sharing policy constants:
  - `SharingPolicyShared`
  - `SharingPolicyIsolated`
- Plugin registration (`registry.Register`)
  - Type: `plugins.MetadataPlugin`
  - ID: `bolt`
  - Requires: content, event, snapshot plugins.
  - Default config: shared policy, `NoSync=false`.

### Dependencies
- Internal containerd packages:
  - `core/metadata`, `core/content`, `core/events`, `core/snapshots`
  - `plugins`, `plugin`, `plugin/registry`
  - `pkg/timeout`
- External:
  - `go.etcd.io/bbolt`
  - `github.com/containerd/errdefs`, `github.com/containerd/log`
- OS/runtime:
  - `os`/`filepath` for DB path and dir creation
  - goroutine + timer for open-delay warning.

### Integration Role
- Collects runtime dependencies from plugin init context:
  - single content store
  - all snapshotters (mapped by name)
  - single event publisher
- Configures Bolt options:
  - `NoFreelistSync=true` (corruption resilience tradeoff noted in comments)
  - `Timeout` from timeout subsystem
  - optional async mode via `NoSync`.
- Exports metadata for observability/introspection:
  - `ic.Meta.Exports["policy"]`
  - `ic.Meta.Exports["path"]` (`<root>/meta.db`)
- Warns if `bolt.Open` takes >10s.
- Builds `metadata.NewDB(...)`, applies isolated policy option when configured, and runs `mdb.Init(...)`.

### Risks / Operational Concerns
- `NoSync=true` increases crash data-loss risk (explicitly warned).
- Default open timeout is indefinite; lock contention can stall startup unless timeout key is overridden.
- Type assertions (`sn.(snapshots.Snapshotter)`, `ep.(events.Publisher)`, `cs.(content.Store)`) assume dependency correctness; mismatch would panic.
- If `mdb.Init` fails, opened DB handle is not explicitly closed in this function (cleanup behavior depends on caller/lifecycle).

### Study Notes
- This file is the plugin boundary: configuration validation + dependency wiring + Bolt option policy.
- Content-sharing policy is a security/tenancy behavior switch, not a storage-duplication switch (backing data still shared; namespace access semantics differ).
- The `NoFreelistSync=true` decision is a durability/perf/corruption tradeoff grounded in known bbolt freelist issues (linked in comments).

