# Research: sources/virtualization-containers/moby/pkg/plugingetter/getter.go

Source group: `group-032795-f3e722ddb1ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/pkg/plugingetter/getter.go`

**Purpose**
Defines the core abstraction layer for plugin lookup/use in Moby, including compatibility across legacy v1 and newer v2 plugins, plus reference-counting semantics for lifecycle-safe access.

**Important symbols / configuration**
- Constants:
  - `Lookup = 0`: fetch without refcount change.
  - `Acquire = 1`: increment refcount on fetch.
  - `Release = -1`: decrement refcount on fetch.
- `CompatPlugin`:
  - Unified plugin surface: `Name()`, `ScopedPath(string)`, `IsV1()`, plus v1 client access via embedded `PluginWithV1Client`.
- `PluginWithV1Client`:
  - Exposes `Client() *plugins.Client` for direct v1/http-style client usage.
- `PluginAddr`:
  - Alternate connection contract exposing low-level endpoint info (`Addr()`, `Timeout()`, `Protocol()`), for callers that need custom clients instead of `*plugins.Client`.
- `CountedPlugin`:
  - Adds `Acquire()`/`Release()` lifecycle methods on top of `CompatPlugin`.
- `PluginGetter`:
  - Store-facing retrieval/query interface:
    - `Get(name, capability, mode)`
    - `GetAllByCap(capability)`
    - `GetAllManagedPluginsByCap(capability)`
    - `Handle(capability, callback)`

**Dependencies**
- Standard library: `net`, `time` (for socket/transport metadata in `PluginAddr`).
- Internal Moby package: `github.com/moby/moby/v2/pkg/plugins` (v1 plugin client type).

**Integration role**
Acts as a contract boundary between plugin store/manager implementations and plugin consumers.  
Enables:
- capability-based discovery,
- backward compatibility with v1 plugins,
- optional refcount-aware access patterns,
- both high-level (`*plugins.Client`) and low-level (addr/protocol/timeout) client construction.

**Risks / edge cases**
- `mode int` is loosely typed; invalid values are possible unless validated by implementations.
- Refcount misuse (`Acquire`/`Release` imbalance) can cause leaks or premature teardown.
- Coexistence of v1/v2 abstractions may encourage accidental coupling to v1-specific client paths.
- `Handle` callback model can hide error handling/ordering semantics if not documented by implementer.

**Study notes**
- This file is interface-only: behavior is defined in implementing store(s), not here.
- To understand lifecycle correctness, inspect implementations of `PluginGetter.Get` and `CountedPlugin`.
- Check where `PluginAddr` is consumed to see when custom transport is preferred over `*plugins.Client`.

