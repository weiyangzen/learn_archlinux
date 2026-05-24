# Research: sources/virtualization-containers/moby/vendor/google.golang.org/api/support/bundler/bundler.go

Source group: `group-034379-ffdd55fcdd7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/google.golang.org/api/support/bundler/bundler.go`

**Purpose**
Implements a generic in-memory batching utility (`Bundler`) that accepts individual items and dispatches slices to a user handler based on time/count/byte thresholds. It amortizes fixed processing costs (e.g., RPC overhead) while providing memory backpressure.

**Important Symbols / Configuration**
- `Bundler` config fields:
  - `DelayThreshold`: max wait before forcing dispatch.
  - `BundleCountThreshold`: count trigger and effective per-bundle cap (when >0).
  - `BundleByteThreshold`: byte trigger for dispatch.
  - `BundleByteLimit`: hard max bundle size (0 = unlimited).
  - `BufferedByteLimit`: total in-flight buffered bytes across queued/processing bundles.
  - `HandlerLimit`: max concurrent handler goroutines.
- API methods:
  - `NewBundler(itemExample, handler)`: captures item type via reflection and installs defaults.
  - `Add(item, size)`: non-blocking; returns `ErrOverflow` if memory unavailable.
  - `AddWait(ctx, item, size)`: blocking admission via semaphore; context-cancelable.
  - `Flush()`: forces current bundle enqueue and waits for all prior/current flush work.
- Error and mode controls:
  - `ErrOverflow`, `ErrOversizedItem`, internal `errMixedMethods`.
  - `mode` (`none/add/addWait`) forbids mixing `Add` and `AddWait` on the same instance.
- Internal flow:
  - `curBundle` (active build), queue via linked `head`/`tail`, `handle` worker loop, `postHandle` releases bytes and advances queue.
  - `flushTimer` with `time.AfterFunc` triggers delayed send.
  - `semaphore.Weighted` enforces total buffered bytes.

**Dependencies**
- `context` for cancelable blocking acquire in `AddWait`.
- `reflect` for runtime-typed slice accumulation (`[]T` unknown at compile time).
- `sync` primitives (`Mutex`, `WaitGroup`, `Once`), `time` timer.
- `golang.org/x/sync/semaphore` for byte-budget backpressure.

**Integration Role**
Vendor utility likely reused by API client code inside Moby’s vendored Google client stack where request batching is needed. It decouples producers from batch transport logic and gives predictable throughput/latency tuning knobs.

**Risks / Behavioral Edges**
- Handler contract mismatch can panic at runtime (reflection + `interface{}` handler argument).
- `Add` and `AddWait` mixing is rejected; migration between modes requires new `Bundler`.
- `BundleByteThreshold` triggers dispatch but is not a hard cap; only `BundleByteLimit` caps.
- `flushTimer.Stop()` result is ignored; benign here but timing races rely on lock + nil checks.
- Handler errors are not modeled; handler is `func(interface{})` with no return path.
- If `size` accounting is inaccurate by caller, memory control semantics degrade.

**Study Notes**
- Read `add()` + `enqueueCurBundle()` together; they define admission, queueing, and timer lifecycle.
- `HandlerLimit` allows parallel bundle handling despite an outdated comment in `NewBundler` (“never in parallel”).
- `Flush()` sequencing uses `prevFlush` channel chaining to serialize overlapping flush calls correctly.
- Semaphore fairness comment (“FIFO, no starvation”) depends on `semaphore.Weighted` behavior; worth verifying against library docs if auditing guarantees.

