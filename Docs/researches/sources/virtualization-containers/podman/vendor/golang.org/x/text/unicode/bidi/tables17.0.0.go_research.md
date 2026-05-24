# Research: sources/virtualization-containers/podman/vendor/golang.org/x/text/unicode/bidi/tables17.0.0.go

Source group: `group-035898-5f283bb77cc3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/virtualization-containers/podman/vendor/golang.org/x/text/unicode/bidi/tables17.0.0.go`

- **Purpose**: Generated Unicode BiDi lookup tables and trie traversal for Unicode `17.0.0` (`//go:build go1.27`). It maps the first UTF-8 rune in input to a compact bidi property value.
- **Important symbols/config**:
  - `UnicodeVersion = "17.0.0"` pins table data version.
  - `xorMasks` provides bracket-pair XOR transforms (used with packed bracket metadata).
  - `bidiTrie` + `lookup`, `lookupString` perform validated UTF-8 traversal and return `(value, size)`.
  - `lookupUnsafe`, `lookupStringUnsafe` skip checks and assume full valid rune.
  - `lookupValue` resolves trie node to final byte from `bidiValues`.
  - `bidiValues` (17,280 bytes) + `bidiIndex` (3,328 bytes) are the compressed core data; file reports total ~20 KiB and checksum.
- **Dependencies**:
  - Depends on package-local encoding contract from `trieval.go` (low bits class, upper bits bracket metadata).
  - Consumed by higher-level bidi rule implementation in the same package.
- **Integration role**: This is the performance-critical data plane for rune classification during bidi processing; other logic layers interpret returned packed bytes.
- **Risks**:
  - Generated file: manual edits will be lost.
  - Unsafe APIs can panic or misbehave if caller violates “full valid UTF-8 rune” precondition.
  - UTF-8 error handling consumes varying byte counts; misuse could desync callers that assume different recovery behavior.
  - Build tag `go1.27` means this exact table file is excluded on older toolchains.
- **Study notes**:
  - Returned byte is not just class; it includes bracket/open metadata in upper bits.
  - `newBidiTrie(i int)` ignores `i` here, implying this generated variant has one concrete trie layout.

## File: `sources/virtualization-containers/podman/vendor/golang.org/x/text/unicode/bidi/trieval.go`

- **Purpose**: Defines the bidi class type system and packed-entry bit layout contract used by generated trie tables.
- **Important symbols/config**:
  - `type Class uint` and constants `L..AL`, `Control`, and formatting/isolate controls (`LRO`, `RLO`, `LRE`, `RLE`, `PDF`, `LRI`, `RLI`, `FSI`, `PDI`).
  - `numClass` sentinel separates base classes from control-like values.
  - `unknownClass = ^Class(0)` sentinel for invalid/unset class.
  - Bit layout doc for trie entry:
    - bits `3..0`: class
    - bit `4`: bracket open flag (`openMask = 0x10`)
    - bits `7..5`: bracket XOR mask index (`xorMaskShift = 5`)
- **Dependencies**:
  - Directly paired with generated table files (like `tables17.0.0.go`) that store packed entry bytes.
- **Integration role**: Serves as the semantic decoding spec for raw trie bytes and central enum for bidi algorithm stages.
- **Risks**:
  - Any mismatch between this bit-contract and generated table encoding would silently corrupt classification/bracket behavior.
  - `Control` + explicit formatting constants require careful handling to avoid conflating algorithm control state with normal character classes.
- **Study notes**:
  - Treat this file as the authoritative schema for interpreting trie bytes.
  - When debugging class outputs, decode packed bytes with `openMask`/`xorMaskShift` before mapping low nibble to `Class`.

