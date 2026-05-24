# Research: sources/virtualization-containers/moby/daemon/stats/collector.go

Source group: `group-032663-694d2befaa4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/stats/collector.go`

**Purpose**
Implements a daemon-side stats fanout loop for containers. It tracks active container subscribers, polls container stats at a fixed interval, and publishes each sample to all subscribers of that container.

**Important symbols / configuration**
- `Collector`:
  - `m` / `cond`: synchronization around subscriber map and wakeup when first subscriber appears.
  - `supervisor`: pluggable stats backend (`GetContainerStats`).
  - `interval`: polling cadence (`time.Sleep(s.interval)` in `Run`).
  - `publishers`: map from `*container.Container` to `*pubsub.Publisher`.
- `NewCollector(supervisor, interval)`: constructor wiring map + condition variable.
- `Collect(c) chan any`:
  - Creates publisher lazily per container using `pubsub.NewPublisher(100*time.Millisecond, 1024)`.
  - Broadcasts cond to wake `Run` if idle.
  - Returns a subscriber channel.
- `StopCollection(c)`:
  - Closes publisher and removes container entry.
- `Unsubscribe(c, ch)`:
  - Evicts a single channel; removes container when subscriber count reaches zero.
- `Run()`:
  - Waits while no publishers.
  - Copies `(container,publisher)` pairs under lock, then unlocks before I/O.
  - Calls `supervisor.GetContainerStats`.
  - On error publishes minimal fallback `StatsResponse` with `ID`, `Name`, `OSType`.
  - Publishes one sample per cycle per tracked container.

**Dependencies**
- Internal types: `github.com/moby/moby/v2/daemon/container`, `github.com/moby/moby/api/types/container` (`StatsResponse`).
- External pub/sub: `github.com/moby/pubsub`.
- Stdlib: `sync`, `time`, `runtime`.

**Integration role**
Acts as a bridge between container stats collection and API/event consumers. Multiple consumers can subscribe per container without each triggering direct stats collection, centralizing polling in one loop.

**Risks / edge cases**
- No cancellation/shutdown path in `Run`; it is an infinite loop.
- Polling loop uses fixed sleep after full iteration; effective per-container cadence can drift with collection latency.
- Error handling suppresses error details; consumers only receive sparse fallback stats.
- Keying by `*container.Container` pointer depends on pointer identity consistency.
- `chan any` + value publish (`*stats` dereferenced) may require type assertions by consumers and can hide schema expectations.

**Study notes**
- Concurrency design is “copy under lock, work unlocked,” minimizing lock hold during potentially slow stats collection.
- `cond.Wait()` + `Broadcast()` prevents busy polling when there are no subscribers.
- `pubsub.NewPublisher(100ms, 1024)` hints at bounded buffering/backpressure policy worth tracing in `moby/pubsub` for drop/timeout behavior.

