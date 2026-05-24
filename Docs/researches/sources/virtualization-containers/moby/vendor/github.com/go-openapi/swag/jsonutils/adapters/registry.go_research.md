# Research: sources/virtualization-containers/moby/vendor/github.com/go-openapi/swag/jsonutils/adapters/registry.go

Source group: `group-033350-a8967398740f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/go-openapi/swag/jsonutils/adapters/doc.go`
- **Purpose**: Package-level doc for `adapters`; states this package is a registry layer over multiple JSON serialization backends.
- **Important symbols/configuration**: No runtime symbols; only documentation and package declaration.
- **Dependencies**: Mentions interface contract lives in `adapters/ifaces` (`ifaces.Adapter`).
- **Integration role**: Acts as the package entry description for vendored `go-openapi/swag` adapter abstraction.
- **Risks**: None in code; only risk is conceptual drift if docs no longer match implementation.
- **Study notes**: Use this file as the intent statement before reading `ifaces` and `registry.go`.

## `sources/virtualization-containers/moby/vendor/github.com/go-openapi/swag/jsonutils/adapters/registry.go`
- **Purpose**: Implements a global, capability-based adapter registry (`Registry`) with per-capability lists and type-based caches for fast adapter lookup.
- **Important symbols/configuration**:
  - `Registry`: package-global registrar initialized via `NewRegistrar()`.
  - `defaultRegistered = stdlib.Register`: default backend registration hook (stdlib JSON adapter).
  - `Registrar`: owns 5 registries + 5 caches:
    - Marshal, Unmarshal, OrderedMarshal, OrderedUnmarshal, OrderedMap.
  - `RegisterFor(entry)`: inserts adapter entries at index `0` per capability, so newest registrations take precedence.
  - `AdapterFor(capability, value)`: resolves first supporting adapter and instantiates via `Constructor()`.
  - `Reset()` / `ClearCache()`: lifecycle methods for test/reset behavior.
  - Convenience wrappers: `MarshalAdapterFor`, `UnmarshalAdapterFor`, ordered variants, and `NewOrderedMap`.
  - `ErrRegistry`: error marker for unsupported capability panic path.
- **Dependencies**:
  - Go stdlib: `fmt`, `reflect`, `slices`, `sync`.
  - Internal contracts: `github.com/go-openapi/swag/jsonutils/adapters/ifaces`.
  - Default implementation provider: `.../adapters/stdlib/json`.
- **Integration role**:
  - Central dispatch point for all JSON adapter selection in this vendored module.
  - Enables pluggable JSON libraries while keeping call sites capability-oriented.
  - Cache design reduces repeated `Support(...)` scans for repeated value types.
- **Risks**:
  - `NewOrderedMap()` asks for `CapabilityOrderedUnmarshalJSON` instead of `CapabilityOrderedMap`; this may be intentional coupling, but it bypasses the dedicated ordered-map capability path and can return `nil` unexpectedly if only `CapabilityOrderedMap` is registered.
  - `findFirstFor` panics on unknown capability; callers must never pass unrecognized values.
  - Cache write uses `reflect.TypeOf(value)` even when `value` may be `nil`; behavior is valid but can create a shared `nil`-type cache entry and may hide subtle matching differences.
  - `RegisterFor` does not clear caches; newly registered higher-priority adapters may be masked by stale cache until `ClearCache`/`Reset` or uncached type lookup.
- **Study notes**:
  - Precedence rule is “last registered wins” due to front insertion.
  - Cache read shortcut is only attempted when registry length > 1; single-entry registries still scan each call.
  - Concurrency model is RW lock with lock upgrade pattern (`RUnlock` then `Lock`) for cache population.

