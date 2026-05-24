# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/ieee754/ieee754.go

Source group: `group-034010-47941ebf423f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/ieee754/ieee754.go`

**Purpose**
- Provides minimal helpers to decode IEEE-754 floating-point values (`float32`, `float64`) from raw byte buffers, using WebAssembly-expected little-endian layout.

**Important symbols / configuration**
- `DecodeFloat32(buf []byte) (float32, error)`
  - Requires at least 4 bytes; otherwise returns `io.ErrUnexpectedEOF`.
  - Uses `binary.LittleEndian.Uint32(buf[:4])` then `math.Float32frombits`.
- `DecodeFloat64(buf []byte) (float64, error)`
  - Requires at least 8 bytes; otherwise returns `io.ErrUnexpectedEOF`.
  - Uses `binary.LittleEndian.Uint64(buf)` then `math.Float64frombits`.
- Endianness is fixed to little-endian (aligned with Wasm binary format noted in comments).

**Dependencies**
- Standard library only:
  - `encoding/binary` for endian-aware integer extraction.
  - `math` for bit-pattern-to-float conversion.
  - `io` for `ErrUnexpectedEOF`.

**Integration role**
- Internal utility in `wazero` vendored code, likely used by binary decoders/parsers when reading Wasm numeric constants or memory values.
- Keeps bit-exact conversion behavior (including NaN payloads/sign bits) by using `Float{32,64}frombits` instead of numeric parsing.

**Risks / edge cases**
- Caller must provide correctly aligned byte slices; function only checks minimum length.
- `DecodeFloat64` uses `Uint64(buf)` (not `buf[:8]`), but length guard ensures safety.
- No validation of semantic float classes (NaN/Inf/subnormal); raw IEEE patterns are accepted by design.

**Study notes**
- This file is intentionally small and deterministic: bounds check + little-endian read + bit reinterpretation.
- Good reference point for understanding how Wasm runtimes preserve exact floating-point bit patterns during decode.

