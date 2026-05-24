# Research: sources/virtualization-containers/podman/test/tools/vendor/github.com/go-openapi/swag/jsonutils/adapters/registry.go

Source group: `group-034925-e6550a761787`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-openapi/swag/jsonutils/adapters/doc.go`
- **Purpose**: Package-level documentation for `adapters`; defines that this package is a registry layer for multiple JSON serialization backends.
- **Important symbols/config**: No runtime symbols; clarifies that core interfaces live in `adapters/ifaces`.
- **Dependencies**: Conceptual dependency on `ifaces.Adapter` and related interface types.
- **Integration role**: Serves as entry-point docs for vendored `go-openapi/swag` adapter selection architecture.
- **Risks**: None in code; only a potential documentation drift risk if implementation behavior changes.
- **Study notes**: Treat as orientation text; real behavior is in `registry.go` and `ifaces`.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-openapi/swag/jsonutils/adapters/registry.go`
- **Purpose**: Implements a thread-safe global adapter registrar that selects JSON adapters by capability and value type, with per-capability registries plus type caches.
- **Important symbols/configuration**:
  - `var Registry = NewRegistrar()`: global singleton used by package-level helper functions.
  - `defaultRegistered = stdlib.Register`: default bootstrap hook; re-applied on `NewRegistrar()` and `Reset()`.
  - `Registrar` fields:
    - registries: `marshalerRegistry`, `unmarshalerRegistry`, `orderedMarshalerRegistry`, `orderedUnmarshalerRegistry`, `orderedMapRegistry`
    - caches keyed by `reflect.Type`
    - `gmx sync.RWMutex` for concurrency.
  - `RegisterFor(entry)`: splits one `RegistryEntry` into per-capability entries and prepends (`slices.Insert(...,0,...)`), giving newest registrations highest priority.
  - `AdapterFor(capability, value)`: capability-dispatched lookup + adapter constructor call.
  - `findFirstInRegistryFor(...)`: cached lookup path when multiple candidates exist; on hit returns first supporting entry and updates cache.
  - Convenience functions: `MarshalAdapterFor`, `UnmarshalAdapterFor`, ordered variants, `NewOrderedMap`.
- **Dependencies**:
  - Standard libs: `fmt`, `reflect`, `slices`, `sync`.
  - Internal interfaces/contracts: `github.com/go-openapi/swag/jsonutils/adapters/ifaces`.
  - Default backend registration: `.../adapters/stdlib/json`.
- **Integration role**:
  - Central policy engine for choosing which JSON implementation is used at runtime in vendored Swagger tooling.
  - Exposes stable helper APIs so callers avoid direct registry management.
- **Risks / sharp edges**:
  - `Reset()` unlocks before `defaultRegistered(r)`: safe for lock duration, but concurrent readers can observe a transient empty registry.
  - Cache invalidation is manual (`ClearCache`/`Reset`); `RegisterFor` does not clear cache, so previously cached type->entry mappings can outlive new higher-priority registrations.
  - `NewOrderedMap` requests `CapabilityOrderedUnmarshalJSON` instead of `CapabilityOrderedMap`; this may be intentional coupling or a mismatch risk if providers separate those capabilities.
  - Unsupported capability causes panic (`findFirstFor` default branch), so callers must pass valid enum values.
- **Study notes**:
  - Adapter precedence is **LIFO by registration time**.
  - Cache only checked when registry length > 1 (minor optimization detail).
  - `RegistryEntry.Support(...)` is the key extensibility gate; reviewing `ifaces` is next to understand matching logic.

