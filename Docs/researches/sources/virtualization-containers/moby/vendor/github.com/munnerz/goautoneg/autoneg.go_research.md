# Research: sources/virtualization-containers/moby/vendor/github.com/munnerz/goautoneg/autoneg.go

Source group: `group-033854-431f99e5a198`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/munnerz/goautoneg/LICENSE`

- **Purpose**: Defines redistribution and liability terms for vendored `goautoneg` code.
- **Important terms/configuration**: 3-clause BSD-style license conditions:
  - Keep copyright + license text in source redistributions.
  - Reproduce notice/disclaimer in binary redistributions/docs.
  - No endorsement using Open Knowledge Foundation/contributor names without permission.
- **Dependencies**: None (legal metadata only).
- **Integration role**: Allows Moby to vendor and ship this dependency with permissive conditions.
- **Risks**: Compliance risk if license notice/disclaimer is omitted in redistributed artifacts.
- **Study notes**: This is permissive, low-friction licensing; operationally important for OSS attribution pipelines.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/munnerz/goautoneg/Makefile`

- **Purpose**: Legacy build/doc helper for the upstream package.
- **Important symbols/configuration**:
  - `TARG=bitbucket.org/ww/goautoneg`
  - `GOFILES=autoneg.go`
  - Includes old Go build system files: `$(GOROOT)/src/Make.inc`, `$(GOROOT)/src/Make.pkg`
  - Targets: `format` (`gofmt -w *.go`), `docs` (`gomake clean`, `godoc ... > README.txt`)
- **Dependencies**: Historical Go toolchain layout, `gomake`, `godoc`.
- **Integration role**: Not needed for modern module builds; mostly archival in vendored snapshot.
- **Risks**: Commands are likely broken on modern Go versions; target import path differs from current vendored GitHub location.
- **Study notes**: Signals package age and migration history (Bitbucket-era import path).

## FILE: `sources/virtualization-containers/moby/vendor/github.com/munnerz/goautoneg/README.txt`

- **Purpose**: Package-level documentation for HTTP `Accept` content negotiation behavior.
- **Important symbols/configuration**:
  - Public API documented: `ParseAccept(header string)`, `Negotiate(header string, alternatives []string)`.
  - Data model documented: `Accept{Type, SubType, Q, Params}`.
  - States RFC2616 Section 14 behavior intent.
- **Dependencies**: Conceptual dependency on HTTP `Accept` header semantics.
- **Integration role**: Human-readable contract for how vendored negotiation logic should behave.
- **Risks**:
  - Mentions `Q float32`, while implementation uses `float64` (doc drift).
  - Old import path (`bitbucket.org/ww/goautoneg`) may confuse maintainers.
- **Study notes**: Useful as behavior summary, but treat code as source of truth due to stale details.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/munnerz/goautoneg/autoneg.go`

- **Purpose**: Implements parsing/sorting of `Accept` header clauses and selects the best matching content type from alternatives.
- **Important symbols/configuration**:
  - `type Accept`: parsed clause with media type, `Q` quality factor, params map.
  - `type acceptSlice` + `Len/Less/Swap`: custom sort ordering by higher `Q`, then specificity (`*` less specific).
  - `ParseAccept(header string) acceptSlice`: tokenizes header, parses media ranges and parameters, defaults `Q=1.0`, sorts result.
  - `Negotiate(header, alternatives)`: parses alternatives into type/subtype pairs, returns first match across sorted clauses.
- **Dependencies**: Go stdlib only (`sort`, `strconv`, `strings`).
- **Integration role**: Small utility dependency used by higher-level HTTP handling to pick response content type from client `Accept` preferences.
- **Risks**:
  - Whitespace trimming only removes literal space (`' '`), not tabs/other Unicode whitespace.
  - `q` parse errors are ignored; invalid `q` silently becomes `0` due to ignored error.
  - Matching ignores non-`q` params during negotiation (e.g., vendor/media params not considered).
  - Alternatives are split with `SplitN("/", 2)` without validation; malformed entries can cause unexpected matching behavior.
  - Logic aligns with older RFC2616 framing; may differ from stricter modern RFC7231 interpretations in edge cases.
- **Study notes**:
  - Complexity is straightforward (`O(n log n + n*m)` for clauses × alternatives).
  - Behavior is deterministic and minimalistic; good candidate for regression tests around malformed headers and parameterized media types.

