# Research: sources/virtualization-containers/buildah/vendor/github.com/openshift/imagebuilder/imageprogress/progress.go

Source group: `group-027812-d675fb2bc6dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/openshift/imagebuilder/imageprogress/progress.go`

**Purpose**
- Core progress-ingestion engine for Docker-style JSON status streams during image pull/push.
- Parses line-by-line JSON, tracks per-layer state, and emits aggregated reports with throttling.

**Important symbols/configuration**
- `progressLine`, `progressDetail`: decode Docker progress JSON (`id`, `status`, `progressDetail`, `error`).
- `layerStatus` enum + `layerStatusFromDockerString(...)`: maps Docker status strings into internal states (`pending`, `downloading`, `extracting`, `complete`, `pushing`).
- `report` (`map[layerStatus]*layerDetail`): aggregate counts and byte progress; helper methods:
  - `count(...)`, `percentProgress(...)`, `totalCount()`, `String()`.
- `newWriter(reportFn, layersChangedFn)`: shared constructor used by pull/push writers.
- `imageProgressWriter`:
  - Lazily creates `io.Pipe` on first `Write`.
  - Background decoder goroutine (`readingGoroutine`/`readProgress`).
  - State gating via:
    - `defaultStableThreshhold = 10`: waits for repeated same layer-count observations.
    - `defaultProgressTimeThreshhold = 30s`: emits periodic report even without state-count change.
- `islayerStatus(...)`: filters non-layer/noise lines (empty ID, non-hex ID, `"Retrying..."` statuses).
- `getError(...)`: turns daemon-provided error string into returned `error`.
- `createReport(...)`: folds latest per-layer snapshot into aggregate.

**Dependencies**
- Stdlib: `encoding/json`, `io`, `sync`, `time`, `strings`, `bytes`, `fmt`, `errors`.
- External: `go.podman.io/storage/pkg/regexp` (`Delayed` regexp for layer-ID validation).

**Integration role**
- This is the reusable backend for both pull and push progress paths.
- Accepts raw JSON stream bytes and triggers higher-level message formatters via `reportFn`.

**Risks / edge cases**
- Division-by-zero risk is avoided in `percentProgress`, but pull/push reporters divide by `r.totalCount()` without local guard; stability gating likely reduces this risk, but it is still a coupling assumption.
- Stable-layer gating (`stableThreshhold`) can delay first visible progress on small/fast operations.
- Status-string mapping is explicit; unknown/new daemon statuses fall back to `pending`, potentially under-reporting real phase.
- Field name typo (`Threshhold`) is harmless but can reduce readability/grep consistency.

**Study notes**
- Key design pattern: decouple stream parsing (`newWriter`) from semantic reporting (`reportFn`, `layersChangedFn`).
- Snapshot model stores only latest line per layer ID; aggregates represent current state, not event history.


### `sources/virtualization-containers/buildah/vendor/github.com/openshift/imagebuilder/imageprogress/pull.go`

**Purpose**
- Pull-specific reporting wrapper on top of shared progress writer.
- Converts aggregate report into human-readable pull progress messages.

**Important symbols/configuration**
- `NewPullWriter(printFn)`: returns `io.WriteCloser` using `newWriter(pullReporter, pullLayersChanged)`.
- `pullReporter(printFn)`:
  - Tracks one-way `extracting` flag in closure.
  - Emits:
    - `"Pulled X/Y layers, Z% complete"` during download/transition.
    - Once downloading/pending are zero and extracting exists: emits `"100% complete"` + `"Extracting"` exactly once.
  - Percent formula:
    - complete/extracting layers count as fully done.
    - downloading layers contribute weighted byte progress via `percentProgress(statusDownloading)`.
- `pullLayersChanged(older, newer)`:
  - Change trigger keyed to `(complete + extracting)` count delta.

**Dependencies**
- Stdlib: `fmt`, `io`.
- Internal dependency on `report` helpers and `layerStatus` constants from `progress.go`.

**Integration role**
- Supplies pull semantics (including extracting phase messaging) while reusing generic stream parser/throttling.
- Expected to be wired into code paths that receive Docker pull JSON output and want concise progress lines.

**Risks / edge cases**
- Uses `r.totalCount()` as divisor without explicit zero check.
- `extracting` closure state is sticky; once set, further reports are suppressed by design.
- Treating `statusExtracting` as completed in percentage can present 100% before extraction fully finishes (intentional UX choice).

**Study notes**
- Pull logic optimizes for user-facing phase transitions rather than exact byte-true completion semantics.
- `pullLayersChanged` intentionally ignores pure byte-progress changes; time threshold in core writer backfills periodic updates.


### `sources/virtualization-containers/buildah/vendor/github.com/openshift/imagebuilder/imageprogress/push.go`

**Purpose**
- Push-specific reporting wrapper using shared progress machinery.
- Emits human-readable push completion percentage.

**Important symbols/configuration**
- `NewPushWriter(printFn)`: constructs writer with `pushReporter` and `pushLayersChanged`.
- `pushReporter(printFn)`:
  - Percent formula:
    - complete layers fully counted.
    - pushing layers weighted by byte progress (`percentProgress(statusPushing)`).
  - Emits `"Pushed X/Y layers, Z% complete"`.
- `pushLayersChanged(older, newer)`:
  - Triggers on `statusComplete` count changes only.

**Dependencies**
- Stdlib: `fmt`, `io`.
- Internal: `report`, `statusComplete`, `statusPushing`, shared writer from `progress.go`.

**Integration role**
- Push-specific policy layer over common parser/aggregator.
- Keeps push output behavior parallel to pull but with simpler phase model.

**Risks / edge cases**
- Same implicit non-zero `r.totalCount()` assumption as pull.
- If daemon status vocabulary changes and mapping misses push-related states, percent may lag or flatten until known states appear.
- Completion-trigger-only change detection can miss visible progress between completions; periodic threshold reporting in core writer mitigates this.

**Study notes**
- Push path is intentionally minimal compared to pull (no extracting phase state machine).
- Progress fidelity mostly depends on daemon-reported `progressDetail` in `statusPushing` lines.

