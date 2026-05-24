## Chunk Notes: `evppkey_ml_dsa_keygen.txt` (tail section)

- **Purpose**
  - This chunk is test-vector data for OpenSSL EVP PKEY keygen tests, specifically deterministic ML-DSA key generation cases.
  - It validates that a fixed seed (`Ctrl = hexseed:...`) produces exact expected public/private outputs (`CtrlOut = hexpub:...`, `CtrlOut = hexpriv:...`).

- **Key structure/symbols in this chunk**
  - `FIPSversion = >=3.5.0`: version gate; these cases are only active for that FIPS-capable version range.
  - `KeyGen = ML-DSA-87`: algorithm/parameter set under test.
  - `KeyName = tcId68` through at least `tcId75`: individual test case IDs.
  - `Ctrl = hexseed:...`: deterministic input seed for keygen.
  - `CtrlOut = hexpub:...` and `CtrlOut = hexpriv:...`: expected exact outputs.
  - The leading unlabeled hex block at the top appears to be continuation data from the prior test case (consistent with this being a partial chunk).

- **Dependencies**
  - OpenSSL EVP test-data parser (the `evp_data` recipe format).
  - ML-DSA keygen implementation in the loaded provider(s), including FIPS behavior for supported versions.
  - Test harness that matches generated keys byte-for-byte against these vectors.

- **Integration role**
  - Acts as KAT/regression coverage for ML-DSA-87 keygen in OpenSSL’s security test suite.
  - Helps detect behavioral drift across provider changes, serialization changes, or algorithm implementation bugs.

- **Risks / maintenance concerns**
  - Extremely large hex blobs are fragile: small formatting/edit mistakes can invalidate vectors.
  - High review difficulty due to long opaque data; regressions may look like “blob diffs” with low readability.
  - Because this is deterministic vector data, any implementation-side encoding or ordering change can cause broad test failures.

- **Study notes**
  - Treat this file as authoritative fixture data, not logic.
  - For debugging failures, compare seed + algorithm tuple first, then isolate whether mismatch is in pubkey derivation, private key packing, or output encoding.
  - Keep line wrapping/formatting stable; parser expectations are strict in these recipe files.
