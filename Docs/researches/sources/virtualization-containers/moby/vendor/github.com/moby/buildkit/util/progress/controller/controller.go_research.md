# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/progress/controller/controller.go

Source group: `group-033680-9043f9880b94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/progress/controller/controller.go`

### Purpose
Implements a reference-counted `progress.Controller` that manages lifecycle of a shared BuildKit progress writer for a logical operation (vertex), including start/completion events and ad-hoc status events.

### Important symbols / configuration
- `type Controller`
  - Runtime state: `count`, `started`, `writer`, `mu`, `id`.
  - Metadata/config inputs: `Digest`, `Name`, `WriterFactory`, `ProgressGroup`.
- `Start(ctx) (context.Context, func(error))`
  - Increments active count.
  - On first active start, initializes timestamp, writer (`WriterFactory`), and unique ID (`identity.NewID()`).
  - Emits `client.Vertex` start event if `Digest != ""`.
  - Returns context with progress writer (`progress.WithProgress`) and a completion callback.
  - Completion callback decrements count and, when count reaches zero, emits final `client.Vertex` (with completion time and optional error), closes writer, resets state.
- `Status(id, action) func()`
  - Emits `progress.Status` start event immediately (if writer exists).
  - Returns closure that emits completion event for same action.

### Dependencies
- BuildKit/client model: `client.Vertex`.
- BuildKit progress plumbing: `progress.Writer`, `progress.WriterFactory`, `progress.WithProgress`, `progress.Status`.
- BuildKit protobuf grouping: `pb.ProgressGroup`.
- ID generation: `identity.NewID()`.
- External digest type: `opencontainers/go-digest`.
- Concurrency/time: `sync.Mutex`, `time`.

### Integration role
Acts as a thin adapter between higher-level operation lifecycle and BuildKit progress event stream:
- Provides shared progress context to downstream code.
- Ensures one logical vertex spans nested/parallel starts via `count`.
- Groups status/events under a stable vertex ID across active scope.

### Risks / caveats
- `WriterFactory` return errors are ignored (`c.writer, _, _ = ...`), so failures can be silent.
- `Status` reads/writes `c.writer` without mutex; concurrent `Start`/close could race depending on caller concurrency and writer implementation.
- If `Digest` is empty, vertex start/end events are skipped; only status events may appear.
- Shared mutable state means misuse (unbalanced `Start`/done calls) can leak/close writer at wrong time.

### Study notes
- Key pattern: reference-counted session with first-open/last-close semantics.
- `started` timestamp is reused for all nested starts until outermost completion, preserving one vertex duration window.
- Error propagation is flattened to string in final vertex (`Error: err.Error()`).

