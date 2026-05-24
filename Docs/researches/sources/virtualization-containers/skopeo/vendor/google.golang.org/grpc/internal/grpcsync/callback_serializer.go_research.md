# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/grpcsync/callback_serializer.go

Source group: `group-037715-946c7bb2d6ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `callback_serializer.go`
- **Purpose:** Provides `CallbackSerializer`, a concurrency-safe FIFO callback executor. It serializes callback execution on one goroutine and drains queued work on shutdown.
- **Important symbols/configuration:**
  - `CallbackSerializer{done, callbacks}`: `done` closes when fully drained; `callbacks` is `*buffer.Unbounded`.
  - `NewCallbackSerializer(ctx)`: starts `run(ctx)` goroutine.
  - `TrySchedule(f)`: enqueue best-effort callback (ignores enqueue failure).
  - `ScheduleOr(f, onFailure)`: enqueue or run `onFailure` inline if queue is closed.
  - `Done()`: completion signal after context cancellation + queue drain.
  - `run(ctx)`: uses `context.AfterFunc(ctx, cs.callbacks.Close)` then ranges queue and executes `func(context.Context)`.
- **Dependencies:** `context`; `google.golang.org/grpc/internal/buffer` (`Unbounded` queue with `Put/Get/Load/Close`).
- **Integration role:** Core async sequencing primitive used by higher-level internal components (e.g., `PubSub`) to preserve event order without external locking complexity.
- **Risks/edge cases:**
  - `TrySchedule` drops failure information; callers cannot detect post-shutdown enqueue failure.
  - Callback execution is single-threaded; one slow/blocking callback stalls all later callbacks.
  - Callbacks receive canceled context during shutdown; correctness depends on callback honoring context.
- **Study notes:** Read `buffer.Unbounded` semantics (`Put` return value, `Get`/`Load` interplay, close behavior) to fully reason about shutdown race windows and enqueue guarantees.

## `event.go`
- **Purpose:** Minimal one-shot event primitive (`Event`) for signaling future completion exactly once.
- **Important symbols/configuration:**
  - `Event{fired atomic.Bool, c chan struct{}}`.
  - `Fire()`: CAS false->true then `close(c)`, idempotent and concurrency-safe.
  - `Done()`: wait channel closed on fire.
  - `HasFired()`: non-blocking fired-state check.
  - `NewEvent()`: constructor.
- **Dependencies:** `sync/atomic` (`atomic.Bool`).
- **Integration role:** Lightweight internal coordination primitive where broadcast-style one-time notification is needed without heavier sync constructs.
- **Risks/edge cases:**
  - `Fire()==false` does not strictly imply channel already observed closed by all waiters yet (memory/observation timing nuance in comment).
  - `Done()` channel is receive-only externally; misuse risk is low.
- **Study notes:** Compare usage patterns against `context.Context.Done()` and closed-channel signaling idioms; this type is a reusable explicit event object.

## `pubsub.go`
- **Purpose:** Implements simple in-process one-to-many `PubSub` with ordered delivery of published messages via serialized callbacks.
- **Important symbols/configuration:**
  - `Subscriber` interface with `OnMessage(msg any)`; contract says it must not block.
  - `PubSub{cs, mu, msg, subscribers}`:
    - `cs`: `CallbackSerializer` for ordered async delivery.
    - `msg`: last published message snapshot for new subscribers.
    - `subscribers`: active subscriber set (`map[Subscriber]bool`).
  - `Subscribe(sub)`: registers subscriber, replays latest message asynchronously if present, returns unsubscribe closure.
  - `Publish(msg)`: stores latest message and schedules callback per current subscriber.
  - `Done()`: shutdown/drain signal delegated to serializer.
- **Dependencies:** `context`, `sync`, plus internal `CallbackSerializer`.
- **Integration role:** Internal distribution mechanism for state/update fanout where late subscribers should receive current state then ordered future updates.
- **Risks/edge cases:**
  - `OnMessage` executes while `ps.mu` is held inside scheduled callback; if subscriber blocks or re-enters `PubSub`, it can stall or deadlock delivery.
  - Unsubscribe race is handled by membership recheck before callback invocation, but queued callbacks still incur overhead.
  - Message type is `any`; no compile-time type safety.
- **Study notes:** Key design point is combining mutex-protected state with serialized callback queue to enforce publish order. Evaluate lock scope around `OnMessage` if adapting for slower handlers.

