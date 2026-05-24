# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/progress/multireader.go

Source group: `group-033679-504619ab922f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/progress/multireader.go`

- **Purpose**: Fan out a single upstream `Reader` (`main`) to multiple downstream readers created later via `Reader(ctx)`, including replay of already-seen progress so late subscribers can catch up.
- **Important symbols/configuration**:
  - `MultiReader`: owns shared state (`writers`, `sent`, `done`, `doneCause`, `initialized`).
  - `NewMultiReader(pr Reader)`: wraps the upstream source.
  - `Reader(ctx) Reader`: creates a per-caller progress pipe (`NewContext` + `NewFromContext`) and registers its writer.
  - `handle()`: background loop reading from `main`, broadcasting to active writers, appending to `sent`.
  - `sent []*Progress`: in-memory history used for replay to “behind” readers.
- **Dependencies**:
  - Internal package APIs: `Reader`, `NewContext`, `NewFromContext`, `progressWriter.writeRawProgress`.
  - Stdlib: `context`, `io` (`io.EOF` handling), `sync`, `errors`.
- **Integration role**: Bridges one progress stream into many consumers in BuildKit-style workflows where readers may attach at different times and still need a coherent timeline.
- **Risks / edge cases**:
  - `sent` grows unbounded; long-running/high-volume streams can increase memory usage.
  - On non-EOF upstream error, `handle()` returns error but does not close `done` or notify existing readers; consumers may block indefinitely.
  - Replay loop uses lock/unlock cycles and batched cancellation checks (`i%100`), which is efficient but subtle to reason about.
- **Study notes**:
  - EOF is translated to `context.Canceled` for downstream closers (`doneCause = context.Canceled`).
  - Registration logic distinguishes “behind” readers to ensure replay happens before joining live broadcast.
  - Lifecycle correctness depends on `closeWriter(err)` from `NewContext` being called exactly once per reader path.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/progress/multiwriter.go`

- **Purpose**: Aggregate one progress producer into multiple downstream writers, while retaining historical items for backfill when new writers are added.
- **Important symbols/configuration**:
  - `rawProgressWriter` interface: requires `WriteRawProgress(*Progress)` + `Close()`.
  - `MultiWriter`: holds `items` history, `writers` set, and shared `meta`.
  - `Add(pw Writer)`: type-asserts to `rawProgressWriter`, replays sorted history, then subscribes writer.
  - `Write` / `WriteRawProgress`: create/decorate `Progress` and forward to all writers.
  - `contains(...)`: recursive cycle detection for nested `MultiWriter` graphs.
- **Dependencies**:
  - Stdlib: `sync`, `time`, `slices` (sorting by timestamp).
  - Internal: `Progress.Decorate`, `Writer`, `WriterOption`-driven metadata.
- **Integration role**: Core fan-out sink used when progress must be emitted simultaneously to multiple outputs (e.g., UI, logs, remote channel) with consistent metadata.
- **Risks / edge cases**:
  - `items` is unbounded history; potential memory growth.
  - `writeRawProgress` holds `mu` while calling downstream writers; a slow/blocking writer can stall all others.
  - First writer error aborts fan-out loop and returns early, so later writers may miss that item.
  - Loop detection panics by design; prevents deadlock but can crash caller if graph construction is wrong.
- **Study notes**:
  - Replay in `Add` is timestamp-sorted, so late subscribers get deterministic historical ordering.
  - Metadata is merged at write time, allowing writer-level context injection via `WithMetadata`.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/progress/progress.go`

- **Purpose**: Base progress framework: context propagation of writers, in-memory reader/writer pipe, metadata decoration, and convenience helpers (`OneOff`).
- **Important symbols/configuration**:
  - Context plumbing: `contextKey`, `WithProgress`, `FromContext`, `NewFromContext`, `NewContext`.
  - Core interfaces: `Writer`, `Reader`, `Controller`.
  - Data model: `Progress` (`ID`, `Timestamp`, `Sys`, `meta`), `Status`.
  - Pipe internals: `progressReader` (`dirty` map collapsed by `ID`, `writers`, `cond`) and `progressWriter`.
  - Metadata API: `WithMetadata`, `Progress.Meta`, `Progress.Decorate`.
  - `noOpWriter`: safe fallback when no writer exists in context.
- **Dependencies**:
  - Stdlib: `context`, `io`, `sync`, `time`, `maps`, `slices`.
  - External: `github.com/pkg/errors` for formatted close-write error.
- **Integration role**: Foundational utility layer that higher-level components (`MultiReader`, `MultiWriter`, BuildKit operations) rely on for structured progress emission and consumption.
- **Risks / edge cases**:
  - `dirty` uses `map[string]*Progress`; multiple writes with same `ID` before read are intentionally collapsed (can lose intermediate states).
  - `progressWriter.done` is not mutex-protected; concurrent `Write`/`Close` calls are not explicitly synchronized.
  - `Read` spawns a goroutine per call to broadcast on cancellation; functionally valid but worth tracking for very high-frequency reads.
- **Study notes**:
  - `Read` returns sorted batch snapshots, not a strict event queue.
  - Reader EOF condition is: context canceled **and** no active writers remain.
  - `Decorate` performs non-destructive metadata merge, preserving explicit metadata already on the incoming progress record.

