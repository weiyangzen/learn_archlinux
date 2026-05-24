# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/grpcsync/callback_serializer.go

Source group: `group-029227-0fc9e8471aa4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/grpcsync/callback_serializer.go`

- **Purpose**
  - Provides a concurrency-safe FIFO callback queue (`CallbackSerializer`) so many goroutines can enqueue work while exactly one goroutine executes callbacks in order.
  - Lifecycle is context-driven: canceling the constructor context stops accepting new callbacks, drains pending callbacks, then closes `Done()`.

- **Important symbols / behavior**
  - `CallbackSerializer{done, callbacks}`: `done` closes on full shutdown; `callbacks` is `buffer.Unbounded`.
  - `NewCallbackSerializer(ctx)`: starts background `run(ctx)` goroutine.
  - `TrySchedule(f)`: best-effort enqueue; ignores enqueue failure (e.g., closed queue).
  - `ScheduleOr(f, onFailure)`: enqueue or run `onFailure()` inline if enqueue fails.
  - `run(ctx)`: registers `context.AfterFunc(ctx, cs.callbacks.Close)` then drains `callbacks.Get()` and executes `cb(ctx)`.

- **Dependencies**
  - `context` for cancellation and `AfterFunc`.
  - Internal `google.golang.org/grpc/internal/buffer.Unbounded` queue API (`Put`, `Close`, `Get`, `Load`).

- **Integration role**
  - Foundational primitive used by higher-level sync utilities (e.g., `PubSub`) to serialize async notifications without exposing lock choreography to callers.

- **Risks / caveats**
  - Callback panic can kill the serializer goroutine (no recovery here).
  - Slow/blocking callbacks stall all later callbacks (single-threaded executor).
  - Behavior depends on `buffer.Unbounded` contract; correct `Get()` + `Load()` usage is critical.

- **Study notes**
  - Compare `TrySchedule` vs `ScheduleOr`: only the latter provides explicit rejection handling after shutdown.
  - Context cancellation does not drop already-queued callbacks; it triggers close-then-drain semantics.

---

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/grpcsync/event.go`

- **Purpose**
  - Implements a one-shot event (`Event`) similar to a latch: once fired, it stays fired and signals waiters via channel close.

- **Important symbols / behavior**
  - `Event{fired atomic.Bool, c chan struct{}}`.
  - `Fire()`: CAS false→true, closes `c` exactly once, returns whether this call performed the close.
  - `Done()`: receive-only channel closed when fired.
  - `HasFired()`: lock-free state check.
  - `NewEvent()`: initializes channel.

- **Dependencies**
  - `sync/atomic` (`atomic.Bool`) only.

- **Integration role**
  - Lightweight internal synchronization primitive for one-time readiness/shutdown signals in gRPC internals.

- **Risks / caveats**
  - `Fire()==false` does not guarantee `Done()` is already closed at that exact instant (documented race window with concurrent firer).
  - No reset capability; this is strictly one-shot.

- **Study notes**
  - Channel-close broadcast pattern avoids condition variables and supports `select`-based waiting cleanly.

---

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/grpcsync/pubsub.go`

- **Purpose**
  - Implements a simple in-process one-to-many pub/sub (`PubSub`) with ordered delivery and last-message replay for new subscribers.

- **Important symbols / behavior**
  - `Subscriber` interface: `OnMessage(msg any)`; contract says it must not block.
  - `PubSub{cs, mu, msg, subscribers}`:
    - `cs` is `CallbackSerializer` for ordered async dispatch.
    - `msg` stores latest published value.
    - `subscribers` is set-like map.
  - `Subscribe(sub)`:
    - Adds subscriber.
    - If `msg` exists, schedules async initial delivery of current value.
    - Returns `cancel()` that unsubscribes.
  - `Publish(msg)`:
    - Updates `ps.msg`.
    - Schedules per-subscriber callbacks through serializer.
  - `Done()` proxies serializer completion channel.

- **Dependencies**
  - `context`, `sync.Mutex`, and local `CallbackSerializer`.

- **Integration role**
  - Internal fan-out primitive for state/update broadcasting where consumers need in-order updates and late joiners need current state.

- **Risks / caveats**
  - `OnMessage` is invoked while `ps.mu` is held in scheduled callbacks; blocking or re-entrant calls into `PubSub` APIs can deadlock or stall system progress.
  - Single serializer means one slow subscriber callback delays all subscriber notifications globally.
  - No per-subscriber buffering/backpressure policy beyond serialized execution.

- **Study notes**
  - Ordering guarantee comes from routing all deliveries through one serializer queue.
  - Replay-on-subscribe is “latest value only,” not full history.

