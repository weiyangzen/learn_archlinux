# Research: sources/security/openssl/test/recipes/30-test_evp_data/evpkdf_tls13_kdf.txt

Source group: `group-027165-82687d9d16ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/recipes/30-test_evp_data/evpkdf_tls13_kdf.txt`
- **Purpose:** End-to-end TLS 1.3 key schedule validation for `TLS13-KDF` using ACVP-derived vectors, plus policy/error-path checks.
- **Important symbols/config:** `KDF = TLS13-KDF`; `Ctrl.mode` (`EXTRACT_ONLY`, `EXPAND_ONLY`); `Ctrl.digest` (`SHA2-256`, `SHA2-384`); `Ctrl.prefix` (`"tls13 "` as hex); `Ctrl.label`/`Ctrl.data`/`Ctrl.salt`; `Availablein`, `FIPSversion`; `Unapproved`, `Ctrl.digest-check`, `Ctrl.key-check`; expected `Result`/`Reason`.
- **Dependencies:** EVP KDF TLS1.3 implementation, HKDF extract/expand behavior, provider policy layer (default vs FIPS), EVP test recipe parser.
- **Integration role:** Regression guard for TLS secret-derivation correctness and FIPS behavior drift (including version-split expectations before/after FIPS 3.4.0).
- **Risks:** Very large chained vectors are brittle; failures are hard to localize; exact error code/reason assertions can break on policy wording changes.
- **Study notes:** If failures appear, first isolate whether they’re functional (wrong `Output`) or policy (`KDF_CTRL_ERROR`/`KDF_DERIVE_ERROR`/`Reason`) and check `FIPSversion` gate branch.

### `sources/security/openssl/test/recipes/30-test_evp_data/evpkdf_x942.txt`
- **Purpose:** Validate ANSI X9.42 KDF behavior (`X942KDF`, `X942KDF-ASN1`) against RFC3565 examples, generated option coverage, ACVP vectors, and negative cases.
- **Important symbols/config:** `Ctrl.cekalg` OIDs (`id-aes128-wrap`, `id-aes256-wrap`); `Ctrl.hexsecret`/`Ctrl.hexkey`; `Ctrl.hexukm`; `Ctrl.hexpartyu-info`, `Ctrl.hexpartyv-info`, `Ctrl.hexsupp-pubinfo`, `Ctrl.hexsupp-privinfo`; `Ctrl.use-keybits`; `Ctrl.hexacvp-info`; FIPS-gated `Result`/`Reason`.
- **Dependencies:** X9.42 OtherInfo/ASN.1 construction path, OID-to-keylen mapping, provider FIPS policy checks (digest/XOF/key length).
- **Integration role:** Ensures interoperable KEK derivation for CMS-style flows and catches regressions in option encoding semantics.
- **Risks:** Subtle parameter-combination behavior (`acvp-info` with `ukm`, `use-keybits`) is easy to regress; expected errors changed across FIPS 3.4.0 boundaries.
- **Study notes:** Verify whether failures are from KDF core math vs OtherInfo encoding choices, especially when `use-keybits` or party/supp info fields differ.

### `sources/security/openssl/test/recipes/30-test_evp_data/evpkdf_x942_des.txt`
- **Purpose:** Validate X9.42 ASN.1 KDF with 3DES CMS wrap algorithm vectors (RFC2631 + ACVP-style) in non-FIPS/default context.
- **Important symbols/config:** `Availablein = default`; `KDF = X942KDF-ASN1`; `Ctrl.cekalg = id-smime-alg-CMS3DESwrap`; `Ctrl.use-keybits`; `Ctrl.hexacvp-info`.
- **Dependencies:** Default provider algorithm availability for 3DES wrap OID and ASN.1 KDF path.
- **Integration role:** Keeps legacy/compatibility derivation path covered separately from modern AES-focused vectors.
- **Risks:** Build/provider configs that disable legacy algorithms can cause environmental failures; file has only positive vectors, so policy regressions may go unnoticed here.
- **Study notes:** Treat this as compatibility coverage; cross-check with broader X9.42 tests when diagnosing provider-selection issues.

### `sources/security/openssl/test/recipes/30-test_evp_data/evpkdf_x963.txt`
- **Purpose:** Validate ANSI X9.63 KDF outputs across SHA families using NIST vectors, plus FIPS policy checks and info-concatenation behavior.
- **Important symbols/config:** `KDF = X963KDF` (plus one `X942KDF-CONCAT` case); `Ctrl.hexsecret`; repeated `Ctrl.hexinfo` entries (concat test); digests `SHA1/224/256/384/512`; XOF negative (`SHAKE-256`); `Unapproved`, `Ctrl.digest-check`, `Ctrl.key-check`; key-length policy checks.
- **Dependencies:** X9.63 concat-KDF implementation, digest dispatch, FIPS indicator framework, parser support for repeated controls.
- **Integration role:** Core regression set for deterministic KDF outputs and FIPS conformance signaling (reject vs unapproved-report modes).
- **Risks:** Mixed KDF family stanza in same file can confuse maintenance; long outputs increase copy/edit error risk; FIPS policy expectations are version-sensitive.
- **Study notes:** For failures in repeated `Ctrl.hexinfo` tests, confirm info concatenation order and parser accumulation behavior before suspecting digest math.

