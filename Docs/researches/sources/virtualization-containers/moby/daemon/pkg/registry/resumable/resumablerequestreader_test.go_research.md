# Research: sources/virtualization-containers/moby/daemon/pkg/registry/resumable/resumablerequestreader_test.go

Source group: `group-032635-1c7bfb2d6fa9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/moby/daemon/pkg/registry/resumable/resumablerequestreader.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/pkg/registry/resumable/resumablerequestreader.go)

- **Purpose:** Implements an `io.ReadCloser` wrapper (`requestReader`) that transparently retries/resumes HTTP body reads using `Range` headers after transient failures.
- **Important symbols/config:**
  - `requestReader` fields track progress/state: `lastRange`, `totalSize`, `currentResponse`, `failures`, `maxFailures`, `waitDuration`.
  - `NewRequestReader(...)` and `NewRequestReaderWithInitialResponse(...)` construct readers (default backoff base: `5s`).
  - `Read(p []byte)` is core logic:
    - Validates `client`/`request`.
    - On resume (`lastRange != 0` and no active response), sets `Range: bytes=<lastRange>-<totalSize>`.
    - Executes request if needed.
    - Retries request-level errors until `maxFailures`; intermediate failures return `(0, nil)` to allow caller loop to continue.
    - Treats `416` + `lastRange == totalSize` + empty body as `io.EOF`.
    - Requires `206 Partial Content` for resumed fresh requests; otherwise errors `"the server doesn't support byte ranges"`.
    - Auto-detects `totalSize` from `ContentLength` only when input `totalsize == 0`.
    - Converts non-EOF body read errors into `(n, nil)` after cleanup/log to trigger later resume attempts.
  - `Close()` clears response and nils `client`/`request`.
- **Dependencies:** stdlib `net/http`, `io`, `time`, `errors`, `fmt`; logging via `github.com/containerd/log`.
- **Integration role:** Used in registry/image pull paths where large downloads must survive interrupted reads without restarting from byte 0.
- **Risks/edge cases:**
  - Retry contract is nonstandard: returns `nil` error on failure paths, so callers must keep reading rather than treating `0,nil` as immediate completion.
  - `maxFailures` behavior is strict and slightly non-intuitive (`failures+1 != maxFailures` gate).
  - `totalSize` auto-detect fails for unknown/chunked responses (`ContentLength <= 0`).
  - Mutates the shared `http.Request` headers in place (`Range`), and type is not concurrency-safe.
  - Uses `context.TODO()` in logs; no per-request context propagation.
- **Study notes:** Understand this as a stateful stream adapter balancing HTTP semantics (`206`, `416`) with pull resiliency; focus on when it intentionally suppresses errors to permit resume.

### [sources/virtualization-containers/moby/daemon/pkg/registry/resumable/resumablerequestreader_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/pkg/registry/resumable/resumablerequestreader_test.go)

- **Purpose:** Validates resumable reader behavior for initialization errors, retry thresholds, resume protocol checks, EOF conditions, and happy-path reads.
- **Important symbols/config:**
  - Uses `httptest.NewServer` for controlled HTTP behavior.
  - `errorReaderCloser` simulates body read failures.
  - Key scenarios:
    - Nil client/request and invalid auto-detect size (`totalSize: -1`).
    - Request creation succeeds but `client.Do` fails on malformed URL; verifies retry/not-retry behavior via `maxFailures`.
    - Non-EOF body read error is swallowed (`read=0`, `err=nil`) for resume.
    - `416` terminal EOF case.
    - Missing byte-range support on resumed request triggers explicit error.
    - Normal full reads via `NewRequestReader` and `NewRequestReaderWithInitialResponse`.
- **Dependencies:** `testing`, `net/http/httptest`, `io`, `strings`, `time`; assertions via `gotest.tools/v3/assert` and `cmp`.
- **Integration role:** Encodes expected fault-tolerance semantics relied on by higher-level pull/download code (especially “retry by continuing to read” behavior).
- **Risks/gaps in coverage:**
  - No explicit test of multi-step resume with partial successful reads across multiple reconnects.
  - No verification of backoff timing progression beyond one retry path.
  - No concurrent-use tests (likely intentionally unsupported).
  - No checks for `ContentLength == -1` live server behavior besides constructor error path.
- **Study notes:** The tests document intended API contract more than transport correctness; pay special attention to cases where failures intentionally surface as `nil` error to keep stream consumers moving.

