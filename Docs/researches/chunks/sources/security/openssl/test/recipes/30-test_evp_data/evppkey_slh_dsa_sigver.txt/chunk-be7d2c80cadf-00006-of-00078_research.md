### `evppkey_slh_dsa_sigver.txt` (chunk `00006/00078`)

**Purpose**
- This chunk is part of OpenSSL EVP test-vector data for **SLH-DSA signature verification** (`SLH-DSA-SHA2-192f`).
- It focuses on **negative verification cases**: signatures that must be rejected (`Result = VERIFY_ERROR`).

**Important symbols / configuration seen**
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable builds.
- `Verify-Message-Public = SLH-DSA-SHA2-192f:<key-alias>`: verification operation and key reference.
- `PublicKeyRaw = <alias>:SLH-DSA-SHA2-192f:<hex>`: inline raw public key definition.
- `Input = <hex>` and `Output = <hex>`: message/signature payload fields used by the EVP data harness.
- `Ctrl` controls:
  - `hextest-entropy:<hex>`
  - `message-encoding:1`
  - `hexcontext-string:<hex>`
- Case comments include:
  - `# invalid signature - too large` (seen multiple times)
  - `# modified signature - SIGHT`

**Chunk-local content notes**
- Contains large binary/hex blobs and at least key aliases `SLH_DSA_SHA2_192f_38`, `_39`, `_40`.
- All visible cases in this chunk expect `VERIFY_ERROR`.
- Chunk begins in the middle of a huge hex block, so the first visible data likely continues a prior test record.

**Dependencies / integration role**
- Consumed by OpenSSL’s EVP vector test framework (recipe `30-test_evp_data`).
- Exercises provider-side SLH-DSA verification parameter handling (message encoding, test entropy/context knobs) and failure-path correctness.

**Risks**
- High brittleness/readability cost due to very large hex literals.
- Easy to introduce formatting/field-order errors when editing by hand.
- Version-gated behavior (`FIPSversion`) can cause silent coverage gaps on older/non-FIPS runs.

**Study notes**
- Treat each record as a strict schema-driven test stanza (`PublicKeyRaw` → `Verify-Message-Public` → `Input/Output` → `Ctrl` → `Result`).
- For this file, review failures by category (oversized signature, component mutation) rather than by blob contents.
- If extending coverage, preserve exact control fields and expected error outcome semantics.
