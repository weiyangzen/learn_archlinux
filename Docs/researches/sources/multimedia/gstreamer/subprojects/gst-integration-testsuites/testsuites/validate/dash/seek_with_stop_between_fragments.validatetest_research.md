# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/dash/seek_with_stop_between_fragments.validatetest

Source group: `group-024147-a6e7ad38101c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/dash/retry_backoff_time.validatetest`

- **Purpose**: Validates DASH recovery behavior with time-based HTTP 503 outages, specifically retry backoff timing for manifest and first chunk fetches.
- **Important symbols/configuration**:
  - `meta`: `handles-states=true`, `ignore-eos=true`, `allow-errors=true`, `playbin3` with fake sinks.
  - `expected-issues`: tolerates known failures during intentional outage windows and teardown race.
  - HTTP admin endpoints via `set-vars`: `status_rules_uri`, `start_count_uri`, `failure_count_uri`.
  - Retry tuning on all matching elements:
    - `souphttpsrc::retry-backoff-factor=0.50`
    - `dashdemux2::retry-backoff-factor=0.50`
  - Assertions via `expected-response` on failure counts (`0` before play, `2` after successful recovery plays).
- **Dependencies**:
  - Local validate HTTP server (`start-http-server`) serving DASH WebM fixtures plus admin control APIs.
  - GStreamer elements: `playbin3`, `souphttpsrc`, `dashdemux2`, fakesinks.
- **Integration role**:
  - Exercises end-to-end retry/backoff timing path from URI source through DASH demux and playback lifecycle (`play` → `set-state null`).
  - Confirms retry behavior both for MPD and segment fetches.
- **Risks**:
  - Time-based checks (`during=5.0`, `2.0`) are inherently flaky under scheduler/load variance.
  - Error matching depends on message text regex; wording changes can break test expectations.
  - Script comments indicate known racy teardown issue already whitelisted.
- **Study notes**:
  - Compare with default `retries` semantics in `souphttpsrc` and `adaptivedemux`.
  - Verify whether `dashdemux2` property usage is still current across plugin versions.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/dash/retry_on_failure.validatetest`

- **Purpose**: Validates retry limits by count (`repeat`) rather than duration, covering failure then recovery for MPD and first chunk.
- **Important symbols/configuration**:
  - `meta`: similar tolerant error policy; adds expected fragment-level failure pattern:
    - `Fragment downloading has failed consecutive times`.
  - Fault injection through `/admin/status-rules` with `repeat`:
    - `output.mpd` fails 3 times → expected play failure.
    - `chunk-stream0-00001.webm` fails 3 times → expected demux failure.
    - Repeat `2` for MPD/chunk → expected successful play.
- **Dependencies**:
  - Same validate HTTP server/admin API and DASH fixture.
  - GStreamer path uses `playbin3`; comments reference `adaptivedemux` retry limit.
- **Integration role**:
  - Regression coverage for maximum consecutive retry behavior at both manifest and segment layers.
  - Ensures pipeline still succeeds when failures remain below retry threshold.
- **Risks**:
  - Strong coupling to exact default retry count assumptions (`3`) in involved elements.
  - Duplicate `scenario::execution-error` expectations may hide unexpected failures if too broad.
  - Message-regex dependence may be brittle across localization/log wording changes.
- **Study notes**:
  - Cross-check where retry limit is configured (element properties vs hardcoded defaults).
  - Review if retries are per-resource, per-request, or reset across state transitions.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/dash/seek_with_stop_between_fragments.validatetest`

- **Purpose**: Validates seek behavior with explicit stop range (`start`/`stop`) during DASH playback.
- **Important symbols/configuration**:
  - `meta`: `needs-http-server=true`, `ignore-eos=true`.
  - Pipeline arg uses `uridecodebin3` on DASH MPD, linked to `fakevideosink sync=true`.
  - `validateflow` config on `i:sink`:
    - Ignores `tag` events.
    - `buffers-checksum=as-id` for buffer identity/check consistency.
  - Test sequence: `pause` → accurate flushing `seek(start=5.70, stop=7.00)` → `play` → `crank-clock repeat=33` → `stop`.
- **Dependencies**:
  - HTTP server at fixed URI/port (`127.0.0.1:8079`) serving DASH defaults.
  - `uridecodebin3`, `fakevideosink`, validateflow checker.
- **Integration role**:
  - Focused scenario for demux/decode seek handling with stop boundary between fragments.
  - Uses controlled clock progression to drive deterministic segment advancement.
- **Risks**:
  - Fixed port/URL assumption (`8079`) may conflict in parallel test environments.
  - `crank-clock repeat=33` is timing-sensitive; behavior may drift if fragment durations/test media change.
- **Study notes**:
  - Correlate `start/stop` values with actual segment boundaries in `output.mpd`.
  - Inspect validateflow checksum expectations against fragment-switch behavior.

