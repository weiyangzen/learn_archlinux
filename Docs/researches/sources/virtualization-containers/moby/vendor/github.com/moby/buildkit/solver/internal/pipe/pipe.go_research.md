# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/internal/pipe/pipe.go

Source group: `group-033614-48dadf362848`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/internal/pipe/pipe.go`

### Purpose
Implements a lightweight in-memory, generic (`any`) request/status “pipe” between a producer (`Sender`) and consumer (`Receiver`) for BuildKit solver internals. It supports:
- passing an initial request payload,
- streaming status/value updates,
- final completion with error,
- cancellation signaling from receiver back to sender.

### Important symbols and behavior
- `type Pipe[Payload, Value]`: bundles `Sender`, `Receiver`, and optional hooks:
  - `OnReceiveCompletion`: fired when cancel/request channel is sent.
  - `OnSendCompletion`: fired when status channel is sent.
- `type Request[Payload]`: carries `Payload` + `Canceled` flag.
- `type Status[Value]`: carries `Value`, `Err`, `Completed`, `Canceled`.
- `New(req)`: wires two internal channels:
  - `cancelCh` (`Request`) for receiver → sender cancel updates.
  - `roundTripCh` (`Status`) for sender → receiver progress/final state.
- `NewWithFunction(f)`: helper that creates a cancellable context and a runner function; if receiver cancels, sender-side context is canceled via `context.WithCancelCause`.
- `sender.Update(v)`: sends non-terminal status update.
- `sender.Finalize(v, err)`: marks completion, sets terminal fields, and sends final status.
- `receiver.Receive()`: pulls latest status if changed.
- `receiver.Cancel()`: idempotently flips request `Canceled` and sends back to sender.

### Internal channel design
- `channel[V]` stores only the latest value via `atomic.Pointer[V]`.
- `Receive()` deduplicates by pointer identity with `lastValue`, so unchanged pointer = no new event.
- This is “latest-state” signaling, not a queued stream; intermediate updates can be overwritten.

### Dependencies
- Standard library: `context`, `sync`, `sync/atomic`.
- External: `github.com/pkg/errors` (stack-wrapped cancellation cause + `errors.Is` checks).

### Integration role
This appears to be a small coordination primitive for solver tasks where one side computes and reports evolving state while the other side polls status and may request cancel. It avoids Go channels/select complexity and exposes explicit `Request()/Status()` snapshots.

### Risks / caveats
- Concurrency assumptions are implicit:
  - `sender.status` and `receiver.status` are read/written without full synchronization.
  - `channel.lastValue` is non-atomic; concurrent `Receive()` calls on same channel may race.
- Update loss by design: only latest status retained.
- Cancellation timing edge: `Finalize()` marks `Canceled` only if `err` is cancel and sender has already observed `req.Canceled`; late cancel may not reflect in final status.
- `Request()` returns payload copy/value; mutable payload internals could still be shared by reference types.

### Study notes
- Treat this as a single-producer/single-consumer, snapshot-style signaling primitive.
- Read alongside solver call sites to confirm expected goroutine ownership of `Update/Finalize/Receive/Status`.
- Verify whether lost intermediate updates are acceptable for each caller (progress UI vs exact event log).

