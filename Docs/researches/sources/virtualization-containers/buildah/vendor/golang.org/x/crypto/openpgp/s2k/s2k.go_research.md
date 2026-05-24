# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/openpgp/s2k/s2k.go

Source group: `group-028077-6a81555a1dae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/openpgp/s2k/s2k.go`

**Purpose**
Implements OpenPGP S2K (string-to-key) derivation modes from RFC 4880: simple, salted, and iterated+salted. It also parses/serializes S2K descriptors used in OpenPGP packet formats and maps OpenPGP hash IDs to Go `crypto.Hash`.

**Important symbols / configuration**
- `type Config`
  - `Hash crypto.Hash`: default hash for serialization (`SHA1` fallback via `(*Config).hash()`).
  - `S2KCount int`: iteration strength hint; clamped to `[1024, 65011712]`, default encoded value corresponds to `65536`.
- Count encoding helpers:
  - `encodeCount(i int) uint8`: maps real iteration count to OpenPGP encoded byte (rounds up to representable).
  - `decodeCount(c uint8) int`: decodes OpenPGP count byte to actual iteration count.
- KDF functions:
  - `Simple`, `Salted`, `Iterated`: fill output key bytes by repeated hash-block expansion with OpenPGP’s zero-prefix rule.
- Wire-format handling:
  - `Parse(r io.Reader)`: reads S2K type/hash/salt/count and returns a closure `func(out, in []byte)` implementing that transform.
  - `Serialize(...)`: writes iterated+salted S2K descriptor and derives key bytes.
- Hash mapping:
  - `hashToHashIdMapping` + `HashIdToHash`, `HashIdToString`, `HashToHashId`.

**Dependencies**
- Standard: `crypto`, `hash`, `io`, `strconv`.
- External: `golang.org/x/crypto/openpgp/errors`.
- Relies on `crypto.Hash.Available()` and constructor `hash.New()`.

**Integration role**
- Acts as the passphrase-to-key derivation layer for OpenPGP symmetric encryption/decryption flows in vendored `openpgp`.
- `Parse` is for consuming existing OpenPGP material; `Serialize` is for emitting new S2K metadata plus derived key material.

**Risks / caveats**
- Package is explicitly deprecated/unmaintained except security fixes; long-term maintenance risk.
- Default hash is `SHA1` (legacy compatibility, weaker by modern standards).
- `Parse` closures capture and reuse a single `hash.Hash` instance; concurrent use of returned function is not safe.
- `encodeCount` panics if called out of range (internal callers guard this).
- Uses OpenPGP S2K (not memory-hard), weaker than modern password KDFs for new designs.

**Study notes**
- OpenPGP count byte is logarithmic-ish; requested `S2KCount` may be rounded up.
- `Iterated` enforces minimum hashed bytes of `len(salt||passphrase)` even if count is smaller.
- `Serialize` always emits mode `3` (iterated+salted), even though parser supports modes `0`, `1`, `3`.
- Hash ID table mirrors RFC 4880 hash registry subset (MD5/SHA family/RIPEMD160).

