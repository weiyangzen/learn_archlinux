# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/watch/watch.go

Source group: `group-033838-e683a6747ffb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/watch/sinks.go`

**Purpose**
- Defines sink wrappers and sink generators used by the watch queue to make watcher delivery safer under shutdown/race conditions and stalled consumers.
- Adds optional timeout-based teardown and suppression of benign “closed sink” write errors.

**Important symbols / configuration**
- `ErrSinkTimeout`: sentinel error returned when a sink write exceeds timeout.
- `timeoutSink`:
  - Fields: `timeout time.Duration`, `sink events.Sink`.
  - `Write(event)`: runs underlying `sink.Write` in a goroutine; races completion vs `time.NewTimer(timeout)`.
  - On timeout: calls `s.sink.Close()` and returns `ErrSinkTimeout`.
- `dropErrClosed`:
  - `Write(event)`: converts `events.ErrSinkClosed` to `nil`; returns all other errors.
  - Intended to avoid noisy logs from expected close/remove races.
- `dropErrClosedChanGen`:
  - `NewChannelSink()`: creates unbuffered `events.Channel` (`events.NewChannel(0)`) wrapped with `dropErrClosed`.
- `TimeoutDropErrChanGen` + `NewTimeoutDropErrSinkGen(timeout)`:
  - Produces chain `timeoutSink -> dropErrClosed -> Channel`.

**Dependencies**
- Stdlib: `fmt`, `time`.
- External: `github.com/docker/go-events` (`events.Sink`, `events.Event`, `events.Channel`, `events.ErrSinkClosed`).

**Integration role**
- Consumed by `watch.Queue` as `ChannelSinkGenerator` implementations.
- Default queue behavior uses `dropErrClosedChanGen`; `WithTimeout(...)` swaps to timeout-enabled generator.

**Risks / edge cases**
- `timeoutSink.Write` always spawns a goroutine; if underlying `Write` blocks even after `Close`, goroutine lifecycle depends on underlying sink semantics.
- `timer.Stop()` return value is ignored; acceptable here but worth noting for timer-drain patterns.
- Suppressing `ErrSinkClosed` can hide unexpected close paths if callers rely on explicit error visibility.

**Study notes**
- The wrapper order is intentional: timeout wraps `dropErrClosed`, so timeout can force teardown while close-race writes stay quiet.
- Channels are unbuffered by design (`0`), so backpressure behavior is strict and interacts directly with queue limit/timeout policy.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/watch/watch.go`

**Purpose**
- Implements a publish/subscribe watch queue with optional event filtering, context cancellation, per-watcher queue limits, timeout-enabled sink writes, and optional closure of outward channels.

**Important symbols / configuration**
- `ChannelSinkGenerator` interface: `NewChannelSink() (events.Sink, *events.Channel)`.
- `Queue` fields:
  - `sinkGen`: sink construction strategy (default drop-closed wrapper).
  - `limit`: max queued events per watcher (`0` means unlimited).
  - `broadcast`: `*events.Broadcaster` fan-out hub.
  - `cancelFuncs`: map from sink to teardown callback.
  - `closeOutChan`: whether returned watcher channel should be closed on teardown/full.
- Constructor/options:
  - `NewQueue(options...)`: defaults `sinkGen=&dropErrClosedChanGen{}`, `limit=0`, `closeOutChan=false`.
  - `WithTimeout(timeout)`: installs timeout-wrapped sink generator.
  - `WithCloseOutChan()`: enables closing returned channels on termination.
  - `WithLimit(limit)`: sets `queue.NewLimitQueue` bound.
- Watch APIs:
  - `Watch()`, `WatchContext(ctx)`.
  - `CallbackWatch(matcher)` creates sink chain: `ChannelSink -> LimitQueue -> optional Filter -> Broadcaster`.
  - `CallbackWatchContext(ctx, matcher)` cancels watcher on `ctx.Done()`.
- Lifecycle:
  - `Publish(item)`: `q.broadcast.Write(item)`.
  - `Close()`: cancels all watchers under lock, then closes broadcaster.

**Dependencies**
- Stdlib: `context`, `fmt`, `sync`, `time`.
- External:
  - `github.com/docker/go-events` (broadcaster/sink/filter/event primitives).
  - `github.com/moby/swarmkit/v2/watch/queue` (`NewLimitQueue`, `Full()` signal).

**Integration role**
- Core watch abstraction for swarmkit components needing fan-out event delivery with per-subscriber controls.
- Option hooks (`WithTimeout`, `WithLimit`, `WithCloseOutChan`) let callers tune failure/backpressure behavior without changing call sites.

**Risks / edge cases**
- In `CallbackWatch`, goroutine branch reads `event := <-ch.C` without checking channel close state; relies on `ch.Done()`/queue signaling and sink semantics to avoid zero-value event forwarding races.
- If `closeOutChan` is false and `limit==0`, returned channel is the raw `ch.C`; consumers must use cancel/context correctly or can block forever.
- `Close()` invokes stored cancel funcs while holding `q.mu`; cancel path calls broadcaster remove/close operations, so lock ordering is important if future changes add callbacks into `Queue`.
- `Publish` ignores write errors from broadcaster path (by API design), so per-watcher failures are teardown-driven rather than surfaced to publisher.

**Study notes**
- `externalCancelFunc` is idempotent via `cancelFuncs` map delete-before-call pattern.
- Two operating modes:
  - Fast path: no extra goroutine when limitless and no explicit output close required.
  - Managed path: proxy goroutine handles `Done`, `Full`, forwarding, and optional output channel close semantics.
- Backpressure policy is layered: unbuffered channel + limit queue + optional timeout sink.

