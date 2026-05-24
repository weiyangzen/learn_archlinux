# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/pull/pullprogress/progress.go

Source group: `group-033684-b318e0dfcaad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/pull/pullprogress/progress.go`

**Purpose**
- Adds pull/download progress reporting around container content reads/fetches.
- Wraps `content.Provider.ReaderAt` and `remotes.Fetcher.Fetch` so progress is tracked until close/finalization.

**Important symbols / behavior**
- `PullManager`: combines `content.IngestManager` + `content.Manager` for ingest status and content info lookups.
- `ProviderWithProgress.ReaderAt(...)` and `FetcherWithProgress.Fetch(...)`:
  - delegate to underlying provider/fetcher,
  - create `context.WithCancelCause`,
  - spawn `trackProgress(...)`,
  - return wrapped reader that cancels tracking on `Close()`.
- `readerAtWithCancel.Close()` / `readerWithCancel.Close()`:
  - cancel with `context.Canceled` cause,
  - wait up to `1s` for tracking goroutine (`doneCh`), warn on timeout.
- `trackProgress(...)`:
  - polls every `150ms`,
  - uses `remotes.MakeRefKey(ctx, desc)` to query `manager.Status`,
  - writes incremental progress via `progress.NewFromContext(ctx)`,
  - if ingest status not found, falls back to `manager.Info(desc.Digest)` and emits completed status.

**Dependencies**
- Containerd: `content`, `remotes`, `errdefs`.
- BuildKit utilities: `bklog`, `progress`.
- OCI descriptor: `ocispecs.Descriptor`.
- Error/logging libs: `pkg/errors`, `logrus`.
- Go runtime libs: `context`, `io`, `time`.

**Integration role**
- Sits at pull I/O boundary: caller keeps normal read/fetch API, but BuildKit progress UI/log pipeline gets live byte offsets and completion timestamps.
- Handles parallel-pull edge by adjusting `started` if `Info.CreatedAt` predates local start.

**Risks / edge cases**
- Progress goroutine relies on `Close()` or parent context cancellation; misuse can leave tracker running longer than expected.
- `int(...)` casts from offsets/sizes can overflow on 32-bit platforms.
- `progress.NewFromContext` return errors are ignored; missing writer silently drops progress.
- Uses `context.TODO()` after cancellation for one final status/info pass; if manager calls block, shutdown could delay.

**Study notes**
- The “final status” logic intentionally performs one last manager query after cancellation.
- `ErrNotFound` from ingest status is expected transition path to content `Info`-based completion.
- Timeout warning in `Close()` is a diagnostic for stuck progress tracking rather than pull failure.

