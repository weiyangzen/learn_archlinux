# Research: sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/internal/characters/ascii.go

Source group: `group-033878-fec61a41fae6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/internal/characters/ascii.go`

- **Purpose**
  - Defines a constant-time lookup table for TOML-disallowed ASCII control bytes.
  - Centralizes ASCII validity rules so UTF-8 validators can reject invalid TOML text quickly.

- **Important symbols / configuration**
  - `invalidASCIITable [256]bool`: marks invalid bytes as `true`.
  - Allowed exceptions among controls are implicitly documented by comments:
    - `0x09` (TAB) allowed
    - `0x0A` (LF) allowed
    - `0x0D` (CR) allowed
  - `0x7F` (DEL) is explicitly invalid.
  - `InvalidASCII(b byte) bool`: table lookup helper used by higher-level validators.

- **Dependencies**
  - No imports; pure data + helper function.
  - Consumed by `utf8.go` in the same package.

- **Integration role**
  - Provides fast ASCII filtering in TOML string/rune validation paths.
  - Reduces branching and duplicated control-character logic elsewhere.

- **Risks**
  - If TOML character policy changes, this table can become semantically stale.
  - Comments encode policy context; accidental edits to entries without spec alignment could introduce subtle acceptance/rejection bugs.

- **Study notes**
  - This is intentionally low-level and performance-oriented; correctness hinges on exact byte coverage.
  - The table reflects TOML-specific validity, not generic UTF-8 validity.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/internal/characters/utf8.go`

- **Purpose**
  - Implements TOML-aware UTF-8 validation primitives with early failure and low overhead.
  - Extends Go-style UTF-8 decoding logic by also rejecting TOML-disallowed ASCII control characters.

- **Important symbols / configuration**
  - `Utf8TomlValidAlreadyEscaped(p []byte) []byte`
    - Validates byte slices and returns `nil` when valid.
    - On failure, returns the offending byte subsequence (useful for diagnostics/error localization).
    - Assumes quote/backslash escaping was checked earlier.
    - Includes 8-byte ASCII fast path before full UTF-8 state-table decoding.
  - `Utf8ValidNext(p []byte) int`
    - Validates one rune at `p[0]`; returns rune byte length or `0` if invalid.
  - UTF-8 tables/constants:
    - `first [256]uint8`: starter-byte classification/state encoding.
    - `acceptRanges [16]acceptRange`: valid second-byte ranges by class.
    - `locb`, `hicb`, `xx`, `as`, `s1..s7`: decoding/validation control constants.
  - `InvalidASCII` from `ascii.go` is used in both ASCII and UTF-8 paths.

- **Dependencies**
  - Standard library: `unicode/utf8` (`utf8.RuneSelf` threshold).
  - Internal dependency: `InvalidASCII`.

- **Integration role**
  - Core character gate for TOML parsing/serialization safety in vendored `go-toml/v2`.
  - Likely used where strings are accepted/emitted to ensure compliance before downstream processing.

- **Risks**
  - Table-driven UTF-8 logic is dense; maintenance mistakes are easy and can cause security/correctness regressions.
  - Function contract (`AlreadyEscaped`) is a precondition: if callers skip prior escaping checks, invalid content might pass this layer.
  - Returning slices into input requires callers to handle lifetimes correctly if input buffers are reused.

- **Study notes**
  - This is a customized fork of Go 1.17 UTF-8 validity logic; compare against upstream when upgrading vendored code.
  - Fast-path + state-table design prioritizes predictable performance under mostly-ASCII inputs.
  - TOML policy enforcement is split: escape-sensitive checks happen before this function; control-byte checks happen here.

