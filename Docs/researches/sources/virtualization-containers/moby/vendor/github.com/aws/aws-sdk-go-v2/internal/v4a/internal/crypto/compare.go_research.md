# Research: sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/internal/v4a/internal/crypto/compare.go

Source group: `group-033002-c3fa3d934688`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/internal/v4a/internal/crypto/compare.go`

- **Purpose**: Implements `ConstantTimeByteCompare(x, y []byte)`, a constant-time style comparison for equal-length byte slices interpreted as big-endian values.
- **Important symbols/configuration**:
  - `ConstantTimeByteCompare` returns `(int, error)` with contract:
    - error if lengths differ
    - `-1` if `x < y`, `0` if equal, `+1` if `x > y`
  - Uses bit arithmetic per byte to accumulate `xLarger`/`yLarger` without early-return on value mismatch.
- **Dependencies**:
  - Only standard `fmt` for the length-mismatch error.
- **Integration role**:
  - Low-level utility likely used where deterministic ordering/equality is needed on fixed-size cryptographic byte arrays without data-dependent branch exits.
- **Risks/edge cases**:
  - Not fully branch-free globally because it exits early on length mismatch; caller should normalize lengths beforehand if that matters to side-channel posture.
  - Correctness assumes big-endian numeric interpretation and equal-length inputs.
- **Study notes**:
  - The `>> 8`/`& 1` trick turns sign of byte subtraction into a 0/1 flag.
  - `x &^ yLarger` and symmetric update prevent later bytes from overriding an earlier decisive difference.

### `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/internal/v4a/internal/crypto/ecc.go`

- **Purpose**: Provides ECDSA key helpers, ASN.1 ECDSA signature verification, and an HMAC-based NIST SP 800-108 counter-mode KDF.
- **Important symbols/configuration**:
  - `ECDSAKey(curve, d []byte) *ecdsa.PrivateKey`: builds private key from raw private scalar bytes.
  - `ECDSAKeyFromPoint(curve, d *big.Int) *ecdsa.PrivateKey`: computes public point via `curve.ScalarBaseMult`.
  - `ECDSAPublicKey(curve, x, y []byte) (*ecdsa.PublicKey, error)`: validates point with `curve.IsOnCurve`.
  - `VerifySignature(key, hash, signature []byte) (bool, error)`: ASN.1-unmarshals `(R,S)` then calls `ecdsa.Verify`.
  - `HMACKeyDerivation(hash, bitLen, key, label, context []byte) ([]byte, error)`:
    - Counter is 32-bit big-endian (`int32(i)`), starts at 1.
    - Fixed input is `label || 0x00 || context || [L]_32` (`L = bitLen`).
    - Enforces `n <= 0x7FFFFFFF` and `bitLen <= 0x7FFFFFFF`.
    - Returns first `bitLen/8` bytes.
- **Dependencies**:
  - Standard crypto/math/encoding packages: `crypto/ecdsa`, `elliptic`, `hmac`, `asn1`, `binary`, `hash`, `math`, `math/big`, plus `bytes`, `fmt`.
- **Integration role**:
  - Internal crypto primitives for AWS SDK v2 SigV4a internals: key material handling, signature verification, and deterministic key derivation building blocks.
- **Risks/edge cases**:
  - `HMACKeyDerivation` truncates with `bitLen/8`; non-byte-aligned bit lengths silently drop remainder bits.
  - No explicit checks for zero/invalid private scalar ranges in key constructors; relies on downstream curve operations/usage expectations.
  - `VerifySignature` trusts ASN.1 parse shape; malformed signatures return unmarshal errors.
- **Study notes**:
  - KDF construction aligns with SP 800-108 counter mode structure (`PRF(K, [i]_r || fixedInput)`).
  - `ecdsaSignature` struct maps directly to DER sequence of two integers (`R`, `S`).

