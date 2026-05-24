# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/armor/encode.go

Source group: `group-037602-b440e330936b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/armor/armor.go`

**Purpose**
- Implements streaming decode of OpenPGP ASCII armor (RFC 4880-style), including base64 body parsing and CRC24 verification.
- Exposes decoded data as `Block{Type, Header, Body}` so large payloads can be read incrementally.

**Important symbols / configuration**
- `Block`: decoded armor envelope (`Type`, `Header`, streaming `Body`).
- `Decode(in io.Reader)`: scans for `-----BEGIN ...-----`, parses headers, returns streaming body reader.
- `lineReader`: reads armor body line-by-line, detects trailer/checksum line, enforces max encoded line length (`<=96`).
- `openpgpReader`: wraps base64 decoder and computes running CRC24 over decoded bytes.
- CRC constants/functions: `crc24Init`, `crc24Poly`, `crc24Mask`, `crc24(...)`.
- Error sentinel: `ArmorCorrupt` (`errors.StructuralError("armor invalid")`).

**Dependencies**
- Stdlib: `bufio`, `bytes`, `encoding/base64`, `io`.
- Vendored OpenPGP errors: `golang.org/x/crypto/openpgp/errors`.

**Integration role**
- Core inbound parsing layer for any vendored OpenPGP workflows that consume armored material (keys, signatures, blobs) in stream form.
- `Decode` explicitly warns that it may read past block end, so caller ownership of the underlying reader must account for that.

**Risks / edge cases**
- Package is explicitly deprecated/unmaintained except security fixes.
- CRC check is only enforced when checksum line is present (`crcSet`); missing checksum is effectively accepted.
- `Decode` buffer is fixed at `bufio.NewReaderSize(..., 100)`; long lines use `ReadLine` continuation behavior, which is subtle and easy to mis-handle in callers expecting strict formatting.
- Structural recovery path (`goto TryNextBlock`) can skip malformed candidate blocks while continuing scan; good for robustness, but can hide malformed input origins.
- Reader is not reusable in a precise framing sense because `Decode` may over-read.

**Study notes**
- Control flow is split cleanly: `lineReader` handles armor framing/checksum extraction, `openpgpReader` handles decode+CRC validation.
- Good file to study streaming parser composition with layered `io.Reader`s and deferred integrity checks at EOF.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/armor/encode.go`

**Purpose**
- Implements streaming encode of binary data into OpenPGP ASCII armor with headers, 64-char wrapped base64 body, CRC24 checksum, and `END` trailer.

**Important symbols / configuration**
- `Encode(out, blockType, headers)`: writes armor preamble/headers, returns `io.WriteCloser` for body.
- `encoding` (`Write`, `Close`): tracks CRC24 while forwarding data into base64 encoder.
- Writer stack: `encoding -> base64.NewEncoder -> lineBreaker -> out`.
- `lineBreaker`: enforces line width (`64`) with `\n` separators.
- Delimiters/constants: `armorStart`, `armorEnd`, `blockEnd` (`\n=`), `armorEndOfLineOut` (`-----\n`), header separator `": "`.

**Dependencies**
- Stdlib only: `encoding/base64`, `io`.
- Shares CRC logic/constants from `armor.go`.

**Integration role**
- Outbound counterpart to `Decode`; used where OpenPGP-compatible armored output is needed while streaming large data.
- Keeps memory bounded by writing incrementally through the writer chain.

**Risks / edge cases**
- `headers` iteration over Go map is nondeterministic, so header order is unstable (reproducibility/signature fixture comparisons can vary).
- `encoding.Close()` ignores returned error from `e.breaker.Close()` (it is called but not checked), so late write failures during final line flush could be missed.
- No sanitization of header keys/values; untrusted values with control chars could produce malformed armor.
- Correctness depends on caller invoking `Close()`; otherwise checksum/trailer are not emitted.

**Study notes**
- Useful example of composable streaming writers with integrity metadata finalized in `Close()`.
- `lineBreaker.Write` recursion is straightforward but worth reviewing for performance/clarity if adapting for very large chunk patterns.

