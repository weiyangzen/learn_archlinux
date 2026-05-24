# Research: sources/virtualization-containers/moby/vendor/cloud.google.com/go/compute/metadata/syscheck_windows.go

Source group: `group-032830-7f85c8d07913`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/cloud.google.com/go/compute/metadata/CHANGES.md`
- **Purpose:** Upstream release history for `cloud.google.com/go/compute/metadata`; useful to infer behavior changes in vendored code.
- **Important symbols/configuration:** Version milestones show notable shifts:
  - `v0.9.0`: retries on HTTP `429`.
  - `v0.8.x`: `UseDefaultClient` path fixes, separate subscription client, timeout handling for subscribe flow.
  - `v0.7.0+`: context-aware GCE detection/cancelation and debug logging support.
- **Dependencies/integration role:** No runtime impact; serves as provenance/change-audit input for the vendored package.
- **Risks:** Mismatch risk between this changelog and actual vendored source if partial backports happened.
- **Study notes:** For incident/debug work, correlate behavior with `retry.go`, `metadata.go` (`SubscribeWithContext`, `NewWithOptions`) against listed versions.

## `sources/virtualization-containers/moby/vendor/cloud.google.com/go/compute/metadata/LICENSE`
- **Purpose:** Apache 2.0 license text governing redistribution/use of this vendored module.
- **Important symbols/configuration:** Standard Apache-2.0 clauses: copyright/patent grant, NOTICE retention, modification marking.
- **Dependencies/integration role:** Legal/compliance dependency for distributing Moby with vendored Google metadata client.
- **Risks:** Compliance risk if NOTICE/license propagation is omitted in downstream packaging.
- **Study notes:** Keep this with vendored source and ensure third-party license aggregation includes it.

## `sources/virtualization-containers/moby/vendor/cloud.google.com/go/compute/metadata/README.md`
- **Purpose:** High-level module description and install/reference pointers.
- **Important symbols/configuration:** Module import path `cloud.google.com/go/compute/metadata`.
- **Dependencies/integration role:** Developer-facing orientation only; no runtime logic.
- **Risks:** README can lag behind actual API evolution in vendored snapshot.
- **Study notes:** Use package docs/source as canonical behavior reference, not README alone.

## `sources/virtualization-containers/moby/vendor/cloud.google.com/go/compute/metadata/log.go`
- **Purpose:** Internal structured logging helpers for HTTP request/response debug logs without pulling `gax-go` dependency.
- **Important symbols/configuration:**
  - `noOpHandler`: disables logging by default.
  - `httpRequest`/`httpResponse`: lazy `slog.LogValuer` wrappers.
  - `processPayload`: attempts JSON decode/compact for payload logging.
- **Dependencies:** `log/slog`, `net/http`, `encoding/json`, `bytes`, `strings`.
- **Integration role:** Used by `metadata.go` request path (`c.logger.DebugContext`) to emit structured metadata traffic logs.
- **Risks:** Possible sensitive metadata leakage in logs if debug logging is enabled; payload processing assumes non-empty slice when called.
- **Study notes:** Logging is opt-in via `Options.Logger`; default path is safe/no-op.

## `sources/virtualization-containers/moby/vendor/cloud.google.com/go/compute/metadata/metadata.go`
- **Purpose:** Core client implementation for querying GCE metadata service, environment detection, subscriptions, and convenience wrappers.
- **Important symbols/configuration:**
  - Constants: `metadataIP`, `GCE_METADATA_HOST`, `userAgent`.
  - Global `defaultClient` with two HTTP clients: normal (`hc`) and subscription (`subClient` without timeout).
  - `Options` with `Client`, `Logger`, `UseDefaultClient`.
  - Error types: `NotDefinedError`, `Error`.
  - Detection: `OnGCEWithContext` uses parallel HTTP probe + DNS probe, plus OS hints (`systemInfoSuggestsGCE`).
  - Request path: `getETagWithSubClient` includes retry loop (`newRetryer`), metadata headers, context-aware sleep.
  - Subscription: long-poll with `wait_for_change=true&last_etag=...`.
- **Dependencies:** stdlib networking/http/context/json/url/sync/time plus local `retry*.go`, `syscheck*.go`, `log.go`.
- **Integration role:** This is the package API surface used by consumers (and transitively by Moby components that rely on GCP metadata behavior).
- **Risks:**
  - Global memoization in `OnGCEWithContext` (`sync.Once`) can lock in first-result for process lifetime.
  - `SubscribeWithContext` uses `time.Sleep` on non-cancel errors (`failedSubscribeSleep`), so cancellation responsiveness is weaker on that branch.
  - `GCE_METADATA_HOST` override can redirect metadata calls; useful for tests but security-sensitive if untrusted env.
  - Cached values (`projID`, `projNum`, `instID`) are process-global and never invalidated.
- **Study notes:** Key behavior to audit with outages is retry + timeout interaction (`newDefaultHTTPClient`, backoff, context deadlines).

## `sources/virtualization-containers/moby/vendor/cloud.google.com/go/compute/metadata/retry.go`
- **Purpose:** Retry policy and exponential backoff implementation for metadata HTTP calls.
- **Important symbols/configuration:**
  - `maxRetryAttempts = 5`.
  - Backoff starts at `100ms`, multiplier `2`, max `30s`, with jitter.
  - `shouldRetry`: retries on `5xx`, `429`, `io.ErrUnexpectedEOF`, transient syscall/network-temporary errors, and wrapped errors.
- **Dependencies:** `context`, `net/http`, `io`, `math/rand`, `time`.
- **Integration role:** Called from `metadata.go` request loop to decide retry and delay.
- **Risks:** Worst-case latency can grow significantly without caller deadlines; jitter uses global `math/rand` source.
- **Study notes:** Recent changelog aligns with explicit `429` retry handling here.

## `sources/virtualization-containers/moby/vendor/cloud.google.com/go/compute/metadata/retry_linux.go`
- **Purpose:** Linux-specific transient syscall classification used by retry logic.
- **Important symbols/configuration:** `init()` sets `syscallRetryable` for `ECONNRESET` and `ECONNREFUSED`.
- **Dependencies:** `errors`, `syscall`; build tag `linux`.
- **Integration role:** Extends cross-platform `shouldRetry` with Linux socket-level retryability.
- **Risks:** Limited errno set; other transient Linux network errors may still be treated as non-retryable.
- **Study notes:** Platform behavior differs by build target; compare with non-Linux fallback (`false`).

## `sources/virtualization-containers/moby/vendor/cloud.google.com/go/compute/metadata/syscheck.go`
- **Purpose:** Default OS fallback for GCE system-hint detection.
- **Important symbols/configuration:** `systemInfoSuggestsGCE` always `false` on non-Windows/non-Linux builds.
- **Dependencies:** none; build tag `!windows && !linux`.
- **Integration role:** Influences `OnGCEWithContext` “try harder” path timeout behavior.
- **Risks:** Non-linux/windows environments skip BIOS/registry hint optimization and may rely on first network probe.
- **Study notes:** This is intentionally conservative to avoid false positives.

## `sources/virtualization-containers/moby/vendor/cloud.google.com/go/compute/metadata/syscheck_linux.go`
- **Purpose:** Linux heuristic for local GCE hinting via DMI product name.
- **Important symbols/configuration:** Reads `/sys/class/dmi/id/product_name`; matches `Google` or `Google Compute Engine`.
- **Dependencies:** `os`, `strings`; build tag `linux`.
- **Integration role:** If true, `OnGCEWithContext` waits longer for second probe before deciding false.
- **Risks:** DMI data may be unavailable in containers/locked-down hosts, reducing detection confidence.
- **Study notes:** Heuristic only affects detection strategy, not metadata query semantics.

## `sources/virtualization-containers/moby/vendor/cloud.google.com/go/compute/metadata/syscheck_windows.go`
- **Purpose:** Windows heuristic for local GCE hinting via registry hardware product name.
- **Important symbols/configuration:** Reads `HKLM\SYSTEM\HardwareConfig\Current\SystemProductName`; checks prefix `Google`.
- **Dependencies:** `golang.org/x/sys/windows/registry`, `strings`; build tag `windows`.
- **Integration role:** Same as Linux syscheck: controls aggressive wait path in `OnGCEWithContext`.
- **Risks:** Registry access failures or nonstandard OEM strings can produce false negatives.
- **Study notes:** Only impacts detection timing/confidence, not request execution once metadata calls are made.

