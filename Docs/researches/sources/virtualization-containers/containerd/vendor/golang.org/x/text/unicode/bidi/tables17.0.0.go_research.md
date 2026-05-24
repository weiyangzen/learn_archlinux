# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/bidi/tables17.0.0.go

Source group: `group-029180-9d1108f8a925`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/bidi/tables17.0.0.go`

- **Purpose**
  - Generated Unicode BiDi data/lookup backend for Go 1.27 builds (`//go:build go1.27`), tied to `UnicodeVersion = "17.0.0"`.
  - Provides fast UTF-8 → compact BiDi property lookup via trie tables (`bidiIndex`, `bidiValues`).

- **Important symbols / configuration**
  - `xorMasks []int32`: bracket-pair reversal masks used with encoded bracket metadata.
  - `lookup`, `lookupString`: validated decoding paths; return `(value, size)` and signal incomplete UTF-8 with `size=0`.
  - `lookupUnsafe`, `lookupStringUnsafe`: no validation; require full valid leading rune.
  - `bidiTrie`, `lookupValue`: table access façade; current switch has a single/default path.
  - Large generated tables:
    - `bidiValues` (17280 bytes)
    - `bidiIndex` (3328 bytes)
  - File checksum comments and “DO NOT EDIT” indicate regeneration is authoritative.

- **Dependencies / integration role**
  - Consumed by higher-level bidi logic in same package (class extraction, bracket handling, UAX#9 processing).
  - Encoded values are interpreted with bit layout documented in `trieval.go` (class + bracket bits).

- **Risks**
  - Vendored generated artifact: manual edits will be lost and can desync from generator/version.
  - Invalid UTF-8 paths return value `0` in several branches; callers must use returned width/error semantics correctly.
  - Unsafe lookup APIs can panic or misclassify if preconditions are violated.
  - Build-tag split (`go1.27`) can create behavior/version drift across toolchains if companion files differ.

- **Study notes**
  - Focus on value encoding contract (low bits class, high bits bracket metadata) rather than memorizing tables.
  - Trace one code path per UTF-8 width to understand index staging (`bidiIndex` hops then `lookupValue`).

---

### `sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/bidi/trieval.go`

- **Purpose**
  - Defines BiDi class model (`type Class uint`) and compact value bit format used by trie table entries.

- **Important symbols / configuration**
  - Class enums: base classes `L..Control`, then directional formatting/isolate classes (`LRO`, `RLO`, `LRE`, `RLE`, `PDF`, `LRI`, `RLI`, `FSI`, `PDI`).
  - `unknownClass = ^Class(0)` sentinel for invalid/unset class.
  - Bit-layout constants for trie entry decoding:
    - `openMask = 0x10` (open vs close bracket)
    - `xorMaskShift = 5` (bracket reverse mask index in high bits)

- **Dependencies / integration role**
  - Provides decode contract for numeric entries in `tables*.go`.
  - Used by bidi resolution code to map trie value → class and bracket pairing behavior.

- **Risks**
  - Enum ordering is semantic: changing order breaks all generated numeric table values.
  - Any mismatch between table generator and this layout (bit positions/masks) silently corrupts classification.

- **Study notes**
  - Keep a quick mental map:
    - bits `3..0` = class
    - bit `4` = bracket open/close
    - bits `7..5` = XOR-mask selector
  - When debugging, decode one raw table byte into these fields first; most downstream behavior follows from that.

