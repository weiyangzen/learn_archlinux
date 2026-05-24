## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_encap.txt` (chunk 2/4)

**Purpose**
- This chunk is a large EVPPKEY KAT dataset for **ML-KEM-768 encapsulation** in OpenSSL tests.
- It encodes deterministic known-answer vectors (KATs) and parser/validation negative cases.

**Important symbols / configuration fields**
- `# Official test vector N, seed: "..."`: vector identifier and seed provenance.
- `FIPSversion = >=3.5.0`: gates execution to FIPS-capable versions.
- `Kem = ML-KEM-768`: algorithm under test.
- `Entropy = ...`: deterministic entropy input for encapsulation.
- `EncodedPublicKey = ...`: serialized public key input.
- `Ciphertext = ...`: expected encapsulation ciphertext.
- `Output = ...`: expected derived shared secret (32-byte hex output in these entries).
- Negative cases later use:
  - `# Public key not reduced`
  - `Result = TEST_PARSE_PUBLIC_KEY_ERROR`
  - Empty `Ciphertext` / `Output` fields (expected failure path, no success outputs).

**Dependencies and integration role**
- Consumed by OpenSSL’s EVP test recipe runner (`30-test_evp_data`) and its key-value test parser.
- Depends on ML-KEM-768 EVP/KEM implementation and strict decode/validation logic.
- Acts as regression coverage for:
  - deterministic encapsulation correctness,
  - FIPS version gating behavior,
  - malformed/non-reduced public key rejection.

**Risks / fragility observed in this chunk**
- Very high-volume hex payloads are easy to corrupt via truncation/editing.
- Parser is likely whitespace/field-order sensitive.
- The chunk ends mid-record (`EncodedPublicKey = ...` abruptly cut), so this view is incomplete by design.
- Negative tests rely on exact failure token `TEST_PARSE_PUBLIC_KEY_ERROR`; token mismatch would break expected results.

**Study notes**
- In this chunk, vectors progress through official cases (~54 onward) with full positive KAT tuples.
- Then transitions into repeated malformed-public-key cases expecting parse failure.
- Useful mental model: same schema supports both success vectors and expected-error vectors, distinguished by `Result` and empty output fields.
