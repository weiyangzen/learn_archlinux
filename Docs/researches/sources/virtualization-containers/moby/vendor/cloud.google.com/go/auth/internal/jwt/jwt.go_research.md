# Research: sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/internal/jwt/jwt.go

Source group: `group-032823-84fa1dee42f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/internal/jwt/jwt.go`

**Purpose**
Implements lightweight JWT/JWS helpers for Google auth internals: building headers/claims, signing (`EncodeJWS`), decoding claims (`DecodeJWS`), and signature verification (`VerifyJWS`) for RSA/ECDSA SHA-256 tokens.

**Important symbols and configuration**
- Constants:
  - `HeaderAlgRSA256 = "RS256"`, `HeaderAlgES256 = "ES256"`, `HeaderType = "JWT"`.
  - `es256KeySize = 32` (P-256 coordinate byte width; signature expected as 64-byte `r||s`).
- `Header`:
  - Fields: `alg`, `typ`, `kid`.
  - `encode()` marshals JSON then base64url (unpadded).
- `Claims`:
  - Standard-ish fields: `iss`, `scope`, `exp`, `iat`, `aud`, `sub`.
  - `AdditionalClaims map[string]interface{}` excluded from primary struct marshal (`json:"-"`), then manually merged into JSON object.
  - `encode()` defaults:
    - `Iat`: now minus 10s skew.
    - `Exp`: `Iat + 1h` if unset.
    - Rejects `Exp < Iat`.
- `EncodeJWS(header, claims, signer crypto.Signer)`:
  - Creates `header.payload`, hashes with SHA-256, signs using provided signer.
  - For `ES256`, converts ASN.1 DER ECDSA signature from signer into raw `r||s` form before output.
- `DecodeJWS(payload)`:
  - Splits token, decodes payload section, unmarshals once into `Claims`, again into `AdditionalClaims` map.
- `VerifyJWS(token, key)`:
  - Validates 3-part token format.
  - Verifies SHA-256 signature for:
    - `*rsa.PublicKey` via PKCS#1 v1.5.
    - `*ecdsa.PublicKey` expecting 64-byte raw signature (`r||s`).

**Dependencies**
- Crypto: `crypto`, `rsa`, `ecdsa`, `sha256`, `rand`, `asn1`, `big`.
- Encoding/parsing: `json`, `base64`, `bytes`, `strings`.
- Time/error formatting: `time`, `errors`, `fmt`.

**Integration role**
- Vendor auth component likely used to mint service-account style JWT assertions and verify inbound signed tokens in Google auth flows.
- Uses `crypto.Signer` abstraction, so key material may come from software keys, HSM/KMS-backed signers, etc.

**Risks / caveats**
- `DecodeJWS` does not verify signature; callers must separately invoke `VerifyJWS`.
- `DecodeJWS` accepts tokens with `len(parts) >= 2` (not strictly 3), so malformed JWS may still decode claims.
- `Claims.encode()` mutates `Claims` (`Iat`, `Exp`) in place; reused objects can carry stale timestamps.
- `AdditionalClaims` merge is manual JSON concatenation; relies on object shape assumptions and can produce duplicate keys with last-write behavior.
- `VerifyJWS` ignores `Header.Algorithm`; verification is driven only by provided public key type.
- ECDSA path assumes raw 64-byte signature in verification and DER-to-raw conversion only in signing, so format mismatch across producers/consumers is possible.

**Study notes**
- Good example of ES256 signature format interoperability: DER from `crypto.Signer` vs JOSE-required fixed-width `r||s`.
- Skew compensation (`now - 10s`) is intentional to reduce clock-drift rejection.
- If auditing usage, check that callers enforce `aud/iss/sub` semantics and token expiry, since this file focuses on serialization/signature primitives rather than full JWT validation.

