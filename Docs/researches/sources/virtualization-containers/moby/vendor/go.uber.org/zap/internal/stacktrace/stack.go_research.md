# Research: sources/virtualization-containers/moby/vendor/go.uber.org/zap/internal/stacktrace/stack.go

Source group: `group-034227-12482a580746`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.uber.org/zap/internal/stacktrace/stack.go`

**Purpose**
- Implements efficient stack-trace capture and formatting for zap internals.
- Optimizes for low allocation via object pooling and reusable PC storage.

**Important symbols / configuration**
- `_stackPool`: pooled `*Stack` instances; default `storage` capacity is 64 PCs.
- `type Stack`: holds `pcs`, `frames`, and pooled backing `storage`.
- `type Depth`:
- `First`: capture only first frame.
- `Full`: capture entire call stack (auto-expands storage).
- `Capture(skip, depth) *Stack`:
- Applies `skip+2` to account for `Capture` and `runtime.Callers`.
- For `Full`, doubles slice until `runtime.Callers` no longer truncates.
- `Free()`: clears transient fields and returns object to pool.
- `Count()`: stable count of captured frames (independent of iteration).
- `Next()`: frame iterator wrapper over `runtime.Frames.Next`.
- `Take(skip) string`: convenience API for full stack -> formatted string.
- `Formatter` / `FormatStack` / `FormatFrame`: renders `Function` + `File:Line`, newline-separated, tab-indented location line.

**Dependencies**
- Go `runtime` package (`Callers`, `CallersFrames`, `Frame`, `Frames`).
- zap internals:
- `go.uber.org/zap/internal/pool` for `Stack` pooling.
- `go.uber.org/zap/internal/bufferpool` and `go.uber.org/zap/buffer` for string assembly.

**Integration role**
- Serves as a low-level utility likely consumed by higher zap logging paths (e.g., caller/stacktrace fields), keeping stack capture overhead predictable in hot logging code.

**Risks / edge cases**
- Caller must `Free()` returned stacks; forgetting can increase allocation pressure.
- `Full` capture can grow storage aggressively on deep stacks and retain larger slices in pool over time.
- `skip` semantics are subtle (`+2` in `Capture`, `Take` passes `skip+1`), so wrappers can introduce off-by-one frame attribution bugs.
- `FormatStack` intentionally drops the final frame (`runtime.main`/`runtime.goexit` assumption); if that assumption changes, final useful frame could be omitted.
- `Stack` iteration state is mutable (`runtime.Frames`), so concurrent iteration on one `Stack` is unsafe.

**Study notes**
- Good example of decoupling “slice in use” (`pcs`) from “slice pooled” (`storage`) to reduce churn.
- The truncation-detection loop (`numFrames == len(pcs)`) is a practical pattern for full stack capture without prior depth knowledge.
- Formatting logic is intentionally minimal to keep overhead low in logging paths.

