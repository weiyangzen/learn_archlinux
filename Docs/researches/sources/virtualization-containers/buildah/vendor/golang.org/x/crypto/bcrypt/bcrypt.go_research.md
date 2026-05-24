# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/bcrypt/bcrypt.go

Source group: `group-028061-62b0154ff12f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/bcrypt/base64.go`

**Purpose**
- Implements bcrypt-specific Base64 helpers, using bcrypt’s nonstandard alphabet (`./A-Za-z0-9`) instead of RFC4648 Base64.
- Provides encode/decode primitives used by salt/hash serialization in this package.

**Important symbols/configuration**
- `alphabet`: bcrypt custom alphabet.
- `bcEncoding`: `base64.NewEncoding(alphabet)`; central codec instance.
- `base64Encode(src)`: encodes and strips trailing `=` padding.
- `base64Decode(src)`: appends `=` to make input length divisible by 4, then decodes.

**Dependencies**
- Standard library: `encoding/base64`.

**Integration role**
- Called from `bcrypt.go` for:
  - Salt encoding in `newFromPassword`.
  - Salt decoding in `expensiveBlowfishSetup`.
  - Final hash encoding in `bcrypt(...)`.
- Padding behavior is critical for compatibility with bcrypt hash string format.

**Risks / edge cases**
- `base64Encode` assumes non-empty input (`dst[n-1]` indexing); current call sites always pass non-empty slices, but function itself is not defensive.
- `base64Decode` always appends at least one `=` even when input length is already multiple of 4 (`numOfEquals := 4 - len%4`), relying on decoder tolerance.
- `base64Decode` mutates `src` via `append`; safe in current usage but worth noting for callers expecting immutability.

**Study notes**
- This file is mainly about wire-format compatibility, not cryptographic strength.
- Any change to alphabet or padding-trim logic would break interoperability with existing bcrypt hashes.

---

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/bcrypt/bcrypt.go`

**Purpose**
- Core bcrypt implementation: password hashing, hash verification, cost parsing, and bcrypt hash string encoding/decoding.
- Ports Provos/Mazières bcrypt behavior with intentional compatibility quirks.

**Important symbols/configuration**
- Cost bounds:
  - `MinCost = 4`, `MaxCost = 31`, `DefaultCost = 10`.
- Version/config constants:
  - `majorVersion='2'`, `minorVersion='a'`.
  - `maxSaltSize=16`, `encodedSaltSize=22`, `encodedHashSize=31`, `minHashSize=59`.
- Public API:
  - `GenerateFromPassword(password, cost)`.
  - `CompareHashAndPassword(hashedPassword, password)`.
  - `Cost(hashedPassword)`.
- Error types:
  - `ErrMismatchedHashAndPassword`, `ErrHashTooShort`, `ErrPasswordTooLong`.
  - `HashVersionTooNewError`, `InvalidHashPrefixError`, `InvalidCostError`.
- Internal struct:
  - `hashed{hash, salt, cost, major, minor}` encapsulates parsed/generated fields.
- Compatibility constants/logic:
  - `magicCipherData` (`"OrpheanBeholderScryDoubt"` bytes).
  - Encode only first 23 of 24 encrypted bytes.
  - Key expansion includes trailing NULL byte.

**Dependencies**
- Stdlib: `crypto/rand`, `crypto/subtle`, `errors`, `fmt`, `io`, `strconv`.
- External vendored dependency: `golang.org/x/crypto/blowfish`.

**Integration role**
- Provides password hashing and verification primitive likely consumed by auth/credential handling in upstream code.
- Hash string format assembly/parsing (`$2a$<cost>$<salt><hash>`) enables storage/transport interoperability.
- `subtle.ConstantTimeCompare` prevents timing leaks during hash comparison.

**Risks / edge cases**
- Hard password limit: rejects `>72` bytes (`ErrPasswordTooLong`), matching bcrypt spec constraints.
- `newFromHash` accepts parsed structure based on minimum length and delimiters; malformed inputs can fail in version/cost parsing paths.
- Runtime cost is exponential (`rounds = 1 << cost`): high costs may be computationally expensive/DoS-sensitive if unbounded in calling code (though bounded by `MaxCost` here).
- `decodeVersion` allows older/equal major versions but rejects newer major only; minor handling is permissive by format.
- Security depends on callers choosing adequate cost (too-low configured cost weakens resistance).

**Study notes**
- Important to distinguish cryptographic behavior vs format behavior: several “bugs” are intentional for ecosystem compatibility.
- Verification recomputes hash with parsed salt+cost, then constant-time compares full formatted hash bytes.
- `Cost()` is intended for adaptive rehash workflows (detect stale low-cost hashes and upgrade on login).

