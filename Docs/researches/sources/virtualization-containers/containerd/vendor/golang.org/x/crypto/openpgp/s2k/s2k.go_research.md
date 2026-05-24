# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/s2k/s2k.go

Source group: `group-029114-08d811e1d19a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/s2k/s2k.go`

**Purpose**
Implements OpenPGP S2K (string-to-key) transforms per RFC 4880/4880-era behavior: Simple, Salted, and Iterated+Salted derivation from passphrase to key bytes, plus parsing/serialization of S2K descriptors.

**Important symbols and configuration**
- `type Config`
  - `Hash crypto.Hash`: default hash for `Serialize`; `nil`/zero => SHA1 (`hash()` helper).
  - `S2KCount int`: intended iteration strength for mode 3; clamped to `[1024, 65011712]`, default equivalent `65536` via encoded value `96`.
- `encodeCount(i int) uint8` / `decodeCount(c uint8) int`
  - RFC count-octet conversion logic; `encodeCount` chooses smallest encodable count `>= i`.
- KDF functions:
  - `Simple(out, h, in)`
  - `Salted(out, h, in, salt)`
  - `Iterated(out, h, in, salt, count)` (ensures `count >= len(salt+in)`).
- S2K IO:
  - `Parse(r io.Reader)` reads S2K spec and returns closure `func(out, in []byte)`.
  - `Serialize(w, key, rand, passphrase, c)` writes mode-3 descriptor and derives `key`.
- Hash ID mapping:
  - `HashIdToHash`, `HashIdToString`, `HashToHashId` via `hashToHashIdMapping` (MD5/SHA1/RIPEMD160/SHA2 set).

**Dependencies**
- Stdlib: `crypto`, `hash`, `io`, `strconv`.
- Internal package: `golang.org/x/crypto/openpgp/errors` for `UnsupportedError`.
- Relies on hash availability at runtime (`hash.Available()` in `Parse`).

**Integration role**
- Vendorized utility used by OpenPGP flows to interpret or emit S2K parameters and derive symmetric keys from passphrases.
- `Parse` supports consuming existing OpenPGP packets.
- `Serialize` supports producing compatible mode-3 (iterated+salted) descriptors and keys for encryption.

**Risks / caveats**
- Package is explicitly deprecated/unmaintained except security fixes.
- Historical defaults are weak by modern standards (SHA1 default; mapping includes MD5).
- `Parse` returns closures capturing a single `hash.Hash` instance; concurrent use of one returned function is unsafe (shared mutable hasher state).
- `encodeCount` panics if called out of range (internally guarded by `encodedCount`, but external callers could misuse).
- No memory hardening/modern KDF properties (compared with Argon2/scrypt/PBKDF2 expectations).

**Study notes**
- Iterative prefix-zero behavior (`for j := 0; j < i; j++ { h.Write(zero[:]) }`) matches OpenPGP multi-block key expansion semantics.
- Mode byte handling in `Parse`:
  - `0` simple,
  - `1` salted (8-byte salt),
  - `3` iterated+salted (8-byte salt + encoded count).
- `Serialize` always emits mode `3`, so write-path is opinionated toward stronger legacy option within OpenPGP S2K.

