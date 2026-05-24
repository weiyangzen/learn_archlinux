# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/s2k/s2k.go

Source group: `group-037606-e4051a6b2a1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/s2k/s2k.go`

### Purpose
Implements OpenPGP S2K (string-to-key) transforms per RFC 4880 for deriving symmetric keys from passphrases, including parsing/serializing S2K descriptors and executing simple, salted, and iterated+salted derivation.

### Important symbols and configuration
- `type Config`
  - `Hash crypto.Hash`: default hash for serialization; defaults to SHA1 via `(*Config).hash()`.
  - `S2KCount int`: desired iteration strength for mode 3; normalized/clamped in `encodedCount()`.
- `encodeCount(i int) uint8` / `decodeCount(c uint8) int`
  - Implements RFC encoded iteration-count octet conversion for mode 3.
- `Simple`, `Salted`, `Iterated`
  - Core derivation routines writing derived bytes into caller-provided `out`.
  - Implement OpenPGP multi-block derivation pattern (zero-prefix per block index, repeated hashing to fill key length).
- `Parse(r io.Reader) (func(out,in []byte), error)`
  - Reads S2K spec bytes, validates hash mapping/availability, returns closure applying chosen transform.
- `Serialize(...) error`
  - Emits iterated+salted descriptor (type `3`) and derives key using chosen/default settings.
- Hash ID mapping helpers:
  - `HashIdToHash`, `HashIdToString`, `HashToHashId`
  - Backed by `hashToHashIdMapping` (MD5/SHA1/RIPEMD160/SHA2 family IDs).

### Dependencies
- Standard libs: `crypto`, `hash`, `io`, `strconv`.
- Internal package: `golang.org/x/crypto/openpgp/errors` for unsupported-format errors.
- Relies on `crypto.Hash.Available()` and runtime-linked hash implementations.

### Integration role
- Vendorized utility used by OpenPGP flows needing passphrase-based symmetric key derivation and S2K packet handling.
- `Parse` likely consumed while reading encrypted OpenPGP material; `Serialize` while writing passphrase-protected data.

### Risks and caveats
- Package is explicitly deprecated/unmaintained except security fixes (header warning).
- Historical default hash is SHA1 when config/hash is nil.
- Supports legacy hashes including MD5/SHA1 due to interoperability requirements.
- `Parse` captures a single `hash.Hash` instance in returned closure; concurrent use of that closure is not safe.
- `encodeCount` panics on out-of-range input (guarded by callers here, but still a sharp edge).
- Iteration count representation is coarse; requested `S2KCount` may be rounded up.
- No memory-hard KDF; OpenPGP S2K is weaker than modern KDFs (expected for compatibility).

### Study notes
- Focus on RFC 4880 §3.7.1 and encoded count formula behavior (`decodeCount`) to understand effective work factor.
- Trace mode bytes in `Parse`: `0` simple, `1` salted, `3` iterated+salted.
- For audits, check call sites for:
  - explicit hash selection (avoid accidental SHA1 default where policy disallows),
  - minimum acceptable `S2KCount`,
  - closure sharing across goroutines.

