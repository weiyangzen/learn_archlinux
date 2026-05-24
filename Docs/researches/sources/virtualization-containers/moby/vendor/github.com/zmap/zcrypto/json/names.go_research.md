# Research: sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/json/names.go

Source group: `group-034068-7e2cc0a0a4ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/json/dhe.go`
- **Purpose:** JSON encoding/decoding for finite-field Diffie-Hellman material (`DHParams`) and generic large integer crypto values (`cryptoParameter`).
- **Important symbols/config:** `DHParams` holds prime/generator, server/client public/private values, and optional `SessionKey`; `auxDHParams` controls JSON field names and `omitempty`; `cryptoParameter` serializes `*big.Int` as `{value, length}`.
- **Dependencies:** Go stdlib `encoding/json`, `math/big`.
- **Integration role:** Shared serialization layer for TLS key-exchange artifacts in the vendored `zcrypto/json` package, allowing stable JSON structure instead of raw Go crypto structs.
- **Risks:** `length` is derived from `Bytes()` output, so leading zero bytes are not preserved; private key/session fields can be serialized if populated (sensitive-data leakage risk); comments mention fields (`OurPrivate`/`TheirPrivate`) that do not exist, which can mislead maintainers.
- **Study notes:** `cryptoParameter` is reused by EC point/RSA-related serializers, so any format change here has broad compatibility impact.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/json/ecdhe.go`
- **Purpose:** JSON model for ECDHE-related TLS parameters, curve IDs, and elliptic-curve points.
- **Important symbols/config:** `TLSCurveID` with custom JSON `{name,id}`; `ECDHParams` with curve metadata and server/client keys; `ECPoint` marshaled via `cryptoParameter` for `X`/`Y`; `ECDHPrivateParams` stores opaque private bytes and bit length.
- **Dependencies:** `crypto/elliptic`, `encoding/json`, `math/big`, plus in-package maps from `names.go` (`ecIDToName`).
- **Integration role:** Bridges internal elliptic-curve structures to portable JSON for scan/output pipelines and later parsing.
- **Risks:** `ECPoint.UnmarshalJSON` assumes `x` and `y` exist (`aux.X.Int`, `aux.Y.Int`) and can panic on malformed/missing fields; `Curve` is excluded from JSON (`json:"-"`), so reconstruction relies on `TLSCurveID` externally; private key bytes may be exposed if set.
- **Study notes:** `TLSCurveID.UnmarshalJSON` only reads numeric `id`; `name` is informational on output, not authoritative on input.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/json/names.go`
- **Purpose:** Defines IANA TLS curve ID constants and bi-directional name/ID lookup maps.
- **Important symbols/config:** `const` block (`Sect*`, `Secp*`, `Brainpool*`), `ecIDToName`, `ecNameToID`, and `init()` population logic.
- **Dependencies:** Internal to package; no external imports.
- **Integration role:** Supports human-readable curve names in `TLSCurveID.Description()` and string↔ID conversions elsewhere in package.
- **Risks:** Hardcoded list can become stale versus evolving IANA assignments; duplicates/mismatches would silently affect naming behavior.
- **Study notes:** Map capacity `64` is preallocation only; both maps are explicitly mirrored, so edits must stay synchronized.

## `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/json/rsa.go`
- **Purpose:** JSON wrapper for `rsa.PublicKey` plus TLS RSA client key-exchange payload container.
- **Important symbols/config:** `RSAPublicKey` (embedded `*rsa.PublicKey`), `auxRSAPublicKey` (`exponent`, `modulus`, `length`), `RSAClientParams` (`length`, `encrypted_pre_master_secret`).
- **Dependencies:** `crypto/rsa`, `encoding/json`, `math/big`, `fmt`.
- **Integration role:** Normalizes RSA key serialization in the same style as other crypto parameter serializers in this package.
- **Risks:** Length validation compares modulus bit-length field with `len(modulus)*8`; good integrity check, but error text reports raw byte count in one placeholder, which is unit-confusing for debugging; as with other serializers, raw encrypted PMS bytes are sensitive if logged/exported.
- **Study notes:** `UnmarshalJSON` lazily allocates `rsa.PublicKey` if nil, making zero-value `RSAPublicKey` safe for decode flows.

