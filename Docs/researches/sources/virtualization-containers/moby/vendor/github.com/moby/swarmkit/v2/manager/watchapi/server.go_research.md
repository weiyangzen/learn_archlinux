# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/watchapi/server.go

Source group: `group-033829-7c940abcfc3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/watchapi/server.go`

**Purpose**
- Defines lifecycle/state holder for the watch gRPC service.
- Tracks whether the watch subsystem is running and provides coordinated start/stop via context cancellation.

**Important symbols / configuration**
- `Server`:
  - `store *store.MemoryStore`: backing in-memory state store used by watch logic.
  - `mu sync.Mutex`: guards lifecycle fields.
  - `pctx context.Context`: parent runtime context shared with active watch streams.
  - `cancelAll func()`: non-`nil` means running; used to stop all watchers.
- Errors:
  - `errAlreadyRunning`: returned by `Start` if already started.
  - `errNotRunning`: returned by `Stop` if never started/already stopped.
- `Start(ctx)`:
  - Sets `pctx, cancelAll = context.WithCancel(ctx)`.
- `Stop()`:
  - Calls `cancelAll()`, then clears `cancelAll`.

**Dependencies**
- Standard: `context`, `errors`, `sync`.
- Internal: `github.com/moby/swarmkit/v2/manager/state/store` (`MemoryStore` type).

**Integration role**
- Provides process-level watch service lifecycle that `Watch` RPC checks before serving streams.
- `pctx.Done()` is the shutdown signal for all ongoing watch calls.

**Risks / edge cases**
- `Stop` does not clear `pctx`; running state is inferred only from `cancelAll == nil`.
- Lifecycle is mutex-protected, but active callers may retain an old `pctx` reference after `Start`/`Stop` transitions (expected but worth understanding).
- No idempotent success on repeated `Start`/`Stop`; explicit errors instead.

**Study notes**
- Running/not-running is encoded by `cancelAll` presence, not `pctx`.
- This file is a minimal lifecycle gate; event streaming behavior is implemented in `watch.go`.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/watchapi/watch.go`

**Purpose**
- Implements `Watch` gRPC stream: subscribes to store events matching selectors and emits batched watch messages at commit boundaries.

**Important symbols / configuration**
- `Watch(request *api.WatchRequest, stream api.Watch_WatchServer) error`:
  - Validates service is running by reading `s.pctx` under lock.
  - Converts request selectors via `api.ConvertWatchArgs(request.Entries)`.
  - Appends `state.EventCommit{}` to watch args to force commit-boundary flush behavior.
  - Creates watcher with resume support: `store.WatchFrom(s.store, request.ResumeFrom, watchArgs...)`.
  - Sends initial empty `api.WatchMessage{}` handshake before normal event flow.
  - Buffers `events []*api.WatchMessage_Event` and flushes on `state.EventCommit` with `Version`.
  - Honors `request.IncludeOldObject` by nil-ing `OldObject` when false.

**Dependencies**
- API/types: `github.com/moby/swarmkit/v2/api`.
- State/events: `github.com/moby/swarmkit/v2/manager/state`, `.../store`.
- gRPC status mapping: `google.golang.org/grpc/codes`, `status`.

**Integration role**
- Bridges low-level store event channel to API-facing streaming contract.
- Ensures clients can coordinate consistency with:
  - initial empty message (stream establishment signal),
  - commit-versioned event batches,
  - resume-from version support.

**Risks / edge cases**
- Type assertions `event.(api.Event)` and later conversion assumptions can panic if unexpected event types appear.
- Events buffered but only flushed on commit; if stream ends before commit, buffered events are dropped.
- `watch` channel receive path does not check channel close (`event := <-watch`), so behavior depends on `WatchFrom` channel semantics.
- Returns raw `pctx.Err()`/`ctx.Err()` on cancellation; client-facing error mapping is minimal.
- `ConvertWatchArgs` invalid input is correctly mapped to `codes.InvalidArgument`.

**Study notes**
- Commit events are control markers, not emitted as user events; they trigger batch emission and carry `Version`.
- The initial empty `WatchMessage` is part of the consistency contract and should be preserved in any refactor.

