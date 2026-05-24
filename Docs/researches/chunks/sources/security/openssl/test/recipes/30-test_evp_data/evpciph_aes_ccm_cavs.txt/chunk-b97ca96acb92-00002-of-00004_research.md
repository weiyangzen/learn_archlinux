## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_ccm_cavs.txt` (bytes 262144–524288)

### Purpose
This chunk is a large set of **NIST CAVS AES-CCM test vectors** used by OpenSSL EVP data-driven tests. It validates that CCM encryption outputs both expected `Ciphertext` and authentication `Tag` for given `Key`/`IV`/`AAD`/`Plaintext`.

### Important symbols and configuration
- `Title` marks suite boundaries; in this chunk:
  - `NIST CCM 192 Variable Associated Data Tests`
  - `NIST CCM 256 Variable Associated Data Tests`
  - beginning of `NIST CCM 128 Variable Nonce Tests`
- Per-case fields:
  - `Cipher` (`aes-128-ccm`, `aes-192-ccm`, `aes-256-ccm`)
  - `Key`, `IV`, `AAD`, `Tag`, `Plaintext`, `Ciphertext`
- The data exercises:
  - varying AAD lengths (including empty AAD in some sections)
  - varying nonce/IV lengths (especially at the start of Variable Nonce tests)
  - multiple key sizes
- Records are key-value blocks separated by blank lines; ordering and completeness are significant.

### Dependencies
- Consumed by OpenSSL’s EVP recipe test harness/parser for `30-test_evp_data`.
- Depends on AES-CCM implementations in EVP/provider paths producing exact deterministic vectors.

### Integration role
This file is a conformance/regression oracle: it catches CCM behavior drift across providers/build options by checking byte-accurate outputs for many parameter combinations.

### Risks
- **Format fragility**: missing blank lines/fields can mis-parse subsequent vectors.
- **Boundary-condition sensitivity**: nonce-length and AAD-length handling bugs are exactly what these vectors stress.
- **Do not deduplicate “similar” cases**: repeated-looking plaintext/ciphertext patterns can still be distinct due to different inputs.
- **Chunk is partial**: it ends mid-record (`AAD = ce01369d...`), so this view alone is not self-contained.

### Study notes
- This chunk appears to span:
  - tail of earlier AES-128 CCM variable-AAD data,
  - substantial AES-192 variable-AAD data,
  - substantial AES-256 variable-AAD data,
  - start of AES-128 variable-nonce data.
- When reviewing CCM logic, map each section to the CCM parameters it is meant to stress (`key size`, `nonce length`, `AAD length`) rather than individual vector values.
