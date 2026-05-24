# Research: sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/ocb/rfc7253_test_vectors_suite_b.go

Source group: `group-032937-c697c8f399fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/ocb/ocb.go`

- **Purpose**: Core OCB AEAD implementation (RFC 7253) for 128-bit block ciphers (AES family), providing authenticated encryption via `cipher.AEAD` (`Seal`/`Open`).
- **Important symbols/configuration**:
  - `type ocb`: runtime state (`block`, `tagSize`, `nonceSize`, precomputed `mask`, cached `reusableKtop`).
  - `NewOCB` / `NewOCBWithNonceAndTagSize`: constructor + parameter validation.
  - `Seal` / `Open`: AEAD interface; `Open` zeroes decrypted output on tag failure.
  - `crypt(enc|dec, ...)`: shared encrypt/decrypt path; computes offsets, processes full/partial blocks, derives tag.
  - `hash(adata)`: OCB associated-data hash.
  - `mask` + `initializeMaskTable` + `extendTable`: manages OCB `L_*`, `L_$`, `L_i` doubling table.
  - Defaults: `defaultNonceSize=15`, `defaultTagSize=16`.
- **Dependencies**:
  - Go stdlib: `crypto/cipher`, `crypto/subtle`, `math/bits`, `bytes`, `errors`.
  - Internal helper: `github.com/ProtonMail/go-crypto/internal/byteutil` (`XorBytes*`, `ShiftNBytesLeft`, `GfnDouble`, `SliceForAppend`).
- **Integration role**:
  - Vendored crypto primitive used where Moby/its dependencies need OCB mode (non-GCM AEAD path).
  - Exposes standard `cipher.AEAD`, so callers can swap with minimal interface friction.
- **Risks / caveats**:
  - **Stateful cache not synchronized**: `reusableKtop` mutates on each call; shared instance across goroutines is likely race-prone/non-thread-safe.
  - Constructor permits `tagSize==0` (comment says panic on zero nonce only); zero-length tag is insecure and should be avoided by callers.
  - `Seal`/`Open` accept nonce length `<= nonceSize` (panic only when `>`); variable nonce length may surprise integrators expecting exact length checks.
  - Security limits from comments are not enforced (nonce uniqueness, max blocks/key, consistent tag length discipline are caller responsibilities).
- **Study notes**:
  - Implementation closely mirrors RFC flow: nonce-derived offset (`Ktop`/`Stretch`), block-index-dependent `L_ntz(i)`, checksum, AD hash, final tag mix.
  - Performance optimization: `Ktop` cache saves one block-cipher call for nonce streams sharing top bits (e.g., incremental nonces).

## `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/ocb/random_vectors.go`

- **Purpose**: Auto-generated randomized OCB test vectors extending RFC coverage, especially `bottom` values beyond RFC examples.
- **Important symbols/configuration**:
  - `var randomVectors = []struct{ key, nonce, header, plaintext, ciphertext string }`.
  - Covers multiple key sizes (128/192/256) and random nonce/header/plaintext lengths; tag size indicated as 128-bit in file comments.
- **Dependencies**:
  - No imports; pure data fixture file.
- **Integration role**:
  - Consumed by tests to validate correctness across broader input space than fixed RFC suites.
  - Useful for regression detection around offset derivation and partial-block handling.
- **Risks / caveats**:
  - Large embedded constants increase vendored size/readability cost.
  - As generated data, provenance/tooling is not embedded here; regeneration path may be unclear without upstream context.
- **Study notes**:
  - Good target for fuzz/regression harnesses because vectors vary AD/plaintext lengths and nonce patterns that stress offset math.

## `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/ocb/rfc7253_test_vectors_suite_a.go`

- **Purpose**: RFC 7253 Suite A vectors (shared key, many nonce/header/plaintext combinations) as canonical conformance fixtures.
- **Important symbols/configuration**:
  - `testKey` decoded from fixed hex string.
  - `rfc7253testVectors []struct{ nonce, header, plaintext, ciphertext string }` with expected ciphertext+tag outputs.
- **Dependencies**:
  - `encoding/hex` for key decoding.
- **Integration role**:
  - Baseline interoperability/correctness validation against RFC-known outputs.
  - Ensures behavior across empty/non-empty AD and plaintext, plus varying message lengths.
- **Risks / caveats**:
  - File only defines data; effectiveness depends on external tests actually iterating all vectors.
  - Naming is close to other vector vars (`rfc7253TestVector...`), so test code must reference precisely.
- **Study notes**:
  - Includes edge cases of empty AD or empty plaintext that are critical for AEAD correctness.

## `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/ocb/rfc7253_test_vectors_suite_b.go`

- **Purpose**: Additional RFC 7253 vectors: one explicit 96-bit tag case and algorithm test outputs across key/tag length combinations.
- **Important symbols/configuration**:
  - `rfc7253TestVectorTaglen96`: fixed key/nonce/header/plaintext/ciphertext with 96-bit tag.
  - `rfc7253AlgorithmTest`: matrix of `{KEYLEN, TAGLEN, OUTPUT}` expected values for 128/192/256-bit keys and 128/96/64-bit tags.
- **Dependencies**:
  - No imports; data-only fixture.
- **Integration role**:
  - Validates non-default tag-length handling and algorithm-level consistency for multiple key sizes.
  - Complements Suite A by checking parameterized behavior, not just one key/tag profile.
- **Risks / caveats**:
  - If test harness doesn’t enforce key/tag length setup exactly as RFC prescribes, false failures/pass conditions are possible.
  - 64-bit tags are included for RFC coverage but are weaker in practice; production callers should prefer longer tags.
- **Study notes**:
  - Useful for verifying constructor/config wiring (`nonceSize`/`tagSize`) and ensuring tag truncation logic matches expected outputs.

