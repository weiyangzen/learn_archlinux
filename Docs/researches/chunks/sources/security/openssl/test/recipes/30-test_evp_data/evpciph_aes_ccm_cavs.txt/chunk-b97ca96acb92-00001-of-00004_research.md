## `sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_ccm_cavs.txt` (chunk `00001/00004`)

### Purpose
- Data-driven EVP test vectors for AES-CCM, sourced from NIST CCM CAVS / SP800-38C-style cases.
- This chunk focuses heavily on **decryption-verification** behavior (auth success vs auth failure), then begins **“NIST CCM 128 Variable Associated Data Tests.”**

### Important symbols / configuration in this chunk
- Per-test stanza fields:
  - `Cipher` (`aes-128-ccm`, `aes-192-ccm`, `aes-256-ccm`)
  - `Key`, `IV`, `AAD`, `Tag`, `Plaintext`, `Ciphertext`
  - Optional `Operation = DECRYPT`
  - Optional `Result = CIPHERUPDATE_ERROR` (expected failure cases)
- Multiple `Title = ...` blocks:
  - `NIST CCM 128 Decryption-Verification Process Tests`
  - `NIST CCM 192 Decryption-Verification Process Tests`
  - `NIST CCM 256 Decryption-Verification Process Tests`
  - Start of `NIST CCM 128 Variable Associated Data Tests`
- Coverage patterns visible:
  - Empty and non-empty `AAD`/payload combinations
  - Different nonce (`IV`) lengths (CCM parameterization)
  - Different tag lengths (short and full-length tags)
  - Many intentionally failing decrypt/auth checks (`CIPHERUPDATE_ERROR`)

### Dependencies
- Parsed by OpenSSL’s EVP data-test framework (inference from path/name and stanza format).
- Depends on AES-CCM EVP cipher implementations for 128/192/256-bit keys.
- Depends on expected error mapping where auth failure is surfaced as `CIPHERUPDATE_ERROR`.

### Integration role
- Conformance + regression guardrail for CCM behavior across key sizes and parameter variants.
- Validates both positive vectors and negative auth-failure vectors, which is critical for AEAD correctness and security guarantees.

### Risks / maintenance concerns
- Very large, repetitive vector corpus: easy to introduce copy/paste or truncation mistakes.
- Error expectation is string-matched (`CIPHERUPDATE_ERROR`), so behavior differences across implementations/providers could cause fragile failures.
- Chunk is partial (`00001/00004`), so full-file completeness/consistency cannot be verified from this view alone.

### Study notes
- Treat this as a **declarative test dataset**, not algorithm logic.
- For understanding execution semantics, pair with the EVP test parser/runner that interprets `Operation` and `Result`.
- Negative tests dominate many sections; don’t misread them as bad vectors—they are expected auth-fail cases.
