# Research: sources/virtualization-containers/moby/client/pkg/progress/progressreader_test.go

Source group: `group-032362-59818ef87d70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/client/pkg/progress/progress.go`

**Purpose**
Defines the core progress data model (`Progress`) and a small output abstraction (`Output`) used to emit transfer/action status updates independent of UI transport.

**Important symbols / configuration**
- `type Progress`:
  - Identity/text: `ID`, `Message`, `Action`
  - Quantitative state: `Current`, `Total`
  - Formatting hints: `HideCounts`, `Units`
  - Metadata: `Aux` (non-UI payload), `LastUpdate`
- `type Output interface { WriteProgress(Progress) error }`
- `ChanOutput(chan<- Progress) Output`:
  - Adapter over channel send.
  - `chanOutput.WriteProgress` recovers from panic (`FIXME` comment references `#37735`), then returns `nil`.
- `DiscardOutput() Output`:
  - No-op sink for callers that want to disable progress emission.
- Convenience emitters:
  - `Update`, `Updatef`, `Message`, `Messagef`, `Aux`
  - All ignore returned error (`_ = ...`).

**Dependencies**
- Standard library only: `fmt` for formatted message/action helpers.

**Integration role**
Acts as the shared contract between producers (e.g., `progress.Reader`) and consumers (CLI renderer, JSON streamers, or channel-based pipelines). `Aux` enables side-channel metadata without coupling to display formatting.

**Risks / edge cases**
- Panic recovery in channel writer masks close/send misuse and drops signal silently.
- Ignoring `WriteProgress` errors globally reduces backpressure/error visibility.
- `Aux any` is untyped; consumers must coordinate schema externally.

**Study notes**
- Distinction between `Message` and `Action` implies two UX modes (status text vs progress-bar action).
- `LastUpdate` is a signaling bit likely important to renderers for final flush/cleanup behavior.

---

### `sources/virtualization-containers/moby/client/pkg/progress/progressreader.go`

**Purpose**
Wraps an `io.ReadCloser` to track bytes read and periodically emit progress updates through `Output`.

**Important symbols / configuration**
- `type Reader` fields:
  - Input/output wiring: `in io.ReadCloser`, `out Output`
  - Progress state: `size`, `current`, `lastUpdate`, `id`, `action`
  - Throttling: `rateLimiter *rate.Limiter`
- `NewProgressReader(...)`:
  - Configures limiter at `1 event / 100ms` (`rate.Every(100*time.Millisecond), burst=1`).
- `Read(buf)` logic:
  - Increments `current` by read count.
  - Emits at threshold `updateEvery`:
    - Default `512 KiB`
    - If `size > 0`, lowers threshold to ~1% of total when 1% is smaller than 512 KiB.
  - Forces update on terminal read (`err != nil`), with `last=true` only when `err != nil && read == 0`.
- `Close()`:
  - If closed before full read (`current < size`), sets `current = size` and emits a final non-last update.
- `updateProgress(last bool)`:
  - Emits when `last`, or complete (`current == size`), or limiter allows.

**Dependencies**
- `io`, `time`
- External: `golang.org/x/time/rate` for emission throttling.

**Integration role**
Provides low-overhead progress telemetry during stream consumption (pull/push/load-like flows), decoupled via `Output` so callers can route events to channels, UI, or discard.

**Risks / edge cases**
- `p.out.WriteProgress(...)` return value is ignored in `updateProgress`; failures are silent.
- `Close()` synthetic completion (`current = size`) can display full completion even if source ended early by caller choice.
- `last` flag semantics depend on EOF-style read (`read==0 && err!=nil`), so premature close path does not set `LastUpdate=true`.

**Study notes**
- Dual gating (byte threshold + rate limiter) balances responsiveness and spam control.
- Size-aware 1% rule improves UX for small streams where 512 KiB would emit too infrequently.

---

### `sources/virtualization-containers/moby/client/pkg/progress/progressreader_test.go`

**Purpose**
Validates close-time emission behavior of `progress.Reader` for premature close vs fully consumed reads.

**Important symbols / scenarios**
- `TestOutputOnPrematureClose`:
  - Reads only part of payload.
  - Drains channel, then calls `pr.Close()`.
  - Expects at least one progress event on close.
- `TestCompleteSilently`:
  - Reads full payload via `io.ReadAll(pr)`.
  - Drains channel, then calls `pr.Close()`.
  - Expects no additional event on close.

**Dependencies**
- `bytes`, `io`, `testing`
- Uses `io.NopCloser(bytes.NewReader(...))` and `ChanOutput` channel sink.

**Integration role**
Locks in contract that close emits a “completion-like” update only for incomplete reads, preventing duplicate/noisy close events after normal completion.

**Risks / gaps**
- Tests do not assert event contents (`Current`, `Total`, `LastUpdate`, `Action`, `ID`), only presence/absence.
- Buffered channel (`cap=10`) avoids blocking, so behavior under unbuffered/slow consumers is not covered.
- Rate-limiter interaction is not directly tested (timing-independent assertions only).

**Study notes**
- Drain loops intentionally isolate close-triggered emissions from prior read-triggered emissions.
- These tests encode UX expectation more than strict protocol shape.

