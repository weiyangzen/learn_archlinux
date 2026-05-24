# Research: sources/virtualization-containers/podman/vendor/golang.org/x/text/encoding/charmap/charmap.go

Source group: `group-035880-7607b5a1df26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/golang.org/x/text/encoding/charmap/charmap.go`

**Purpose**
- Implements core 8-bit charmap encoding/decoding logic for `golang.org/x/text/encoding/charmap`.
- Provides `encoding.Encoding` implementations plus byte↔rune conversion helpers used by concrete codepage definitions.

**Important symbols / configuration**
- `Charmap` struct: metadata (`name`, `mib`), behavior flags (`asciiSuperset`, `low`), fallback (`replacement`), and lookup tables (`decode`, `encode`).
- `utf8Enc`: compact decoded UTF-8 storage (`len` + up to 3 bytes) for each possible input byte.
- `NewDecoder` / `NewEncoder`: produce stateless transformers (`charmapDecoder`, `charmapEncoder`).
- `Transform` methods:
  - Decoder: fast-path ASCII when `asciiSuperset`, otherwise table lookup.
  - Encoder: UTF-8 decode + binary search in sorted `encode` table; emits `RepertoireError` for unmappable runes.
- `EncodeRune` / `DecodeByte`: direct per-rune/per-byte APIs.
- Special aliases (`ISO8859_6E`, `ISO8859_6I`, `ISO8859_8E`, `ISO8859_8I`) wrap shared base encodings with different names/MIB identifiers.
- `//go:generate go run maketables.go`: table data is generated, not handwritten.
- `All = listAll`: package-wide registry (defined elsewhere).

**Dependencies**
- `unicode/utf8` for rune decoding and UTF-8 constants.
- `golang.org/x/text/encoding`, `transform` for public transformer interfaces and streaming errors.
- Internal packages:
  - `internal.Encoding` (name/MIB wrapper),
  - `internal.RepertoireError` (unmappable-character signaling),
  - `internal/identifier` (MIB enums).

**Integration role**
- Acts as the shared engine used by all single-byte codepage definitions in this vendor package.
- Higher-level callers interact through standard `encoding.Encoding`/`transform.Transformer` interfaces.

**Risks / edge cases**
- Correctness depends on generated table invariants: `encode` must stay rune-sorted and aligned with `low`.
- Decoder `utf8Enc` stores max 3-byte UTF-8 sequences; table generation must not introduce mappings requiring 4-byte UTF-8.
- Unmappable characters and invalid/incomplete UTF-8 are surfaced as transformer errors; callers must handle partial progress (`nDst`, `nSrc`) correctly.
- `TODO` indicates missing common encodings (ASCII, ISO-8859-1, ISO-8859-9), so coverage is intentionally incomplete.

**Study notes**
- `asciiSuperset` + `low` are key optimization/control knobs: they avoid binary-searching ASCII and constrain search space for non-ASCII.
- Binary search over packed `uint32` (`byte<<24 | rune`) is the central encode path optimization.
- Stateless transformers via `transform.NopResetter` simplify streaming use and reuse.

