# Research: sources/virtualization-containers/moby/daemon/events/events_test.go

Source group: `group-032418-f4d5990a3063`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/events/events.go`

**Purpose**
Implements the daemon’s in-memory event bus: stores a bounded history and publishes live events to subscribers via `pubsub`.

**Important symbols / configuration**
- `const eventsLimit = 256`: max retained historical events.
- `const bufferSize = 1024`: pubsub channel buffer size.
- `type Events { mu, events, pub }`: mutex-protected ring-like slice + publisher.
- `New()`: initializes empty history and `pubsub.NewPublisher(100*time.Millisecond, bufferSize)` (slow consumers get skipped after 100ms publish deadline).
- `Subscribe()`: returns snapshot of current buffered events + live channel + cancel func.
- `SubscribeTopic(since, until, ef)`: snapshot filtered by time and optional predicate, then subscribes with optional topic filter.
- `PublishMessage()`: increments metric, appends/rotates bounded history, then broadcasts.
- `loadBufferedEvents()`: reverse-scan by `TimeNano`, applies `[since, until]` and optional topic filter.
- `Log()`: helper to emit local-scope message with current UTC timestamps.
- `Close()`: closes publisher safely for nil receiver/publisher.

**Dependencies**
- `github.com/moby/moby/api/types/events` for event schema.
- `github.com/moby/pubsub` for fan-out subscriptions.
- `github.com/moby/moby/v2/daemon/internal/metrics` for counters/gauges.
- stdlib `sync`, `time`.

**Integration role**
Core backend for Docker daemon `/events` streaming behavior: combines replay of recent events with live subscription and supports filtered subscription setup.

**Risks / edge cases**
- `SubscribeTopic` topic closure uses `m.(eventtypes.Message)`; unsafe if non-message published on same publisher.
- `loadBufferedEvents` only replays when `since` or `until` is set; zero/zero intentionally yields no history.
- Event eviction uses slice copy (`O(n)` per full-buffer publish); acceptable at 256, but still per-event work.
- Subscriber metric accounting depends on callers invoking `Evict`/cancel; leaks can skew subscriber gauge.

**Study notes**
- Replay ordering is preserved chronologically by reverse iteration + front insertion.
- Locking strategy: lock only around history/snapshot and subscription creation; publish happens unlocked to avoid blocking producers.

---

### FILE: `sources/virtualization-containers/moby/daemon/events/events_test.go`

**Purpose**
Validates event bus behavior: fan-out delivery, bounded history semantics, publish timeout behavior, and buffered time-window filtering regressions.

**Important symbols / scenarios**
- `TestEventsLog`: two subscribers receive same logged message; validates fields and subscriber count.
- `TestEventsLogTimeout`: ensures `Log()` does not block indefinitely with subscriber present.
- `TestLogEvents`: verifies `eventsLimit` truncation and replay/live boundary:
  - after `eventsLimit+16` events, replay starts at `action_16`.
  - live stream continues from `action_272`.
- `TestLoadBufferedEvents`, `TestLoadBufferedEventsOnlyFromPast`, `TestIgnoreBufferedWhenNoTimes`: regression coverage for historical bugs in since/until handling and zero-time behavior.
- Uses parsed fixture lines via `eventstestutils.Scan` and time parsing via `timestamp.Parse`.

**Dependencies**
- `gotest.tools/v3/assert` + `cmp` helpers.
- internal test utility parser `daemon/events/testutils`.
- internal timestamp parser.

**Integration role**
Acts as contract tests for daemon event API semantics, especially replay correctness and known issue regressions (`#20999`, `#13753`).

**Risks / gaps**
- Concurrency timing relies on small sleeps/timeouts; potential flakiness in slow CI environments.
- Does not stress high subscriber churn, close behavior, or metric correctness.
- Tests assume type sent through channels is always `events.Message`.

**Study notes**
- Useful to understand intended replay semantics: history is not returned unless temporal bounds are provided.
- Confirms design intent that live events and replay are separate phases in subscription flow.

---

### FILE: `sources/virtualization-containers/moby/daemon/events/filter.go`

**Purpose**
Defines event filtering logic used to include/exclude daemon events based on query args (`type`, `event`, object IDs/names, labels, scope, image, etc.).

**Important symbols / configuration**
- `type Filter { filter filters.Args }`: wraps generic filter args.
- `Include(ev)`: conjunction of all match checks (`event`, `type`, `scope`, resource-specific keys, labels).
- `matchEvent()`: special-case fuzzy matching for `health_status`, `exec_create`, `exec_start` to support action suffix forms (historical compatibility fix).
- `fuzzyMatchName()`: matches resource filters against `Actor.ID` or `Actor.Attributes["name"]`.
- `matchImage()`: matches both ID and image/name attrs, plus tag-stripped forms.
- `stripTag()`: normalizes image reference with `reference.ParseNormalizedNamed` and `FamiliarName`.

**Dependencies**
- `daemon/internal/filters` for match primitives (`ExactMatch`, `FuzzyMatch`, `MatchKVList`, etc.).
- `github.com/distribution/reference` for image name normalization.
- `api/types/events` for event types/schema.

**Integration role**
Implements server-side filtering for event stream subscriptions, including replay filtering in `SubscribeTopic` and live topic filtering.

**Risks / edge cases**
- Behavior depends heavily on exact filter key naming (`container`, `image`, `label`, etc.); mismatched client keys silently produce no matches.
- Fuzzy matching on names/IDs can produce broader matches than expected.
- `stripTag` returns original input on parse failure, so malformed image names bypass normalization.
- Filter semantics are ANDed globally; combining many keys can unintentionally over-constrain results.

**Study notes**
- Compatibility behavior around `event` fuzzy matching is deliberate and tied to historical issue handling.
- Image matching is intentionally cross-type (image and container events) to support “containers from image” queries.

