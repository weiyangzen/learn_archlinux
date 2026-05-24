# Research: sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/errors/errors.go

Source group: `group-037182-13a96f02507a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/errors/errors.go`

### Purpose
Internal protobuf error utility layer that standardizes `"proto: ..."` error messages, supports wrapping, and exposes a sentinel (`Error`) for category-style matching across protobuf-generated/internal errors.

### Important symbols / configuration
- `var Error = errors.New("protobuf error")`  
  Sentinel used for `errors.Is(err, Error)` checks.
- `New(f string, x ...any) error`  
  Returns `*prefixError` with protobuf prefix.
- `Wrap(err error, f string, x ...any) error`  
  Returns `*wrapError` with prefix + context + wrapped cause.
- `prefix` (package var initialized via function)  
  Chooses either `"proto:\u00a0"` (NBSP) or `"proto: "` (space), intentionally unstable to discourage string comparisons.
- `format(f string, x ...any) string`  
  Flattens nested internal error types to avoid repeated `"proto: "` prefixes when chaining.
- Helpers:
  - `InvalidUTF8(name string) error`
  - `RequiredNotSet(name string) error`
- Size mismatch path:
  - `type SizeMismatchError`
  - `MismatchedSizeCalculation(calculated, measured int) error`

### Dependencies
- Stdlib: `errors`, `fmt`
- Internal protobuf: `google.golang.org/protobuf/internal/detrand` (used for prefix instability choice)

### Integration role
- Shared internal error-construction primitive for protobuf internals/vendor code.
- Enables semantic matching (`errors.Is(..., Error)`) instead of brittle message checks.
- `wrapError` participates in normal Go unwrapping (`Unwrap() error`) while also matching sentinel via `Is`.

### Risks / gotchas
- Error text is intentionally unstable (`NBSP` vs normal space); string equality checks are unsafe.
- `SizeMismatchError` does **not** wrap/match sentinel `Error`; callers must type-assert or compare by type/message.
- Mixed behavior: some errors are sentinel-matchable, some are specialized typed errors.
- Prefix selection is set once at package init (not per-call), but still not safe for exact message expectations.

### Study notes
- Prefer `errors.Is(err, Error)` for protobuf-category checks.
- Use `errors.As(err, *SizeMismatchError)` for size mismatch handling.
- If extending this package, preserve anti-string-comparison behavior and chaining normalization in `format`.

