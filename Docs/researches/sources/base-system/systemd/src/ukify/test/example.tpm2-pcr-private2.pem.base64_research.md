# Research: sources/base-system/systemd/src/ukify/test/example.tpm2-pcr-private2.pem.base64

Source group: `group-008881-e8626fd41897`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/ukify/test/example.signing.crt.base64`
- **Purpose:** Test fixture containing a base64-encoded PEM X.509 certificate (`-----BEGIN CERTIFICATE-----`).
- **Important symbols/configuration:** Used as Secure Boot signing cert input in ukify tests.
- **Dependencies:** Consumed by Python test helper `unbase64()` and signing tests.
- **Integration role:** Enables end-to-end `sbsign`/`sbverify` validation without generating certs at runtime.
- **Risks:** Static cert material can expire/age; if test logic assumes validity windows, failures may appear on some setups.
- **Study notes:** Keep paired with matching private key fixture.

### `sources/base-system/systemd/src/ukify/test/example.signing.key.base64`
- **Purpose:** Test fixture with base64-encoded PEM private key (`-----BEGIN PRIVATE KEY-----`) for Secure Boot signing tests.
- **Important symbols/configuration:** Passed via `--secureboot-private-key`.
- **Dependencies:** Used together with `example.signing.crt.base64`.
- **Integration role:** Allows deterministic signing tests (`test_efi_signing_sbsign`, inspect path when signing enabled).
- **Risks:** Sensitive key material is in-repo (intended test-only); accidental reuse outside tests is a security hazard.
- **Study notes:** Verify fixture scope is strictly non-production.

### `sources/base-system/systemd/src/ukify/test/example.tpm2-pcr-private.pem.base64`
- **Purpose:** Base64-encoded PEM private key fixture for TPM2 PCR signature generation.
- **Important symbols/configuration:** Input to `--pcr-private-key`.
- **Dependencies:** PCR signing tests and public key counterpart.
- **Integration role:** Covers ukify PCR signing flow and `.pcrsig` section generation.
- **Risks:** Same private-key handling concern as above; algorithm/key-size assumptions can become stale.
- **Study notes:** One of two keypairs used to test multi-group PCR signing.

### `sources/base-system/systemd/src/ukify/test/example.tpm2-pcr-private2.pem.base64`
- **Purpose:** Second PCR private key fixture for multi-key/multi-phase-path scenarios.
- **Important symbols/configuration:** Used in `test_pcr_signing2` as additional signing identity.
- **Dependencies:** Paired with `example.tpm2-pcr-public2.pem.base64`.
- **Integration role:** Validates multiple PCR signature groups and phase-path mapping.
- **Risks:** Potential mismatch with paired public key would silently break specific test paths.
- **Study notes:** Essential for coverage beyond single-key PCR signing.

### `sources/base-system/systemd/src/ukify/test/example.tpm2-pcr-public.pem.base64`
- **Purpose:** Base64-encoded PEM public key fixture for PCR metadata embedding/verification.
- **Important symbols/configuration:** Used via `--pcrpkey` / `--pcr-public-key`.
- **Dependencies:** Complements `example.tpm2-pcr-private.pem.base64`.
- **Integration role:** Verified by extracting `.pcrpkey` section with `objcopy`.
- **Risks:** If regenerated inconsistently with private key, tests fail non-obviously.
- **Study notes:** Also used in `test_join_pcrsig` flow.

### `sources/base-system/systemd/src/ukify/test/example.tpm2-pcr-public2.pem.base64`
- **Purpose:** Second PCR public key fixture for multi-group PCR signing coverage.
- **Important symbols/configuration:** Used as active `.pcrpkey` in `test_pcr_signing2`.
- **Dependencies:** Paired with `example.tpm2-pcr-private2.pem.base64`.
- **Integration role:** Confirms final embedded PCR public key selection behavior under multiple key args.
- **Risks:** Ordering/override expectations are subtle; regressions can alter which key lands in output.
- **Study notes:** Important for understanding argument precedence in PCR key handling.

### `sources/base-system/systemd/src/ukify/test/meson.build`
- **Purpose:** Registers ukify pytest target in Meson when `want_ukify` and tests are enabled.
- **Important symbols/configuration:**  
  - `have_pytest_flakes` probes optional `pytest_flakes`.  
  - `args` starts with `-v`, adds `--flakes` if available.  
  - `EFI_ADDON` env is injected from `efi_addon` build artifact.
- **Dependencies:** Meson, Python3, pytest, optional pytest_flakes, `efi_addon` target.
- **Integration role:** Build-system entrypoint for `test-ukify` suite with timeout and dependency wiring.
- **Risks:** Environment-sensitive: absent addons/tools can push tests into skip/failure paths.
- **Study notes:** `suite : 'ukify'` makes this target easy to select in CI filtering.

### `sources/base-system/systemd/src/ukify/test/pytest.ini`
- **Purpose:** Minimal pytest config for this test subtree.
- **Important symbols/configuration:** `tmp_path_retention_policy = failed`.
- **Dependencies:** pytest runtime behavior.
- **Integration role:** Retains temp dirs only on failed tests for debugging while keeping successful runs clean.
- **Risks:** Limited global pytest tuning here; behavior mostly controlled in test code/CLI.
- **Study notes:** Useful when diagnosing artifact-dependent failures (EFI outputs, dumped sections).

### `sources/base-system/systemd/src/ukify/test/test_ukify.py`
- **Purpose:** Comprehensive functional/regression test suite for ukify CLI/library paths: argument parsing, config merging, UKI construction, signing, inspection, PCR signing, and key generation.
- **Important symbols/configuration:**  
  - Globals: `build_root`, `slow_tests` (`SYSTEMD_SLOW_TESTS`), `arg_tools`, optional stub autodetect.  
  - Helpers: `systemd_measure()`, `unbase64()`, `kernel_initrd` fixture.  
  - Test groups: parser/config (`test_parse_*`, `test_apply_config`, `test_config_priority`), build/sections (`test_basic_operation`, `test_sections`, `test_addon`), signing (`test_efi_signing_sbsign`, `test_efi_signing_pesign`), inspect flows, PCR (`test_pcr_signing*`, `test_join_pcrsig`), keygen (`test_key_cert_generation`).
- **Dependencies:** Python `pytest`, `pefile`, optional `PIL`, `cryptography`; external tools `objdump`, `objcopy`, `sbsign`, `sbverify`, `pesign`, `certutil`, `efikeygen`, `openssl`, `systemd-measure`; host kernel/initrd files.
- **Integration role:** Primary validation harness for `src/ukify/ukify.py` behavior and CLI contracts; asserts PE section presence/content and signing artifacts.
- **Risks:**  
  - High environment variance (tool availability, architecture, kernel path readability) causes many skips.  
  - Slow-path tests gated by env may reduce default coverage.  
  - Uses real key material fixtures; safe for tests but requires strict non-production handling discipline.
- **Study notes:** Strong source for ukify option precedence and expected section semantics; read alongside `ukify.py` to map each assertion to implementation logic.

