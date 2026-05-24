# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/internal/event/core/export.go

Source group: `group-035082-7ec4c4ef3224`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/internal/event/core/event.go`
- **Purpose:** Defines the core telemetry payload type `Event`, including timestamp and label storage/lookup/formatting behavior.
- **Important symbols/config:**
  - `type Event` with `at time.Time`, `static [3]label.Label`, `dynamic []label.Label`.
  - `Labels() iter.Seq[label.Label]` yields only `Valid()` labels.
  - `Find(key label.Key)`, `Label(index int)`, `Valid(index int)` provide retrieval helpers.
  - `MakeEvent(...)` constructs events without timestamp; `CloneEvent(ev, at)` rewrites time.
  - `Format` prints timestamp plus labels, one per line.
- **Dependencies:** `time`, `fmt`, `iter`, and internal `label` package (`Label`, `Key`, validity contract).
- **Integration role:** Data model used by export pipeline; events are built in fast helpers and timestamped later by exporter path.
- **Risks/edge cases:**
  - `Label(index)` does not bounds-check; callers must use `Valid(index)` first.
  - `static` array always has length 3, so invalid/zero labels are expected and filtered by `Valid()`.
  - `CloneEvent` is shallow for `dynamic` slice header (shares underlying array).
  - Uses `iter.Seq`, so toolchain/runtime must support modern Go iterator APIs.
- **Study notes:** This file is performance-oriented: inline 3-label storage avoids allocations for common log/metric/span cases.

### `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/internal/event/core/export.go`
- **Purpose:** Implements global event export dispatch, including registration of exporter callback and synchronized delivery.
- **Important symbols/config:**
  - `type Exporter func(context.Context, Event, label.Map) context.Context`.
  - Global `atomic.Pointer[Exporter] exporter`.
  - `SetExporter(e)` stores nil pointer for disabled fast-path.
  - `Export(ctx, ev)` sends one event; `ExportPair(ctx, begin, end)` sends start and returns end-closure.
  - `deliver(...)` stamps `ev.at = time.Now()` before callback.
- **Dependencies:** `context`, `sync/atomic`, `time`, internal `label` package (`label.Map`).
- **Integration role:** Central fan-in for all telemetry calls (`fast.go` and likely other emitters), ensuring low overhead when no exporter is installed.
- **Risks/edge cases:**
  - Exporter runs synchronously at call site; slow exporter directly adds latency to user code.
  - End callback from `ExportPair` captures `ctx` and exporter pointer at start-time; later global exporter changes are intentionally ignored for that span end.
  - Timestamp source is wall-clock `time.Now()`; no monotonic interval is explicitly exposed in API.
- **Study notes:** The nil-pointer optimization in `SetExporter`/`Export` is designed to make disabled telemetry nearly branch-only overhead.

### `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/internal/event/core/fast.go`
- **Purpose:** Provides allocation-minimized convenience emitters for common event shapes (1–2 labels, span start/end).
- **Important symbols/config:**
  - Logging: `Log1`, `Log2` with `keys.Msg.Of(message)`.
  - Metrics: `Metric1`, `Metric2` with `keys.Metric.New()`.
  - Spans: `Start1`, `Start2` with `keys.Start.Of(name)` and matching `keys.End.New()` via `ExportPair`.
  - All calls construct via `MakeEvent([3]label.Label{...}, nil)` to stay in inline storage path.
- **Dependencies:** `context`, internal `keys` package (well-known event keys), internal `label` and core export API.
- **Integration role:** High-frequency API surface for instrumentation sites needing minimal overhead and simple signatures.
- **Risks/edge cases:**
  - Fixed arity means callers with >2 labels must use slower/general paths elsewhere.
  - Correct interpretation depends on exporter understanding semantic keys (`Msg`, `Metric`, `Start`, `End`).
  - `Log1/Log2` drop returned context (unlike metric/start paths), so they are fire-and-forget by design.
- **Study notes:** These helpers encode conventions (message/metric/span keying) and directly shape downstream telemetry schema consistency.

