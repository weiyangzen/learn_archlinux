# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/armor/encode.go

Source group: `group-029110-c8c61641469e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/armor/armor.go`

**Purpose**
- Implements streaming decode of OpenPGP ASCII Armor (RFC 4880 style): finds `-----BEGIN ...-----`, parses headers, base64-decodes body, validates optional CRC24 checksum, and stops at `-----END ...-----`.
- Explicitly marked deprecated/unmaintained upstream except security fixes.

**Important symbols / configuration**
- `type Block`: decoded armor unit with `Type`, `Header`, and streaming `Body io.Reader`.
- `Decode(in io.Reader) (*Block, error)`:
  - Skips leading garbage until a valid armor start line.
  - Parses header lines `Key: Value` with continuation support from `bufio.Reader.ReadLine` (`isPrefix` logic).
  - On malformed headers, jumps to `TryNextBlock` to keep scanning.
  - Sets up layered readers for base64 + CRC checking.
- CRC constants and function:
  - `crc24Init`, `crc24Poly`, `crc24Mask`, `crc24(...)`.
- `lineReader`:
  - Reads one armor line at a time, enforces max data-line length (`<=96`), detects checksum line (`=xxxx`) and end marker.
  - Records expected CRC from checksum line.
- `openpgpReader`:
  - Wraps base64 decoder, updates running CRC, compares against `lineReader` CRC at EOF.
- `ArmorCorrupt = errors.StructuralError("armor invalid")`: canonical structural-failure signal.

**Dependencies**
- Stdlib: `bufio`, `bytes`, `encoding/base64`, `io`.
- Internal dependency: `golang.org/x/crypto/openpgp/errors` for structured parse error typing.

**Integration role**
- Reader-side primitive for any vendored OpenPGP workflow that ingests armored keys/signatures/messages.
- Designed for large payloads via streaming; consumers read from `Block.Body` instead of buffering full decoded content.

**Risks / edge cases**
- `Decode` may read past block end; caller must treat input stream as consumed/non-reusable.
- Header parsing is strict (`": "` required); malformed headers are skipped by rescanning for next block.
- Uses `map` for headers; duplicate keys overwrite prior values.
- Base64 line-length rule (`>96` invalid) may reject nonconformant producers.
- Package deprecation creates long-term maintenance/security/interoperability risk.

**Study notes**
- Data path is `lineReader -> base64.NewDecoder -> openpgpReader`; checksum verification happens only when body reaches EOF.
- `ReadLine` continuation handling (`ignoreNext`/`isPrefix`) is central to correctness and to avoiding oversized line abuse.


### FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/armor/encode.go`

**Purpose**
- Implements streaming encode to OpenPGP ASCII Armor: writes BEGIN/header section, base64 body with fixed line width, CRC24 checksum line, and END trailer.

**Important symbols / configuration**
- `Encode(out, blockType, headers) (io.WriteCloser, error)`:
  - Writes preamble `-----BEGIN <type>-----`.
  - Emits headers as `key: value` lines, blank separator line, then returns writer for payload.
- `type encoding`:
  - `Write`: updates running CRC24 then writes to base64 encoder.
  - `Close`: closes base64 layer, flushes line breaker, writes `\n=<crc-b64>\n-----END <type>-----`.
- `lineBreaker`:
  - Breaks base64 output into fixed 64-byte lines (`newLineBreaker(out, 64)`), newline separator `\n`.
- Utility bytes/constants: `armorHeaderSep`, `blockEnd`, `armorEndOfLineOut`, etc.
- `writeSlices(...)`: small helper for sequential writes.

**Dependencies**
- Stdlib: `encoding/base64`, `io`.
- Reuses symbols from `armor.go` in same package (`crc24`, `crc24Init`, `armorStart`, `armorEnd`, etc.).

**Integration role**
- Writer-side counterpart to `Decode`; used by components needing armored OpenPGP output (e.g., armored key/signature export in vendored paths).

**Risks / edge cases**
- Header order is nondeterministic (Go map iteration), so byte-for-byte output is unstable across runs.
- `encoding.Close()` calls `e.breaker.Close()` but does not check returned error; potential silent flush failure path.
- Line wrapping logic is recursive in `lineBreaker.Write`; generally fine for small chunks but still recursion-based.
- Correct trailer/checksum emission depends on caller always invoking `Close()`.

**Study notes**
- Writer stack is explicit and important: `encoding -> base64 encoder -> lineBreaker -> out`.
- CRC is computed over raw input bytes (pre-base64), matching decode-side verification semantics.

