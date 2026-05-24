# Research: sources/virtualization-containers/podman/vendor/golang.org/x/crypto/openpgp/armor/encode.go

Source group: `group-035803-516a0426eec9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/openpgp/armor/armor.go`

**Purpose**
- Implements streaming decode of OpenPGP ASCII armor (RFC 4880 style): find `-----BEGIN ...-----`, parse headers, base64-decode body, validate optional CRC24 checksum, stop at `-----END ...-----`.
- Designed to handle large armored payloads via `io.Reader` streaming instead of full buffering.

**Important symbols / configuration**
- `type Block`: decoded unit with `Type`, `Header`, and streaming `Body`.
- `ArmorCorrupt`: structural parse/validation failure (`errors.StructuralError("armor invalid")`).
- CRC constants: `crc24Init`, `crc24Poly`, `crc24Mask`; `crc24()` computes RFC-compatible checksum.
- `lineReader`: line-oriented reader that:
  - detects end marker,
  - enforces line constraints (`len(line) <= 96`),
  - extracts checksum from `=xxxx`,
  - exposes EOF to base64 decoder boundary.
- `openpgpReader`: wraps base64 decoder and validates computed CRC against `lineReader` checksum at EOF.
- `Decode(in io.Reader)`: scans past leading garbage, parses BEGIN/header section, returns `*Block` with streaming body.

**Dependencies**
- Stdlib: `bufio`, `bytes`, `encoding/base64`, `io`.
- Internal x/crypto dependency: `golang.org/x/crypto/openpgp/errors`.

**Integration role**
- Consumer-facing entry for armored input parsing in vendored OpenPGP stack.
- Pairs with encoder in `encode.go`; downstream code reads `Block.Body` to obtain binary packet bytes.

**Risks / edge cases**
- `Decode` may read arbitrarily past block end; caller cannot safely reuse original reader position.
- Header continuation handling (`ReadLine` prefix behavior) is subtle; malformed headers trigger resync via `TryNextBlock`.
- Hard line-length checks and strict checksum parsing can reject non-conforming but “tolerated elsewhere” armor.
- Package is explicitly deprecated/unmaintained except security fixes; long-term interoperability/security risk.

**Study notes**
- Trace state machine in `Decode`: garbage-skip → begin-line parse → header parse → body stream setup.
- Verify how checksum absence is treated: CRC mismatch only checked when `crcSet` is true.
- Compare with RFC 4880 section 6.2 for allowed armor formatting vs current strictness.

---

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/openpgp/armor/encode.go`

**Purpose**
- Implements streaming encode of binary data into OpenPGP ASCII armor with:
  - BEGIN/END markers,
  - optional `Key: Value` headers,
  - base64 body split into fixed-width lines,
  - trailing CRC24 checksum line (`=<base64(3-byte CRC)>`).

**Important symbols / configuration**
- Output formatting bytes: `armorHeaderSep`, `blockEnd`, `newline`, `armorEndOfLineOut`.
- `writeSlices(out, ...[]byte)`: small helper for sequential writes.
- `lineBreaker`:
  - enforces fixed line width (`64` in `Encode`),
  - inserts `\n` between lines,
  - flushes residual bytes on `Close`.
- `encoding` (`io.WriteCloser`):
  - `Write`: updates running CRC (`crc24`) then writes through base64 encoder.
  - `Close`: closes base64 encoder, flushes line breaker, emits checksum + END trailer.
- `Encode(out, blockType, headers)`:
  - emits preamble and headers,
  - creates writer stack: `encoding -> base64 encoder -> lineBreaker -> out`.

**Dependencies**
- Stdlib only: `encoding/base64`, `io`.
- Shares CRC and armor marker constants from package-level declarations in `armor.go`.

**Integration role**
- Producer-side counterpart to `Decode`; used by callers to emit interoperable armored payloads incrementally.

**Risks / edge cases**
- Header map iteration order is nondeterministic in Go; output header order can vary run-to-run.
- `e.breaker.Close()` return value is ignored in `encoding.Close` (potentially drops flush error visibility).
- `lineBreaker.Write` uses recursion for overflow chunks; usually safe but worth noting for very large writes.
- Correct finalization depends on caller invoking `Close`; missing `Close` means invalid/incomplete armor.

**Study notes**
- Validate round-trip behavior with decoder for large streams and small chunk writes.
- Check newline conventions (`\n` only) against consumers expecting CRLF normalization.
- If deterministic output matters (tests/signatures), sort headers before writing.

