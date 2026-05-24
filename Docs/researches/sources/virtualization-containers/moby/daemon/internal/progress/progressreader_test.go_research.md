# Research: sources/virtualization-containers/moby/daemon/internal/progress/progressreader_test.go

Source group: `group-032482-622d1b14cecf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/internal/progress/progress.go`

**Purpose**
Defines the core progress event model (`Progress`) plus a small output abstraction (`Output`) and helper emitters (`Update`, `Message`, `Aux`, etc.) for daemon-internal transfer/status reporting.

**Important symbols / configuration**
- `type Progress`:
  - User-facing fields: `ID`, `Message`, `Action`, `Current`, `Total`, `HideCounts`, `Units`, `LastUpdate`.
  - Non-UI payload: `Aux any` (e.g., metadata such as signing/digest info).
- `type Output interface { WriteProgress(Progress) error }`:
  - Decouples event producer from transport/rendering.
- `type chanOutput chan<- Progress` + `ChanOutput(...)`:
  - Adapter that writes events to a channel.
  - Has `defer recover()` panic guard (comment references workaround `#37735`).
- `discardOutput` + `DiscardOutput()`:
  - No-op sink for callers that want to disable progress emission.
- Convenience emitters:
  - `Update`, `Updatef` for action updates.
  - `Message`, `Messagef` for textual messages.
  - `Aux` for side-channel structured data.

**Dependencies**
- Standard lib: `fmt` only (for `Sprintf` formatting helpers).

**Integration role**
Serves as the package’s event contract and transport abstraction used by progress-producing components (notably `progress.Reader` in sibling file). Enables pluggable consumers: channel-based, discard, or custom `Output` implementations.

**Risks / caveats**
- `chanOutput.WriteProgress` swallows panics unconditionally; can hide logic/lifecycle bugs (e.g., sends to closed channels) and makes failures silent.
- Helper functions ignore returned `error` from `WriteProgress`; backpressure or sink failures are not surfaced.
- `Aux any` is loosely typed; consumers must coordinate schema out-of-band.

**Study notes**
Focus on `Progress` semantics (`Message` vs `Action` + counts + `LastUpdate`) and where downstream formatting/rendering interprets these fields.

---

## `sources/virtualization-containers/moby/daemon/internal/progress/progressreader.go`

**Purpose**
Wraps an `io.ReadCloser` to emit periodic byte-progress events while data is being read, with throttling to limit update frequency.

**Important symbols / configuration**
- `type Reader` fields:
  - Data path: `in io.ReadCloser`.
  - Reporting: `out Output`, `id`, `action`.
  - Progress state: `size`, `current`, `lastUpdate`.
  - Rate control: `rateLimiter *rate.Limiter`.
- `NewProgressReader(...)`:
  - Initializes limiter at `rate.Every(100*time.Millisecond), burst=1`.
- `Read(buf)` logic:
  - Increments `current` by bytes read.
  - Emits when:
    - delta since last update exceeds `updateEvery`, or
    - an error occurs (including EOF path).
  - `updateEvery` default `512 KiB`; shrinks to ~1% of total when 1% is smaller.
- `Close()`:
  - If closed before full read (`current < size`), forces a “full bar” update by setting `current=size` and emitting.
- `updateProgress(last bool)`:
  - Emits when `last`, or complete (`current == size`), or limiter allows.
  - Sets `LastUpdate` only when caller flags `last`.

**Dependencies**
- Standard lib: `io`, `time`.
- External: `golang.org/x/time/rate` for throttling.

**Integration role**
Acts as instrumentation middleware around stream reads (likely pulls/pushes/copies), translating byte consumption into `Progress` events consumable by any `Output` backend defined in `progress.go`.

**Risks / caveats**
- Not concurrency-safe; shared `Reader` across goroutines would race on counters.
- If `size <= 0`, percent-based tuning is skipped; behavior falls back to fixed threshold.
- `Close()` may emit synthetic completion (`current=size`) even when transfer did not really complete; this is intentional for UI closure but semantically approximate.
- `WriteProgress` errors are dropped, so reporting failures do not affect read path.

**Study notes**
Trace conditions for event emission carefully (`delta`, `err`, limiter, forced close behavior); this explains test expectations and UI behavior near EOF/premature termination.

---

## `sources/virtualization-containers/moby/daemon/internal/progress/progressreader_test.go`

**Purpose**
Validates `Reader.Close()` emission behavior for two edge cases: premature close should produce output; fully consumed stream should close silently.

**Important symbols / configuration**
- `TestOutputOnPrematureClose`:
  - Reads only part of content via `io.ReadFull`.
  - Drains any prior events.
  - Calls `pr.Close()` and expects at least one event afterward.
- `TestCompleteSilently`:
  - Reads entire content via `io.ReadAll`.
  - Drains any prior events.
  - Calls `pr.Close()` and expects no new event.
- Uses buffered `progressChan` + `ChanOutput` for deterministic non-blocking assertions.
- Uses select+default drain loops to clear stale events before close assertions.

**Dependencies**
- Standard lib only: `bytes`, `io`, `testing`.
- Indirectly depends on production behavior of `NewProgressReader`, `Close`, and channel output adapter.

**Integration role**
Regression safety net for close-time progress semantics in transfer pipelines; ensures UI/reporting behavior remains stable when callers close readers at different lifecycle points.

**Risks / caveats**
- Tests assert only presence/absence of an event, not event payload correctness (`Current`, `Total`, `LastUpdate`), so content regressions could pass.
- Channel buffering avoids blocking but may mask timing/backpressure patterns present in real sinks.

**Study notes**
Useful for understanding intended contract: close-after-partial-read must finalize progress output; close-after-complete-read must avoid duplicate terminal noise.

