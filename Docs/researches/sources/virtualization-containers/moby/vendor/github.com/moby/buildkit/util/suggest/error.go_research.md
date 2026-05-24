# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/suggest/error.go

Source group: `group-033698-b3ddbc3a6ee2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/suggest/error.go`

### Purpose
Small utility for typo-aware error suggestions. It checks an input value against valid options using Levenshtein distance, and optionally wraps an existing error with a “did you mean …?” hint.

### Important symbols / configuration
- `Search(val string, options []string, caseSensitive bool) (string, bool)`
  - Core matcher.
  - Uses fixed `mindist := 3` threshold (comment says “same as hcl”).
  - Returns no suggestion on exact match (`return "", false`) to avoid masking unrelated errors.
  - Case-insensitive mode lowercases candidate/option for distance and then restores style via `matchCase`.
- `WrapError(err, val, options, caseSensitive) error`
  - Convenience wrapper around `WrapErrorMaybe`; returns original or wrapped error.
- `WrapErrorMaybe(...) (bool, error)`
  - Returns whether wrapping occurred plus resulting error.
  - No-op if `err == nil` or no suggestion found.
- `suggestError`
  - Decorator type implementing:
    - `Error() string`: appends ` (did you mean X?)`
    - `Unwrap() error`: preserves error chain compatibility (`errors.Is/As`).
- `matchCase(val, orig string) string`
  - Keeps suggestion casing aligned with all-lower or all-upper user input; otherwise leaves as-is.

### Dependencies
- Standard library: `strings`
- External vendored lib: `github.com/agext/levenshtein` for edit-distance calculation

### Integration role
Shared helper for CLI/config parsing paths where invalid identifiers are common. It improves UX without changing original error identity due to `Unwrap()`.

### Risks / limitations
- Hardcoded distance threshold (`3`) may be too strict/loose depending on option lengths.
- Case folding uses `strings.ToLower/ToUpper` (Unicode-aware but not locale-tailored); edge-case casing behavior may be surprising in some languages.
- If multiple options have same best distance, first encountered wins (order-sensitive).
- Exact-match short-circuit suppresses suggestion even if caller misuses function for a different error source.

### Study notes
- Verify callers pass the same `options` domain that produced the error; otherwise suggestions can be misleading.
- Good target for tests:
  - exact match returns no suggestion
  - case-insensitive casing restoration (`foo` vs `FOO`)
  - tie behavior and threshold boundary (`dist == 3` should not match because `< mindist`)

