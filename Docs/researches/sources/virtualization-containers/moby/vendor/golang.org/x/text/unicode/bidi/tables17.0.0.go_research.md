# Research: sources/virtualization-containers/moby/vendor/golang.org/x/text/unicode/bidi/tables17.0.0.go

Source group: `group-034344-2b85c14cb092`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/text/unicode/bidi/tables17.0.0.go`

- **Purpose:** Generated Unicode BiDi lookup table implementation for Unicode **17.0.0** (`UnicodeVersion`), with fast UTF-8 trie lookup for per-rune bidi metadata.
- **Important symbols/configuration:**
  - `//go:build go1.27`: this table file is selected only for Go 1.27+ builds.
  - `xorMasks`: bracket-pair reversal masks used with encoded bracket metadata.
  - `bidiTrie.lookup`, `lookupString`: safe decoders returning `(value, size)` and handling short/invalid UTF-8.
  - `lookupUnsafe`, `lookupStringUnsafe`: fast path assuming valid/full UTF-8 rune.
  - `bidiValues` + `bidiIndex`: compressed trie data (majority of file size).
  - `lookupValue`: resolves final trie value from node/index and trailing byte.
- **Dependencies:** Internal package-only dependency on `bidiTrie`, `bidiIndex`, `bidiValues`, and downstream bit decoding logic (defined/used elsewhere in `bidi` package).
- **Integration role:** Core data source for bidi classification and bracket info lookup; higher-level bidi algorithm code calls these methods to classify text during resolution/reordering.
- **Risks:**
  - Generated/vendor file: manual edits are fragile and likely lost on regen/update.
  - Unsafe lookup methods can misbehave if caller violates preconditions (invalid/short UTF-8).
  - Safe lookup returns `v=0` on invalid sequences with nonzero `sz` in some cases; callers must honor `sz`/validity behavior, not value alone.
  - Version drift risk if other Unicode data in repo is from different version.
- **Study notes:**
  - Treat this as data + codec, not hand-maintained logic.
  - Focus on UTF-8 traversal and error-size semantics (`sz==0` means incomplete sequence).
  - The checksum/size comments are useful for regeneration integrity checks.

## `sources/virtualization-containers/moby/vendor/golang.org/x/text/unicode/bidi/trieval.go`

- **Purpose:** Defines bidi class model (`Class`) and the bit layout contract for trie entries used by lookup tables.
- **Important symbols/configuration:**
  - `type Class uint` with constants: `L, R, EN, ... AL, Control`, plus formatting/isolate classes (`LRO/RLO/LRE/RLE/PDF/LRI/RLI/FSI/PDI`).
  - `numClass` sentinel and `unknownClass = ^Class(0)`.
  - Trie-entry bit contract:
    - bits `3..0`: class id
    - bit `4`: bracket open/close (`openMask`)
    - bits `7..5`: bracket XOR mask (`xorMaskShift`)
- **Dependencies:** Consumed by generated table values (like in `tables17.0.0.go`) and bidi processing logic that decodes class/bracket behavior from packed bytes.
- **Integration role:** Acts as the semantic interface between raw trie bytes and bidi algorithm behavior.
- **Risks:**
  - Constant ordering is ABI/data-contract critical; reordering breaks all generated table meanings.
  - Any mismatch between these bit definitions and generated data encoding causes silent misclassification.
- **Study notes:**
  - Read this file first to interpret packed values in the large table files.
  - `Control` and isolate/embedding constants are central to UAX#9 control-flow handling in higher layers.

