## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk-91bb1bd1c8b7-00003-of-00031)

- **Purpose**
  - This chunk is a large set of DRBG known-answer test vectors for OpenSSL EVP_RAND tests.
  - It appears to validate deterministic outputs for multiple DRBG modes/configurations against fixed entropy/nonce/additional inputs (largely NIST-style vectors).

- **Important symbols/configuration seen**
  - Section headers/keys define test context:
    - `RAND = CTR-DRBG` with `Cipher = AES-256-CTR`
    - `RAND = HASH-DRBG` with `Digest = SHA-1`, later `SHA-224`, `SHA-256`
    - `PredictionResistance = 0`
    - `GenerateBits = 512`, `640`, `896`, `1024`
    - `FIPSversion = <=3.1.0` appears for some SHA-224 groups (version-scoped expectations).
  - Per-case indexed fields (`.0` … `.14`):
    - `Entropy.N`, `Nonce.N`
    - optional `PersonalisationString.N`
    - optional `AdditionalInputA.N` / `AdditionalInputB.N`
    - expected `Output.N`
  - Named test block observed: `Title = Hash DRBG No Reseed Tests (from NIST test vectors)`.

- **Dependencies / integration role**
  - This file is data-driven input for EVP RAND test recipes (likely parsed by the OpenSSL evp test harness in `30-test_evp_data` flow).
  - It ties directly to provider DRBG implementations (CTR-DRBG/HASH-DRBG) by asserting exact byte outputs for fixed inputs.
  - Inference: section keys/field names are part of a parser contract used by recipe test code; formatting stability is critical.

- **Risks / maintenance concerns**
  - Extremely high-volume hex data makes manual edits error-prone (single nibble mistakes can invalidate cases).
  - Chunk starts mid-stream (first line is trailing hex), so structural context around boundaries can be easy to break.
  - `FIPSversion <=3.1.0` scoped vectors may become stale or mismatched when behavior/version policy changes.
  - Legacy digest coverage (`SHA-1`) is necessary for compatibility testing but can confuse intent if not clearly scoped as test vectors.

- **Study notes**
  - Treat the file as a declarative vector database: stanza-level metadata + indexed case tuples.
  - Case pattern is consistent and reusable for parser comprehension:
    - set DRBG mode/config once, then enumerate indexed inputs/expected outputs.
  - For debugging failures, diff at the per-index level (`Entropy/Nonce/AddInput/Output`) rather than scanning whole blocks.
  - Because this is a **partial chunk**, confirm full stanza starts/ends and parser delimiters in adjacent chunks before drawing conclusions about block completeness.
