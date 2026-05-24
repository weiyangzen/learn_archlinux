# Research: sources/virtualization-containers/moby/vendor/gotest.tools/v3/poll/check.go

Source group: `group-034541-213b5227fd7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/gotest.tools/v3/poll/check.go`

**Purpose**
- Defines reusable polling checks (`Check`) for asynchronous test conditions used by `WaitOn`.

**Important symbols / behavior**
- `type Check func(t LogT) Result`: check contract; returns `Success`, `Continue`, or `Error`.
- `FileExists(path string) Check`:
  - Uses `os.Stat`.
  - `os.IsNotExist` => logs progress + `Continue(...)`.
  - Other stat errors => `Error(err)`.
  - Exists => `Success()`.
- `Connection(network, address string) Check`:
  - Uses `net.Dial(network, address)`.
  - Dial error => logs + `Continue(...)`.
  - Success => `Success()`.

**Dependencies**
- Stdlib: `os`, `net`.
- Internal coupling to `poll` package types: `LogT`, `Result`, `Continue`, `Success`, `Error`, and `helperT` support for call-site attribution.

**Integration role**
- Ready-made predicates for common integration-test waits (filesystem artifact readiness, socket/service readiness).
- Designed to be passed directly into `WaitOn(...)`.

**Risks / caveats**
- `Connection` does not close successful `net.Dial` connections; repeated polling until success is fine, but successful dial should ideally `Close()` immediately to avoid transient resource leakage.
- `FileExists` treats any non-`IsNotExist` stat failure as hard error (permission or transient FS issues fail immediately).

**Study notes**
- Pattern: return `Continue` for “not ready yet”, `Error` for irrecoverable failure.
- `helperT` usage ensures cleaner failure/log stack traces when called from tests.

---

## FILE: `sources/virtualization-containers/moby/vendor/gotest.tools/v3/poll/poll.go`

**Purpose**
- Core polling framework for async tests: repeatedly run a check until success, fatal error, or timeout.

**Important symbols / configuration**
- Interfaces:
  - `TestingT` (`LogT` + `Fatalf`) = minimal `testing.T` subset for `WaitOn`.
  - `LogT` (`Log`, `Logf`) = logging surface passed into checks.
- Settings:
  - `Settings{Timeout, Delay}` with defaults `10s` and `100ms`.
  - `WithTimeout(...)`, `WithDelay(...)` mutate settings via `SettingOp`.
- Poll result model:
  - `Result` interface: `Error()`, `Done()`, `Message()`.
  - Constructors: `Continue(...)`, `Success()`, `Error(err)`.
- `WaitOn(t, check, pollOps...)`:
  - Applies settings, then loops until timeout or check completion.
  - Runs `check` in a goroutine and selects on `time.After(timeout)` vs result channel.
  - On timeout: `Fatalf("timeout hit after ...")`; uses last check message or `"first check never completed"`.
- `Compare(compare cmp.Comparison) Result`:
  - Adapts `cmp.Comparison` to polling semantics.
  - Uses internal assert buffer; failed comparison becomes `Continue(...)`.

**Dependencies**
- Stdlib: `time`, `fmt`, `strings`.
- External/internal gotest tools:
  - `gotest.tools/v3/assert/cmp`
  - `gotest.tools/v3/internal/assert`
  - `gotest.tools/v3/internal/format`

**Integration role**
- Central utility used by tests waiting for eventually-consistent conditions (process startup, async state transitions, external service readiness).
- `Compare` bridges assertion-style checks into retry-until-true flow.

**Risks / caveats**
- Each iteration launches a goroutine; if `check` blocks indefinitely and timeout fires, goroutine may outlive the test path.
- Unbuffered `chResult` plus `Fatalf` on timeout can leave a sender blocked if check returns after fatal path starts.
- `time.After(config.Timeout)` is single-shot absolute timeout (good), but very small `Delay` can cause high-frequency polling load.
- `Fatalf` makes this unsuitable where non-fatal error collection is required.

**Study notes**
- `WaitOn` semantics are strict:
  - `Result.Error()!=nil` => immediate test failure.
  - `Result.Done()==true` => success exit.
  - Otherwise retry after `Delay`.
- `lastMessage` is important for diagnosing timeout cause; checks should return meaningful `Continue` messages.

