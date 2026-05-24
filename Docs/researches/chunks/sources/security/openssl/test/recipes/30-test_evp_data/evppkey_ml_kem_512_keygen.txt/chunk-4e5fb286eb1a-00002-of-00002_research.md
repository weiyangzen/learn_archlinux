## Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_512_keygen.txt` (chunk 2/2)

- **Purpose**
  - This chunk is deterministic KAT data for `ML-KEM-512` key generation in OpenSSL EVP tests.
  - It provides many official vectors (shown here mainly vectors **51–99**, with the chunk start containing the tail of a prior vector).

- **Important Symbols / Structure**
  - Repeating record format:
    - `# Official test vector N, seed: "..."`
    - `FIPSversion = >=3.5.0`
    - `KeyGen = ML-KEM-512`
    - `Ctrl = hexseed:<...>`
    - `CtrlOut = hexpub:<...>`
    - `CtrlOut = hexpriv:<...>`
  - `Ctrl` is the deterministic input seed; `CtrlOut` values are expected byte-exact outputs for public/private key encodings.

- **Configuration Signals**
  - `FIPSversion = >=3.5.0` gates these vectors to FIPS-capable builds at/after that version.
  - Algorithm is fixed to `ML-KEM-512` throughout this chunk (no mixed parameter sets here).

- **Dependencies**
  - Consumed by OpenSSL test harness for EVP data-driven tests (`evp_test`-style recipe input).
  - Depends on ML-KEM implementation and key serialization behavior being stable and deterministic under seeded keygen.
  - Depends on provider/FIPS wiring honoring `FIPSversion` and algorithm name parsing.

- **Integration Role**
  - Acts as regression and conformance coverage for seeded ML-KEM keygen outputs.
  - Ensures OpenSSL output bytes match official vectors exactly, protecting against subtle algorithm/encoding drift.

- **Risks / Fragility**
  - Extremely sensitive to single-byte edits or line corruption; any accidental character change invalidates a vector.
  - Large blob-like content is hard to review manually and easy to damage in merges/reformats.
  - Version gating can silently reduce coverage on older environments if not noticed.
  - Because this is chunked, record boundaries at the chunk edges are partial; edits should be validated against the full file.

- **Study Notes**
  - Treat this file as immutable test data, not logic.
  - Best verification approach is automated: run the OpenSSL recipe and compare exact `hexpub`/`hexpriv` matches.
  - If updating vectors, preserve field order and naming exactly (`Ctrl`, `CtrlOut`, `hexseed`, `hexpub`, `hexpriv`) to avoid parser/test breakage.
