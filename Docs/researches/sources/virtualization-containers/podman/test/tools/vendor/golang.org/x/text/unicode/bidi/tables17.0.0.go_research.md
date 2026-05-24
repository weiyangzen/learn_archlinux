# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/unicode/bidi/tables17.0.0.go

Source group: `group-035069-24bdfadc5601`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/unicode/bidi/tables17.0.0.go`

**Purpose**
- Generated Unicode BiDi trie data + lookup logic for Unicode **17.0.0** (`UnicodeVersion = "17.0.0"`).
- Provides fast UTF-8 byte-sequence to BiDi entry lookup used by `bidi` package internals.

**Important symbols / configuration**
- `//go:build go1.27`: this table variant is gated to Go 1.27 builds.
- `bidiTrie` + methods:
  - `lookup([]byte)` / `lookupString(string)`: safe decoding with UTF-8 validity/length checks, returns `(value, size)`.
  - `lookupUnsafe` / `lookupStringUnsafe`: no validation; caller must provide full valid rune.
  - `lookupValue(n, b)`: direct table indexing (`bidiValues[n<<6+uint32(b)]`).
- Data tables:
  - `bidiValues [17280]uint8` (core trie payload; includes class + bracket metadata bits).
  - `bidiIndex [1664]uint16` (compressed trie index for multibyte UTF-8 paths).
  - `xorMasks []int32` (8 masks for paired-bracket reversal).
- `newBidiTrie(i int)` currently ignores `i` (generator artifact/interface compatibility).

**Dependencies**
- Depends on `Class` bit layout defined in `trieval.go` (low 4 bits class, upper bits bracket info).
- Consumed by other `bidi` package logic that interprets class/bracket bits from returned `uint8`.

**Integration role**
- Vendor copy inside Podman test tooling (`test/tools/vendor/...`), so this is third-party generated runtime data for text direction handling, not Podman business logic.
- Critical for correctness of RTL/LTR handling and bracket pairing behavior in any code path using `golang.org/x/text/unicode/bidi`.

**Risks**
- Manual edits are unsafe (generated file, checksum-commented, massive table).
- Invalid UTF-8 paths return fallback `0` value plus partial width; callers must respect returned `sz` and validation semantics.
- Build-tag/version skew risk: different Go/unicode-table variants may produce behavioral diffs across toolchains.

**Study notes**
- Treat lookup result as an encoded BiDi entry, not just a plain class.
- Safe vs unsafe lookup split is key for performance-sensitive callers.
- If behavior seems odd, verify which table file is selected by build tags and Go version first.

---

## `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/unicode/bidi/trieval.go`

**Purpose**
- Defines the BiDi class model (`Class`) and trie-entry bit encoding contract used by generated tables.

**Important symbols / configuration**
- `type Class uint` with enum:
  - Base classes (`L`, `R`, `EN`, `AL`, etc.).
  - Formatting/isolate controls (`LRO`, `RLO`, `LRE`, `RLE`, `PDF`, `LRI`, `RLI`, `FSI`, `PDI`).
  - `Control` bucket and `unknownClass = ^Class(0)`.
  - `numClass` marks count of primary classes.
- Bit-layout constants for trie entries:
  - `openMask = 0x10` (bit 4 = bracket open/close flag).
  - `xorMaskShift = 5` (bits 7..5 select XOR mask index).

**Dependencies**
- Paired with generated table files (`tables*.go`) that emit packed `uint8` entries.
- `xorMasks` in table files provides the actual mask values referenced by the top 3 bits.

**Integration role**
- Acts as the schema for decoding `bidiTrie` values: low nibble -> class, upper bits -> bracket metadata.
- Central to any algorithm step that needs class resolution and bracket pairing behavior.

**Risks**
- Enum order is ABI-like for generated data; reordering constants would corrupt interpretation.
- Any mismatch between this bit contract and generated table format breaks BiDi behavior subtly.

**Study notes**
- When debugging, decode entry in this order: class (`v & 0x0F`), open flag (`v & openMask`), XOR-mask selector (`v >> xorMaskShift`).
- Keep this file and generated tables in lockstep via upstream codegen; do not patch by hand.

