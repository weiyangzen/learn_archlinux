# Research: sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/internal/conv/conv.go

Source group: `group-033089-75be7c4d243d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/internal/conv/conv.go`

**Purpose**
Utility conversion layer for CIRCL internals: endian transforms (`[]byte`/`[]uint64`), `big.Int` marshaling helpers, hex formatting, and `cryptobyte` binary encode/decode wrappers.

**Important symbols / behavior**
- `BytesLe2Hex`, `Uint64Le2Hex`: debug/display helpers for little-endian numeric buffers (always `0x`-prefixed, empty => `0x00`).
- `BytesLe2BigInt`, `Uint64Le2BigInt`: reconstruct big integers from LE storage.
- `BigInt2BytesLe`, `BigInt2Uint64Le`: write non-negative integers into fixed-size LE buffers with zero padding.
- `BytesBe2Uint64Le`, `Uint64Le2BytesLe`, `Uint64Le2BytesBe`: bridge between BE wire bytes and LE limb representation.
- `MarshalBinary`, `MarshalBinaryLen`, `UnmarshalBinary`: thin wrappers around `cryptobyte` builder/parser with strict full-consumption check in unmarshal.

**Dependencies**
- Stdlib: `encoding/binary`, `fmt`, `math/big`, `strings`.
- External: `golang.org/x/crypto/cryptobyte` (`MarshalingValue`, `String`, builders).

**Integration role**
- Shared internal primitive for crypto code that stores arithmetic values as LE limbs but often emits/parses BE byte encodings.
- Centralizes conversion logic to reduce duplicate endian/serialization code across CIRCL components vendored in Moby.

**Risks / sharp edges**
- Endianness is mixed by design; misuse at call sites can silently produce wrong values.
- `BigInt2BytesLe`/`BigInt2Uint64Le` are mostly fail-silent on overflow/invalid sign (no error return), so callers must pre-validate size/sign expectations.
- `BigInt2Uint64Le` behavior differs subtly from its comment on “not modified” cases: for negative values, tail words can still be zeroed due post-loop clearing.
- `UnmarshalBinary` rejects `nil`, decode failure, or trailing bytes; strictness is good for safety but can surprise callers expecting partial reads.

**Study notes**
- Verify callers rely on strict full-buffer consumption from `UnmarshalBinary`.
- Add/inspect tests for boundary cases: zero, negative `big.Int`, exact-fit vs overflow, non-8-byte-aligned inputs in `BytesBe2Uint64Le`.
- If touched later, consider returning explicit errors from write-conversion APIs to avoid silent no-op semantics.

