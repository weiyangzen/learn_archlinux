# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/registrar/registrar.go

Source group: `group-033687-0074c5f43ba9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/registrar/registrar.go`

**Purpose**
- Implements a small generic keyed rendezvous/registry (`Registrar[K,V]`) for asynchronous handoff.
- One side calls `Register(id, val)`, another side calls `Get(ctx, id)` and waits until value is available (or canceled/timeout path triggers discard).

**Important symbols / behavior**
- `Registrar[K comparable, V any]`: map-backed registry guarded by `sync.Mutex`.
- `New()`: initializes internal map.
- `Register(id, val)`: creates/gets slot then sets value once.
- `Get(ctx, id)`: waits for `notifyCh` or context cancellation.
  - If slot is newly created by `Get`, launches `onCreate` goroutine that waits up to **3s** for registration, then calls `Discard(id)`.
- `Discard(id)`: removes key from map and force-completes waiter with `context.Canceled`.
- `registrarValue[V]`: per-key state:
  - `notifyCh` closed exactly once when set.
  - `isSet` enforces first-writer-wins (`Register` is idempotent after first set).

**Dependencies**
- Standard library only: `context`, `sync`, `time`.
- Uses `context.Cause(ctx)` (requires modern Go context semantics).

**Integration role**
- Utility synchronization primitive in BuildKit vendored code; likely used where producer/consumer lifecycles are decoupled and keyed by ID (e.g., pending bridges/resources/sessions).

**Risks / edge cases**
- Hardcoded `3 * time.Second` wait in `Get` for newly created entries is not configurable; may be too short under load.
- Late producer risk: if `Get`-created entry times out and `Discard` sets canceled state, subsequent `Register` for same entry is ignored (`isSet`), so value is dropped.
- Per-new-key goroutine in `Get` (`onCreate`) can add overhead at high cardinality/churn.
- Correctness depends on channel-close synchronization visibility for reading `value/err` after `<-notifyCh` (valid Go pattern but subtle).

**Study notes**
- This is a “single-assignment future per key” with eviction-on-timeout.
- `Discard` both deletes map entry and unblocks waiters, preventing indefinite waits.
- API supports generic key/value types but only one successful registration per slot instance.

