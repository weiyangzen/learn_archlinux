## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/leb128/leb128.go`

**Purpose**
Implements LEB128 encode/decode helpers for signed/unsigned 32/64-bit integers, plus a wasm-specific signed-33-bit decode path (`DecodeInt33AsInt64`) used for block type/index semantics.

**Important symbols / configuration**
- Length limits:
  - `maxVarintLen32 = 5`, `maxVarintLen33 = 5`, `maxVarintLen64 = 10`
- Overflow errors:
  - `errOverflow32`, `errOverflow33`, `errOverflow64`
- Bit masks for sign extension / width control:
  - 33-bit path: `int33Mask*` constants (`2^33-1`, sign bit handling, wrap/subtract for negative range)
  - 64-bit path: `int64Mask3`, `int64Mask4`
- API split:
  - Encode: `EncodeInt32/64`, `EncodeUint32/64`
  - Decode from stream: `Decode*` funcs using `io.ByteReader`
  - Decode from slice: `Load*` funcs
  - Internal shared decoders: `decodeUint32`, `decodeInt32`, `decodeInt64` via `nextByte` callback

**Dependencies**
- Standard library only: `errors`, `fmt`, `io`
- Logic references Go’s varint implementation style (`encoding/binary/varint.go`) with custom overflow handling for exact bit widths.

**Integration role**
- Core binary codec utility under wazero internals vendored into containerd tree.
- Supports wasm binary parsing where LEB128 is pervasive.
- `DecodeInt33AsInt64` is a targeted compatibility path for wasm `BlockType` encoding constraints.

**Risks / edge cases**
- Multiple overflow checks are marked `fixme: can be optimized`; correctness-critical and somewhat complex.
- Error behavior differs by path:
  - Uint decoders often return raw `io.EOF`
  - Signed decoders wrap read failures as `fmt.Errorf("readByte failed: %w", err)`
- Subtle sign-extension and “unused bits” validation logic could regress if refactored without exhaustive boundary tests.
- `decodeInt32/decodeInt64` loop until terminator byte; malformed long continuations rely on overflow guard timing.

**Study notes**
- Compare boundary vectors across all decoders:
  - Min/max int32/int64, zero, `-1`, largest 5-byte/10-byte legal encodings, and first overflowing encodings.
- Pay special attention to final-byte unused-bit checks:
  - `decodeUint32`: `(b&0xf0) > 0` on 5th byte
  - `LoadUint64`: `b > 1` on 10th byte
  - Signed decoders: sign-dependent masks on terminal byte
- For wasm-focused understanding, trace call sites of `DecodeInt33AsInt64` in block/control instruction decoding paths.
