# Research: sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/event/core/export.go

Source group: `group-034357-65eded9645cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/event/core/event.go`

**Purpose**
- Defines the core `Event` data structure used by telemetry/event pipelines.
- Optimizes common small events by storing up to 3 labels inline (`static`) before falling back to `dynamic` slice storage.

**Important symbols / configuration**
- `type Event`: fields `at time.Time`, `static [3]label.Label`, `dynamic []label.Label`.
- `At()`: exposes timestamp.
- `Format(f fmt.State, r rune)`: custom formatter; prints timestamp and labels.
- `Labels() iter.Seq[label.Label]`: iterator over valid labels only.
- `Find(key label.Key)`: first-match key lookup.
- `MakeEvent(...)`: constructor from inline+dynamic labels.
- `CloneEvent(ev, at)`: copy event and set timestamp.

**Dependencies**
- Standard: `fmt`, `time`.
- Go iterator API: `iter` package (`iter.Seq`).
- Internal labels: `golang.org/x/tools/internal/event/label`.

**Integration role**
- Foundational model shared by exporters and fast-path logging helpers.
- Event doubles as a `label.Map` provider in export path (via label access APIs used by exporter code).

**Risks / caveats**
- `Valid(index)` checks capacity (`len(static)+len(dynamic)`), not whether that slot holds a `Valid()` label; callers may misinterpret “valid index” vs “valid label”.
- `Label(index)` does no bounds guard itself.
- `Find` returns first matching key, so duplicate keys are lossy.
- `iter` dependency implies modern Go toolchain requirements.

**Study notes**
- Inline-3 strategy matches comments: common log pattern (`msg + 2 values`) avoids allocation.
- `Format` behavior is label-driven; invalid labels are filtered by `Labels()`.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/event/core/export.go`

**Purpose**
- Manages global event export hook and synchronous delivery to that hook.

**Important symbols / configuration**
- `type Exporter func(context.Context, Event, label.Map) context.Context`.
- Global: `var exporter atomic.Pointer[Exporter]`.
- `SetExporter(e)`: installs/removes global exporter (`nil` clears pointer).
- `Export(ctx, ev)`: deliver single event if exporter exists.
- `ExportPair(ctx, begin, end)`: deliver begin now; return closure to deliver end later.
- `deliver(...)`: stamps `ev.at = time.Now()` and invokes exporter with `(ctx, ev, ev)`.

**Dependencies**
- Standard: `context`, `sync/atomic`, `time`.
- Internal: `label` package (`label.Map` in exporter signature).

**Integration role**
- Central dispatch point used by all higher-level event APIs (`fast.go` etc.).
- Provides low-overhead early exit when no exporter is configured.

**Risks / caveats**
- Exporter runs synchronously at call site; slow exporters directly add latency to application paths.
- `ExportPair` end closure captures original exporter pointer/context; later `SetExporter` changes do not affect in-flight pair end event.
- `time.Now()` per event can be nontrivial in very hot paths.

**Study notes**
- Nil-pointer trick in `SetExporter` intentionally optimizes “no exporter” branch without dereference.
- API contract implicitly expects exporter implementations to be fast and non-blocking.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/event/core/fast.go`

**Purpose**
- Provides allocation-minimized convenience wrappers for common telemetry operations (log, metric, span start/end with 1–2 labels).

**Important symbols / configuration**
- Logging: `Log1`, `Log2` emit `keys.Msg.Of(message)` plus labels.
- Metrics: `Metric1`, `Metric2` emit `keys.Metric.New()` plus labels and return potentially updated context.
- Spans: `Start1`, `Start2` call `ExportPair` with `keys.Start.Of(name)` begin and `keys.End.New()` end closure.

**Dependencies**
- Standard: `context`.
- Internal: `keys` (event key constructors), `label`, and `core.Export/ExportPair/MakeEvent`.

**Integration role**
- Fast-path API layer that avoids generic builder/allocation overhead for dominant simple cases.
- Bridges application instrumentation calls into the shared exporter pipeline.

**Risks / caveats**
- Fixed arity (`1`/`2`) may encourage duplicated helpers elsewhere for larger label sets.
- End-span event carries only `keys.End`; correlation relies on context/exporter behavior outside this file.
- If labels passed are invalid/unset, downstream visibility depends on exporter/label validity checks.

**Study notes**
- Each helper uses `[3]label.Label` inline buffer intentionally aligned with `Event`’s inline storage strategy.
- `Start*` should typically be paired with `defer done()` to avoid leaked/incomplete spans.

