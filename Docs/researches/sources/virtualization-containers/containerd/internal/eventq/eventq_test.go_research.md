# Research: sources/virtualization-containers/containerd/internal/eventq/eventq_test.go

Source group: `group-028486-490956488d0a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/internal/eventq/eventq.go`

- **Purpose**: Generic in-memory fan-out event queue (`EventQueue[T]`) with best-effort replay for periods with zero subscribers, plus time-based discard behavior.
- **Key symbols/configuration**:
  - `EventQueue[T]`: holds send-only channels for events, subscription requests, and shutdown signaling.
  - `eventSubscription[T]`: subscriber sink (`c`) and per-subscriber close signal (`closeC`).
  - `New(discardAfter, discardFn)`: starts a single coordinator goroutine; queues events only when subscriber count is zero.
  - `Subscribe()`: creates buffered subscriber channel (`make(chan T, 100)`), registers it, returns `<-chan T` plus `io.Closer`.
  - `Send(event)`: non-blocking w.r.t. shutdown (drops send if already shut down), otherwise writes to internal event channel.
  - `Shutdown()`: sends shutdown signal, then closes `shutdownC`.
- **Dependencies**: only stdlib (`io`, `time`), plus Go generics and channel concurrency primitives.
- **Integration role**:
  - Acts as internal event distribution primitive for components that need pub/sub semantics without durable storage.
  - `discardFn` is integration hook for telemetry/cleanup/logging when queued events expire or are flushed on shutdown.
- **Behavioral notes**:
  - With active subscribers: each event is published to all current subscribers.
  - With no subscribers: events enter `discardQueue` until first subscriber arrives (replay) or expiry timer fires (discard).
  - On subscriber registration: queued backlog is replayed to that subscriber; if replay succeeds, backlog is cleared.
- **Risks / edge cases**:
  - **Backpressure coupling**: one slow subscriber can block coordinator (publish uses blocking send), which can block all sends/shutdown progress.
  - **`Subscribe()` after shutdown** can block indefinitely (no shutdown guard in subscribe path).
  - **`Shutdown()` not idempotent**: repeated calls can panic/send on closed channel.
  - Timer math uses `time.Until(...).Abs()`, which may delay already-overdue processing instead of immediate firing.
  - `discardFn` runs in coordinator goroutine; expensive/panicking callbacks can stall or crash queue processing.
- **Study notes**:
  - Model it as a single-threaded state machine (`subscribers`, `discardQueue`, `discardTime`) driven by channel events.
  - Semantics are “ephemeral + short replay window,” not durable or lossless messaging.

## FILE: `sources/virtualization-containers/containerd/internal/eventq/eventq_test.go`

- **Purpose**: Defines expected queue semantics for delivery, replay, multi-subscriber fan-out, and discard paths.
- **Key symbols/configuration**:
  - `newCollector(eq)`: helper that subscribes, drains events in goroutine, closes subscription on exit.
  - `collector.Collected()`: blocks until source channel closes (typically via queue shutdown), then returns captured events.
  - Uses `assert.Equal` from `testify`.
- **Coverage provided**:
  - `TestSingleSubscriber`: ordered delivery to one subscriber.
  - `TestMultiSubscriber`: same event sequence delivered to many subscribers.
  - `TestMissedEvents`: events sent before first subscriber are replayed if still within retention.
  - `TestSubscribersDifferentTime`: later subscriber only gets post-subscription events when queue already had subscribers.
  - `TestDiscardedAfterTime`: expired pre-subscription events go through `discardFn`, not subscriber.
  - `TestDiscardedAtShutdown`: queued (unexpired) events are discarded during shutdown.
- **Dependencies**: stdlib `testing`, `time`; external `github.com/stretchr/testify/assert`.
- **Integration role**:
  - Encodes contract for internal consumers: ordering, replay scope, discard behavior, and shutdown flush semantics.
- **Risks / gaps in test suite**:
  - No test for repeated `Shutdown()` safety.
  - No test for `Subscribe()`/`Send()` behavior after shutdown.
  - No stress test for slow subscriber backpressure or blocking behavior.
  - Time-based test (`Microsecond` + `Sleep(50ms)`) may be scheduler-sensitive in constrained CI.
- **Study notes**:
  - Tests imply replay queue is global and only meaningful while subscriber count is zero.
  - `collector` pattern assumes queue-driven channel closure; this is important when reasoning about teardown behavior.

