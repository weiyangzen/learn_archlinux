# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/wildcard/wildcard.go

Source group: `group-033707-6a9b8050d793`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/wildcard/wildcard.go`

#### Purpose
Implements a small wildcard utility that supports `*` tokens and converts them into compiled regular expressions for matching and capture-based formatting.

#### Important Symbols / Behavior
- `New(s string) (*Wildcard, error)`
  - Entry point: converts wildcard string to regex (`Wildcard2Regexp`), compiles it, stores original + compiled regex.
- `Wildcard2Regexp(wildcard string) (string, error)`
  - Escapes all regex metacharacters via `regexp.QuoteMeta`.
  - Rejects `**` explicitly (`invalid wildcard: "**"`).
  - Replaces escaped `\*` with capture group `(.*)`.
  - Anchors result with `^...$` (full-string match only).
- `type Wildcard`
  - Fields: `orig` (original pattern), `re` (`*regexp.Regexp`).
  - `String()` returns original wildcard text.
  - `Match(q string) *Match` returns `nil` on no match, else a `Match`.
- `type Match`
  - Holds `Submatches` from regex and `idx` positions for expansion.
  - `String()` returns full matched string (`Submatches[0]`).
  - `Format(f string) (string, error)` uses `regexp.ExpandString` for `$1`, `$2` templating.

#### Dependencies
- Standard library:
  - `regexp` for compilation, matching, expansion.
  - `strings` for pattern checks/replacement.
- External:
  - `github.com/pkg/errors` for wrapped/contextual errors.

#### Integration Role
- Utility-layer component used where BuildKit needs lightweight wildcard matching with capture substitution.
- Vendor location indicates this is imported as third-party code in the repo, likely consumed by higher-level path/filter/rule logic rather than being a top-level API.

#### Risks / Limitations
- Only `*` is supported; no `?`, character classes, or `**` glob semantics.
- `*` maps to greedy `(.*)`, which can cause broad captures when multiple stars are present.
- `Match` executes regex twice (`FindStringSubmatch` + `FindStringSubmatchIndex`), noted by in-code `FIXME` (performance overhead).
- Anchored regex means partial matches are impossible by design.
- `Format` can fail with `invalid state` if `Match` internals are missing/corrupted.

#### Study Notes
- Capture-group ordering directly follows wildcard `*` positions.
- Because input is `QuoteMeta`’d first, only literal chars plus wildcard stars are meaningful; regex injection is prevented.
- Good candidate for optimization: get both submatches and indices in one pass or refactor to avoid duplicate regex execution.

