# Research: sources/virtualization-containers/containerd/internal/lazyregexp/lazyregexp_test.go

Source group: `group-028492-6bd3e04b56eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/internal/lazyregexp/lazyregexp.go`

**Purpose**
Implements a lazy-compiling wrapper around `regexp.Regexp` so package-level regex variables do not incur compile cost during init; compilation happens on first use (except during tests).

**Important symbols / configuration**
- `type Regexp struct { str string; once sync.Once; rx *regexp.Regexp }`
- `(*Regexp).re()`: one-time initializer via `sync.Once`.
- `(*Regexp).build()`: uses `regexp.MustCompile`, then clears `str` to reduce retained memory.
- Forwarded methods: `FindStringIndex`, `FindStringSubmatch`, `MatchString`, `ReplaceAll`, `String`.
- `var inTest`: detects test binary by checking `os.Args[0]` suffix `.test` (after optional `.exe` trim).
- `New(str string)`: returns lazy regex; if `inTest` true, eagerly compiles to fail fast in tests.

**Dependencies**
- Standard library only: `regexp`, `sync`, `os`, `strings`.

**Integration role**
- Internal utility (`internal/lazyregexp`) used by containerd code that wants global regex handles without startup penalty.
- Test-mode eager compile ensures invalid patterns panic during test setup rather than deferred runtime paths.

**Risks**
- `MustCompile` panics on invalid regex; this is intentional but means caller cannot recover unless explicitly handling panic.
- `inTest` heuristic relies on executable naming conventions; unusual harnesses may bypass eager compile behavior.
- First-use compile can shift failure from startup to runtime in non-test builds.

**Study notes**
- Pattern mirrors Go’s `x/mod/internal/lazyregexp` with added wrapper methods.
- `sync.Once` gives safe concurrent first-use initialization without extra locking complexity.

## FILE: `sources/virtualization-containers/containerd/internal/lazyregexp/lazyregexp_test.go`

**Purpose**
Validates compile behavior and panic semantics of `New` under test execution mode.

**Important symbols / configuration**
- `TestCompileOnce` with subtests:
- `"invalid regexp"`: expects panic from `New("[")`.
- `"valid regexp"`: checks `New("[a-z]").MatchString("hello")` is true.

**Dependencies**
- `testing` package and local `lazyregexp` API.

**Integration role**
- Confirms test-time eager compilation (`inTest` path) is active and catches invalid regex definitions immediately.
- Serves as regression guard for lazy/eager behavior contract.

**Risks**
- Test does not assert actual “compile once” call count; it mainly checks panic/success outcomes.
- Coverage is narrow: no concurrency test for `sync.Once`, no method-level behavior checks beyond `MatchString`.

**Study notes**
- The invalid-pattern panic test is key evidence that eager compile in tests is deliberate, not accidental.
- If `inTest` detection logic changes, this test is likely to fail first.

