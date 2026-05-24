# Research: sources/virtualization-containers/podman/vendor/golang.org/x/tools/internal/event/core/export.go

Source group: `group-035910-2c0c32f7785e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/tools/internal/event/core/event.go`

- **Purpose**
  - Defines the core event payload type (`Event`) for telemetry/logging/span signals.
  - Optimizes common small events by storing up to 3 labels inline to reduce allocations.

- **Important symbols / configuration**
  - `type Event`: fields
    - `at time.Time`: event timestamp (set during export/delivery, not at construction).
    - `static [3]label.Label`: inline label slots.
    - `dynamic []label.Label`: overflow labels.
  - `Format`: prints timestamp (`2006/01/02 15:04:05`) then each valid label on its own indented line.
  - `Labels() iter.Seq[label.Label]`: iterator over valid labels only (filters via `l.Valid()`).
  - `Find(key label.Key)`: linear lookup in `static` then `dynamic`.
  - `MakeEvent(static, labels)`: constructor without timestamp.
  - `CloneEvent(ev, at)`: value-copy with adjusted timestamp.

- **Dependencies**
  - Stdlib: `fmt`, `time`, `iter`.
  - Internal: `golang.org/x/tools/internal/event/label`.

- **Integration role**
  - Fundamental data structure consumed by exporters (`export.go`) and fast-path emitters (`fast.go`).
  - `Event` also acts as a `label.Map` source in export path (see `deliver` usage).

- **Risks / caveats**
  - `Valid(index)` checks array/slice lengths, not label validity; callers still need `Label(i).Valid()`.
  - `Find` is first-match linear scan; duplicate keys are not resolved/merged.
  - Uses `iter.Seq`, tying behavior to newer Go toolchains supporting `iter`.
  - `CloneEvent` copies slice header only; underlying `dynamic` backing array is shared.

- **Study notes**
  - Inline-3 design aligns with common event shapes (`msg` + up to 2 labels).
  - Timestamp assignment is intentionally deferred to export-time for accurate emission timing.

---

### `sources/virtualization-containers/podman/vendor/golang.org/x/tools/internal/event/core/export.go`

- **Purpose**
  - Manages global event exporter registration and synchronous event delivery.
  - Provides one-shot export and paired begin/end export for span-like operations.

- **Important symbols / configuration**
  - `type Exporter func(context.Context, Event, label.Map) context.Context`.
  - `var exporter atomic.Pointer[Exporter]`: global, lock-free pointer to current exporter.
  - `SetExporter(e Exporter)`:
    - `nil` exporter stored as nil pointer for fast early-exit checks.
    - non-nil stores pointer to function value.
  - `Export(ctx, ev)`: no-op if exporter unset; otherwise timestamps and calls exporter.
  - `ExportPair(ctx, begin, end)`:
    - Emits `begin` immediately.
    - Returns closure that emits `end` to the *same exporter instance pointer* captured at start.

- **Dependencies**
  - Stdlib: `context`, `sync/atomic`, `time`.
  - Internal: `golang.org/x/tools/internal/event/label`, local `Event`.

- **Integration role**
  - Central dispatch bridge between event producers (`fast.go` and other callers) and backend telemetry handlers.
  - Enforces synchronous delivery semantics and context propagation from exporter.

- **Risks / caveats**
  - Exporter is invoked synchronously on caller path; slow exporters directly impact application latency.
  - `ExportPair` closure captures `ctx` and exporter pointer at start; later `SetExporter` changes do not affect that end callback.
  - `time.Now()` called per delivery; high-frequency paths pay timestamp cost.

- **Study notes**
  - Atomic pointer pattern avoids mutex and allows very cheap disabled-path check (`nil` pointer).
  - Passing `ev` as both `Event` and `label.Map` implies `Event` is expected to satisfy map-like label access contract.

---

### `sources/virtualization-containers/podman/vendor/golang.org/x/tools/internal/event/core/fast.go`

- **Purpose**
  - Provides allocation-avoiding helper APIs for common event shapes (1–2 labels).
  - Optimized front door for logging, metric emission, and span start/end.

- **Important symbols / configuration**
  - Logging:
    - `Log1(ctx, message, t1)`, `Log2(ctx, message, t1, t2)`.
    - Uses `keys.Msg.Of(message)` in static slots.
  - Metrics:
    - `Metric1(ctx, t1)`, `Metric2(ctx, t1, t2)` returning updated `context.Context`.
    - Uses `keys.Metric.New()` marker label.
  - Spans:
    - `Start1(ctx, name, t1)`, `Start2(ctx, name, t1, t2)`.
    - Begin uses `keys.Start.Of(name)`; end uses `keys.End.New()`.
    - Returns `(context.Context, func())` to defer end emission.

- **Dependencies**
  - Stdlib: `context`.
  - Internal: `golang.org/x/tools/internal/event/keys`, `.../label`, and core export/event constructors.

- **Integration role**
  - Thin convenience layer above `Export` / `ExportPair`; standardizes label conventions (`Msg`, `Metric`, `Start`, `End` keys).
  - Likely used heavily by instrumented code paths where overhead matters.

- **Risks / caveats**
  - Fixed signatures only support up to 2 custom labels; additional labels require slower/general APIs elsewhere.
  - `Start*` end callback must be invoked (typically `defer`) or span completion signal is lost.
  - Context returned from metric/span begin should be propagated; dropping it may lose exporter-introduced context state.

- **Study notes**
  - Helpers consistently use `MakeEvent([3]label.Label{...}, nil)` to stay in inline storage path.
  - Fast-path design depends on exporter no-op short-circuit in `Export` for low overhead when telemetry disabled.

