# Research: sources/virtualization-containers/containerd/internal/registrar/registrar_test.go

Source group: `group-028497-18473edd6957`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/internal/registrar/registrar.go`

### Purpose
Implements a small in-memory, concurrency-safe bijective registrar for `name <-> key` mappings. It guarantees uniqueness in both directions and supports idempotent reservation plus explicit release by either side.

### Important symbols / configuration
- `type Registrar`
  - `lock sync.Mutex`: serializes all map access.
  - `nameToKey map[string]string`, `keyToName map[string]string`: dual indexes to enforce one-to-one mapping.
- `NewRegistrar() *Registrar`
  - Initializes both maps; required before use.
- `type ReservedErr`
  - Fields: `Field` (`"name"` or `"key"`), `Name`, `Key`.
  - `Error()` formats conflict details.
  - `Conflict()` marker method suggests integration with higher-level conflict classification (interface-style tagging).
- `(*Registrar).Reserve(name, key string) error`
  - Rejects empty `name`/`key`.
  - Idempotent if exact mapping already exists.
  - Returns `*ReservedErr` on conflicting existing reservation.
  - On success writes to both indexes atomically under lock.
- `ReleaseByName(name string)` / `ReleaseByKey(key string)`
  - No-op if entry missing.
  - Remove both sides to keep indexes consistent.

### Dependencies
- Standard library only:
  - `sync` for mutex.
  - `fmt` for error formatting.

### Integration role
Likely used as an internal coordination primitive wherever containerd must prevent duplicate registration of logical names and underlying IDs (or similar paired identities) across concurrent workflows.

### Risks / edge cases
- Process-local only: no persistence/distributed coordination.
- Coarse-grained mutex may be a contention point under very high parallelism.
- `ReservedErr.Field` is stringly typed; typo-prone if constructed elsewhere.
- Error fallback branch in `ReservedErr.Error()` defaults to “name reserved” text even for unknown `Field` values.

### Study notes
- This is a strict bijection model, not multimap behavior.
- Idempotency is intentionally scoped to exact same pair.
- Release operations preserve map consistency by deleting inverse entry fetched first.

---

## `sources/virtualization-containers/containerd/internal/registrar/registrar_test.go`

### Purpose
Validates registrar semantics: normal reservation, idempotent repeat reservation, conflict detection/details, release behavior, and post-release reusability.

### Important symbols / test coverage
- `TestRegistrar`
  - Uses `testify/assert` (`assertlib.New(t)`).
  - Positive path:
    - reserve first and second distinct mappings.
    - reserve same pair again (idempotent success).
  - Conflict path:
    - same name with different key -> expects error and `*ReservedErr`.
    - same key with different name -> expects error and `*ReservedErr`.
    - checks conflict messages include expected text.
  - Release path:
    - `ReleaseByKey` then `ReleaseByName`.
    - verifies released identifiers can be re-reserved with new counterparts.
  - Additional case:
    - allows `name == key` (`"same-name-id"`), confirming no restriction against identical string values across fields.

### Dependencies
- External test dependency: `github.com/stretchr/testify/assert`.
- Go `testing` package.

### Integration role
Acts as regression protection for core registrar contract; especially useful because higher-level callers may rely on conflict typing (`ErrorAs` to `*ReservedErr`) and idempotency guarantees.

### Risks / gaps in tests
- No concurrency stress tests (mutex correctness under race not directly exercised here).
- No direct test for empty `name`/`key` validation error.
- No test for no-op release on non-existent entries.
- No assertions on `ReservedErr.Field` value, only message text/type.

### Study notes
- Error handling pattern (`ErrorAs` + message contains) indicates consumers likely branch on typed conflict errors.
- The test encodes expected behavior that release fully frees both namespaces for reuse.

