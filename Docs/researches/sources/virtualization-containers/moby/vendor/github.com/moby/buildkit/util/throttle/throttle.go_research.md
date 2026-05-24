# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/throttle/throttle.go

Source group: `group-033700-7b5b054d1773`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/throttle/throttle.go`

### Purpose
Provides lightweight call-rate control wrappers for `func()` callbacks:
- `Throttle(d, f)`: delayed/“trailing-ish” execution (sleep before `f`)
- `After(d, f)`: immediate/“leading-ish” execution (call `f`, then sleep)

Both coalesce many trigger calls into at most one execution per interval cycle.

### Important symbols and configuration
- `Throttle(d time.Duration, f func()) func()`
- `After(d time.Duration, f func()) func()`
- Internal `throttle(d, f, wait bool)`:
  - `wait=true` (`Throttle`): `sleep(d)` then `f()`
  - `wait=false` (`After`): `f()` then `sleep(d)`
- State:
  - `next bool`: whether at least one call is pending
  - `running bool`: whether worker goroutine is active
  - `mu sync.Mutex`: protects both flags

### Dependencies
- Standard library only:
  - `sync` for mutex
  - `time` for interval sleeping

### Integration role
A reusable utility in BuildKit vendored code to prevent high-frequency repeated callback execution (event storms, repeated signals, noisy updates) without pushing back on callers. Caller invokes returned closure freely; utility serializes and throttles actual `f` executions in a background goroutine.

### Risks / edge cases
- No cancellation/context support; goroutine stops only when no pending `next`.
- If `f` is slow/blocking, effective execution cadence becomes `f` duration plus throttle behavior.
- Calls are coalesced (boolean pending flag), so per-call granularity is intentionally lost.
- `f` panic is not recovered here (will propagate as normal goroutine panic behavior).
- Returned function is non-blocking and may execute `f` asynchronously, which can surprise callers expecting sync behavior.

### Study notes
- This is a hybrid throttle/debounce pattern with two modes rather than strict token-bucket style throttling.
- `next` as a boolean (not counter) is a deliberate “at least once more” signal.
- `Throttle` (`wait=true`) delays first execution by `d`; `After` executes first call immediately, then enforces quiet period.

