# Research: sources/virtualization-containers/moby/vendor/github.com/moby/patternmatcher/ignorefile/ignorefile.go

Source group: `group-033755-1cb9b802b8fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/patternmatcher/ignorefile/ignorefile.go`

### Purpose
Implements `ReadAll(io.Reader) ([]string, error)` to parse ignore-pattern files (e.g., dockerignore-style inputs) into normalized pattern strings for downstream matching.

### Important Symbols / Behavior
- `ReadAll(reader io.Reader)`:
  - Returns `nil, nil` for `nil` reader.
  - Scans line-by-line with `bufio.Scanner`.
  - Strips UTF-8 BOM only on first line (`0xEF,0xBB,0xBF`).
  - Skips raw lines starting with `#` as comments.
  - Trims surrounding whitespace.
  - Skips empty patterns.
  - Handles negation patterns:
    - Detects leading `!`, trims remaining pattern, normalizes it, then re-adds `!`.
  - Normalizes path patterns:
    - `filepath.Clean`
    - `filepath.ToSlash`
    - Removes leading `/` (except root-length edge handling via `len(pattern) > 1`).
  - Appends normalized patterns in original order.
  - Propagates scanner errors.

### Dependencies
- Standard library only:
  - `bufio` (line scanning)
  - `bytes` (BOM stripping)
  - `io` (reader abstraction)
  - `filepath` (path normalization and slash conversion)
  - `strings` (comment checks and trimming)

### Integration Role
Acts as the ingestion/normalization layer before pattern matching logic in `moby/patternmatcher`. It ensures matcher input is canonicalized and consistent across platforms (slash normalization) and ignores formatting noise (comments, BOM, whitespace).

### Risks / Edge Cases
- `bufio.Scanner` has token size limits; very long lines can fail with scanner error.
- Comment detection occurs before trimming; lines like `"   #comment"` are not treated as comments (become patterns after trim).
- Negation of blank value (`"!"` or `"!   "`) results in `"!"` being appended, which may be semantically questionable depending on matcher expectations.
- `filepath.Clean` may alter semantics for unusual patterns (e.g., collapsing `.`/`..`) compared with raw glob intent.

### Study Notes
- Order preservation is significant for ignore semantics (especially negations).
- Cross-platform handling is explicit: native clean + forced slash conversion.
- This parser is intentionally minimal and delegates meaning/validation of patterns to later matching stages.

