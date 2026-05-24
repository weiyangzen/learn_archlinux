# Research: sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/internal/encoding/encoding.go

Source group: `group-032950-3e767632c36f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/internal/encoding/encoding.go`

**Purpose**
Defines the core `Field` interface for OpenPGP packet field encodings (RFC 4880/6637), standardizing decode/encode behavior across field types.

**Important symbols / configuration**
- `type Field interface`:
  - `Bytes() []byte`: decoded payload.
  - `BitLength() uint16`: logical bit size.
  - `EncodedBytes() []byte`: wire format.
  - `EncodedLength() uint16`: wire size in bytes.
  - `ReadFrom(io.Reader) (int64, error)`: streaming decode.

**Dependencies**
- Standard library: `io`.

**Integration role**
- Contract layer for internal encoding types (e.g., MPI, OID) so packet parsing/serialization code can treat different field encodings uniformly.

**Risks**
- `uint16` length fields cap representable sizes; callers must avoid oversized inputs.
- `Bytes()` exposes raw slices, so aliasing/mutation risks exist if callers do not copy.

**Study notes**
- This file is architecture-defining: understand it first, then inspect each concrete implementation for RFC edge-case handling and error semantics.

---

### `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/internal/encoding/mpi.go`

**Purpose**
Implements OpenPGP MPI (multi-precision integer) encoding/decoding with preserved original bit length for exact reserialization.

**Important symbols / configuration**
- `type MPI struct { bytes []byte; bitLength uint16 }`.
- `NewMPI(bytes []byte)`:
  - Trims leading zero bytes.
  - Computes bit length from first non-zero byte using `bits.Len8`.
- `EncodedBytes()`:
  - Prefixes big-endian 2-byte bit length + payload.
- `ReadFrom(io.Reader)`:
  - Reads 2-byte bit length, then `(bitLength+7)/8` data bytes.
  - Converts EOF to `io.ErrUnexpectedEOF`.
  - Contains commented workaround for malformed GnuPG leading-zero MPIs (not active).
- `SetBig(*big.Int)` initializes from Go big integers.

**Dependencies**
- Standard library: `io`, `math/big`, `math/bits`.

**Integration role**
- Used by OpenPGP packet/key material paths where RFC MPIs are required (public key params, signatures, etc.).
- Implements `Field` behavior expected by shared packet encoders/decoders.

**Risks**
- `bitLength` is trusted on read; no strict check that top bits of payload match declared bit length.
- Constructor and `SetBig` keep slice semantics (`Bytes()` returns internal slice).
- `uint16` bit length limits maximum supported MPI size.
- Commented-out GnuPG compatibility block means malformed legacy data may fail/round-trip differently.

**Study notes**
- Compare handling here with upstream Go OpenPGP variants for compatibility behavior.
- For fuzzing/review, target mismatched `bitLength` vs payload, short reads, and leading-zero corner cases.

---

### `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/internal/encoding/oid.go`

**Purpose**
Implements RFC 6637 OID field encoding: one-octet length prefix followed by OID bytes.

**Important symbols / configuration**
- `type OID struct { bytes []byte }`.
- Constants:
  - `maxOID = 254`.
  - Reserved lengths: `0x00` and `0xff`.
- `NewOID(bytes []byte)`:
  - Panics on reserved lengths or size > 254.
- `EncodedBytes()`:
  - Prefixes one-byte length.
- `ReadFrom(io.Reader)`:
  - Reads one length byte; rejects reserved values with `errors.UnsupportedError`.
  - Reads exactly that many bytes; maps EOF to `io.ErrUnexpectedEOF`.

**Dependencies**
- Standard library: `io`.
- Internal/vendor package: `github.com/ProtonMail/go-crypto/openpgp/errors`.

**Integration role**
- Supports ECC-related OpenPGP structures that carry OIDs (RFC 6637), interoperating with packet parsing and algorithm selection layers.

**Risks**
- Constructor uses `panic` for invalid input; unsafe if input is untrusted and not prevalidated.
- `Bytes()` returns internal slice directly (mutation/aliasing risk).
- No semantic validation of OID content bytes beyond length constraints.

**Study notes**
- Distinguish two validation modes: constructor hard-fails via panic, decoder returns typed errors.
- Reserved-length handling is RFC-facing and useful to test explicitly in parser behavior.

