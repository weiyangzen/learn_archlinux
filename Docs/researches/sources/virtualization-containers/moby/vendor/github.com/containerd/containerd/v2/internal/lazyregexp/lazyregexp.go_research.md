# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/internal/lazyregexp/lazyregexp.go

Source group: `group-033173-8113507307ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/internal/lazyregexp/lazyregexp.go`

### Purpose
Provides a small lazy-compilation wrapper around Go `regexp.Regexp` so package-level regex variables can exist without compile cost at process init time.

### Important symbols / configuration
- `type Regexp`:
  - `str string`: stores pattern until first compile.
  - `once sync.Once`: guarantees one-time compilation across goroutines.
  - `rx *regexp.Regexp`: compiled regex instance.
- `func (re *Regexp) re() *regexp.Regexp`:
  - Central accessor; triggers one-time `build`.
- `func (re *Regexp) build()`:
  - Compiles with `regexp.MustCompile` (panic on invalid pattern), then clears `str` to reduce retained memory.
- Wrapper methods delegating to compiled regex:
  - `FindStringIndex`, `FindStringSubmatch`, `MatchString`, `ReplaceAll`, `String`.
- `var inTest`:
  - True when executable name ends with `.test` (after trimming optional `.exe`), inferred from `os.Args[0]`.
- `func New(str string) *Regexp`:
  - Returns lazy regex normally.
  - If `inTest` is true, forces eager compilation (`lr.re()`) so invalid patterns fail early in tests.

### Dependencies
- Standard library only: `regexp`, `sync`, `os`, `strings`.
- File comment indicates origin from `golang.org/x/mod` lazyregexp with added methods.

### Integration role
- Internal utility (`internal/lazyregexp`) used by containerd-vendored code where many global regex definitions may exist.
- Improves startup characteristics while preserving simple call sites (`re.MatchString(...)` etc.).
- Test-mode eager compile acts as a safety net for regex validity during CI/testing.

### Risks / caveats
- Runtime panic still possible in production on first use if pattern is invalid (`MustCompile`).
- `inTest` detection depends on executable naming convention; nonstandard runners may bypass eager test compilation.
- Wrapper exposes only selected `regexp.Regexp` methods; callers needing other APIs must extend wrapper or access raw regex differently.

### Study notes
- Pattern here is a common Go idiom for lazy singleton init: `sync.Once + private builder`.
- Clearing `str` post-compile is a minor optimization and also signals lifecycle transition from source-pattern to compiled form.
- Good candidate pattern when reducing init-time overhead in large binaries with many infrequently-used regexes.

