# Research: sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/internal/characters/ascii.go

Source group: `group-028947-f6fae20a4b49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/internal/characters/ascii.go`

**Purpose**
- Defines a constant-time ASCII validity lookup for TOML string-character rules used by this package.
- Marks disallowed ASCII control bytes and `DEL` (`0x7F`) as invalid; leaves `TAB` (`0x09`), `LF` (`0x0A`), and `CR` (`0x0D`) allowed.

**Important symbols/configuration**
- `invalidASCIITable [256]bool`: dense byte-indexed map of invalid ASCII values.
- `InvalidASCII(b byte) bool`: tiny wrapper returning `invalidASCIITable[b]`.

**Dependencies**
- No imports; pure local table + function.
- Consumed by UTF-8 validation logic in sibling code.

**Integration role**
- Acts as a low-level policy primitive for TOML character filtering.
- Centralizes ASCII control-character handling so higher-level validators do not duplicate checks.

**Risks**
- Rule correctness is table-driven; a wrong entry silently changes parser acceptance behavior.
- This is `internal` + vendored code, so upstream updates may diverge from local expectations.

**Study notes**
- The comments encode TOML-specific exceptions (`TAB/LF/CR`), which explain why not all C0 controls are rejected uniformly.
- Fast-path validators benefit from this table because it avoids branching-heavy per-byte conditionals.

---

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/internal/characters/utf8.go`

**Purpose**
- Provides TOML-aware UTF-8 validation helpers:
  - `Utf8TomlValidAlreadyEscaped([]byte) []byte`: validate full slice, return offending byte span (or `nil` if valid).
  - `Utf8ValidNext([]byte) int`: validate next rune and return rune width (or `0` if invalid).
- Enforces TOML character constraints on top of UTF-8 legality, assuming quote/backslash escaping was already handled upstream.

**Important symbols/configuration**
- `Utf8TomlValidAlreadyEscaped`:
  - 8-byte ASCII fast path using bitmask (`0x80808080`) to skip non-ASCII detection quickly.
  - Calls `InvalidASCII` for TOML control-byte rejection even in ASCII path.
  - Uses DFA-like tables (`first`, `acceptRanges`) for multibyte UTF-8 validation and early exit.
- `Utf8ValidNext`:
  - Single-rune version with same policy and tables; suited for incremental scanning/tokenization.
- Tables/constants:
  - `acceptRange` + `acceptRanges[16]`: valid second-byte ranges by starter class.
  - `first[256]`: classifies each starter byte (`as`, `xx`, `s1`...`s7`) with encoded length/range index.
  - `locb/hicb`: continuation byte bounds.
  - Class constants (`xx`, `as`, `s1`...`s7`) mirror Go’s `utf8` implementation style.

**Dependencies**
- Imports Go stdlib `unicode/utf8` for `utf8.RuneSelf`.
- Depends on same-package `InvalidASCII` from `ascii.go`.
- Otherwise self-contained tables and logic.

**Integration role**
- Core character validator layer for TOML parsing/serialization paths in vendored `go-toml/v2`.
- Likely used where parser must reject disallowed control chars and malformed UTF-8 with precise failure location.

**Risks**
- Assumption-sensitive API: `Utf8TomlValidAlreadyEscaped` expects quotes/backslashes already vetted; misuse could under-validate complete TOML rules.
- `Utf8ValidNext` reads `p[0]` unguarded; caller must ensure non-empty input.
- Table/constant edits are high-risk because correctness depends on exact byte-class mapping.
- Performance-oriented structure can reduce readability, making subtle regressions harder to spot in manual edits.

**Study notes**
- This is explicitly adapted from Go 1.17 `utf8.Valid`; tracking upstream changes may matter for long-term maintenance.
- Returning offending byte slices (not just bool) is useful for diagnostics and precise error reporting.
- Two-level validation model is visible: ASCII policy gate (`InvalidASCII`) + UTF-8 structural legality (`first`/`acceptRanges`).

