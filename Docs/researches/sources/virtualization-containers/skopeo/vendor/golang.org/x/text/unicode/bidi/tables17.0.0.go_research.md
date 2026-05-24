# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/bidi/tables17.0.0.go

Source group: `group-037675-269fddfc7f99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/bidi/tables17.0.0.go`

- **Purpose**: Generated Unicode BiDi lookup table implementation for Unicode **17.0.0** (`UnicodeVersion`), with fast UTF-8-to-BiDi-property resolution.
- **Important symbols/configuration**:
  - `//go:build go1.27`: this table variant is selected only for Go 1.27+ builds.
  - `xorMasks`: bracket-pair reversal masks used with packed bracket metadata.
  - `bidiTrie.lookup`, `lookupString`: safe decoders that validate UTF-8 and return `(value, width)`.
  - `lookupUnsafe`, `lookupStringUnsafe`: faster paths that assume full valid UTF-8 input.
  - `bidiValues` (17,280 bytes) + `bidiIndex` (1,664 uint16s): compressed trie data.
  - `lookupValue`: resolves final byte-level trie step.
- **Dependencies**:
  - No imports; depends on package-local types/constants (`bidiTrie`, packed value format defined in `trieval.go`).
  - Generated from `golang.org/x/text` generation pipeline (`go generate`).
- **Integration role**:
  - Core data plane for BiDi classification/bracket handling used by higher-level bidi algorithm code in the same package.
  - Provides deterministic, table-driven behavior and version-pinned Unicode semantics.
- **Risks / caveats**:
  - Generated file: manual edits will be overwritten.
  - Unsafe lookup functions can panic or misclassify if caller violates UTF-8 preconditions.
  - Invalid UTF-8 returns `v=0` with partial width semantics; callers must honor returned `sz` to avoid treating invalid input as a normal class.
  - Large static table (~20 KiB) is fast but increases binary/data footprint.
- **Study notes**:
  - This is a classic two-level trie over UTF-8 bytes (ASCII fast path + continuation-byte indexing).
  - Packed value carries class + bracket bits; bracket XOR mask indexes into `xorMasks` to locate paired bracket behavior.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/bidi/trieval.go`

- **Purpose**: Defines the semantic meaning of trie values: BiDi `Class` enum and packed-bit layout contract.
- **Important symbols/configuration**:
  - `type Class uint`: canonical BiDi class type.
  - Base classes: `L`, `R`, `EN`, `AL`, etc. (`numClass` marks end of basic classes).
  - Formatting/isolate controls: `LRO`, `RLO`, `LRE`, `RLE`, `PDF`, `LRI`, `RLI`, `FSI`, `PDI`.
  - `unknownClass = ^Class(0)`: sentinel for invalid/unknown state.
  - Bit layout comment for trie entry:
    - bits `3..0`: class
    - bit `4`: open/close bracket flag (`openMask`)
    - bits `7..5`: bracket XOR mask index (`xorMaskShift`)
- **Dependencies**:
  - Consumed by generated table files (`tables*.go`) and bidi processing logic.
- **Integration role**:
  - Serves as the ABI contract between generated numeric tables and runtime interpretation code.
- **Risks / caveats**:
  - Any enum reorder/change would break compatibility with pre-generated table bytes.
  - Correctness depends on keeping bit-layout constants aligned with table generator output.
- **Study notes**:
  - Read this file first when reverse-engineering table values: it explains exactly how each `uint8` entry should be decoded.

