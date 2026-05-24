# Research: sources/virtualization-containers/moby/daemon/internal/lazyregexp/lazyregexp_test.go

Source group: `group-032462-9b078f7d1e40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/internal/lazyregexp/lazyregexp.go`

**Purpose**
- Provides a lazy-compiling wrapper around `regexp.Regexp` so package-level/global regex declarations do not force compile work during init.
- Optimizes startup path while preserving `MustCompile` semantics (panic on invalid regex).

**Important symbols / configuration**
- `type Regexp struct { str string; once sync.Once; rx *regexp.Regexp }`
  - `str` holds pattern until first compile.
  - `once` guarantees one-time compile across goroutines.
  - `rx` stores compiled regex.
- `(*Regexp).re()` + `once.Do(build)` is the lazy gate.
- `(*Regexp).build()` uses `regexp.MustCompile(r.str)` then clears `r.str`.
- Wrapper methods (`MatchString`, `FindStringSubmatch`, `ReplaceAllString`, etc.) all route through `re()`.
- `var inTest = ...HasSuffix(..., ".test")`
  - Detects Go test binary and enables eager compile behavior.
- `New(str string) *Regexp`
  - Normal runtime: compile deferred.
  - Test runtime: compile immediately (`lr.re()`), surfacing invalid patterns early.

**Dependencies**
- Standard library only: `regexp`, `sync`, `os`, `strings`.
- Internal copy/adaptation from `golang.org/x/mod/internal/lazyregexp` noted in header.

**Integration role**
- Internal utility for daemon code paths that need reusable regexes without init-time penalty.
- Especially useful for global regex variables in frequently imported packages.

**Risks / edge cases**
- Invalid regex can panic late in production (first call), not at construction time.
- `inTest` relies on executable name suffix `.test`; unusual harnesses may bypass eager-compile behavior.
- API only exposes selected regexp methods; callers needing unsupported methods must extend wrapper or use raw `regexp`.
- Clearing `str` after compile saves memory but removes pattern visibility for debugging unless accessed elsewhere.

**Study notes**
- Thread-safety is handled by `sync.Once`; no extra locking required.
- Behavioral contract intentionally mirrors `MustCompile`: fail-fast panic, but timing differs by environment.
- Good pattern for balancing startup performance and global regex convenience.

---

## FILE: `sources/virtualization-containers/moby/daemon/internal/lazyregexp/lazyregexp_test.go`

**Purpose**
- Validates compile timing and panic behavior, especially the test-mode eager compile path.

**Important symbols / assertions**
- `TestCompileOnce` with subtests:
  - `"invalid regexp"`: expects panic during `New("[")` (depends on `inTest == true` in tests).
  - `"valid regexp"`: `New("[a-z]")` then `MatchString("hello")` returns true.

**Dependencies**
- `testing` package only.
- Implicit dependency on `inTest` logic in implementation.

**Integration role**
- Guards regression where invalid regexes might stop failing during tests, reducing detection quality.
- Confirms basic happy-path wrapper functionality.

**Risks / gaps**
- Does not assert true “compile once” behavior directly (e.g., counting compile calls under repeated method use/concurrency).
- No concurrency test for `sync.Once` behavior.
- No coverage for all wrapper methods (only `MatchString` exercised).

**Study notes**
- Test intent is primarily “eager compile in tests” + panic propagation, not full wrapper parity.
- If refactoring `inTest` detection, this test is the first likely break point.

