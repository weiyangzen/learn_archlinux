# Research: sources/security/openssl/test/recipes/90-test_store_data/rsa-key-2432.pem

Source group: `group-027203-fcfb8303312e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/recipes/90-test_store_data/dsaparam.pem`

- **Purpose:** Test fixture containing PEM-encoded DSA domain parameters (`-----BEGIN DSA PARAMETERS-----`), used to generate a DSA private key during `90-test_store.t` setup.
- **Important symbols/config:** Referenced by `data_file("dsaparam.pem")` in `init()`; consumed by `openssl gendsa ... data_file("dsaparam.pem")` (`90-test_store.t`, around lines 300-304).
- **Dependencies:** Only exercised when DSA is enabled (`$use_dsa = !disabled("dsa")`).
- **Integration role:** Seeds creation of `dsa-key-pkcs1.pem` and downstream generated DSA artifacts that are later loaded through `openssl storeutl`.
- **Risks:** If DSA is disabled in build config, this path is skipped and DSA loader coverage is reduced; if file is malformed, `init()` fails early.
- **Study notes:** Static parameters keep test determinism; this is not production key material, only a reproducible test input.

## FILE: `sources/security/openssl/test/recipes/90-test_store_data/rsa-key-2432.pem`

- **Purpose:** PKCS#8 PEM private key fixture (`BEGIN PRIVATE KEY`) used as the RSA source key for store-related conversion/load tests.
- **Important symbols/config:** Referenced by `data_file("rsa-key-2432.pem")`; parsed by `openssl pkey -in ... -out rsa-key-pkcs1.pem` in `init()` (`90-test_store.t`, lines ~290-294).
- **Dependencies:** Requires default provider key decode path; subsequent conversions may require legacy/MD5/DES depending on which generated outputs are enabled.
- **Integration role:** Root input for many generated RSA files (`pkcs1`, encrypted PKCS#1, PKCS#8, PBES variants, PKCS#12), which are then validated via `storeutl`.
- **Risks:** Non-standard 2432-bit size is useful for parser robustness but can expose assumptions in tools expecting common key sizes.
- **Study notes:** `openssl pkey -text` reports this as an RSA 2432-bit, 2-prime key; fixture is intentionally static for repeatable conversion graphs.

## FILE: `sources/security/openssl/test/recipes/90-test_store_data/testrsa.msb`

- **Purpose:** Binary MSBLOB-style RSA key fixture (starts with `RSA2` marker in bytes), used to test direct loading of Microsoft key blob formats.
- **Important symbols/config:** Added to `@data_files` unconditionally; exercised in loop `foreach (@data_files)` via `openssl storeutl -noout -passin pass:password <file>` (`90-test_store.t`, lines ~176-183).
- **Dependencies:** Store/decoder stack for MSBLOB (`decode_msblob2key.c` exists in provider encode/decode implementation); default+legacy provider args are used in method matrix.
- **Integration role:** Verifies `storeutl` accepts legacy binary key containers by relative and absolute path, not just PEM/DER.
- **Risks:** Binary fixtures are opaque in review; accidental corruption is harder to detect than text PEM fixtures.
- **Study notes:** Even if unencrypted, tests still pass `-passin` uniformly for fixture families.

## FILE: `sources/security/openssl/test/recipes/90-test_store_data/testrsa.pvk`

- **Purpose:** Binary PVK RSA private-key fixture for Windows PVK ingestion tests.
- **Important symbols/config:** Conditionally appended to `@data_files` unless any of `legacy`, `rc4`, or `pvkkdf` is disabled (`90-test_store.t`, lines ~37-39); loaded with `storeutl -passin pass:password`.
- **Dependencies:** PVK decode path plus required crypto/KDF support (`rc4`, `pvkkdf`, legacy provider); provider-side PVK decoder implementation is present (`decode_pvk2key.c`).
- **Integration role:** Extends store loader coverage to encrypted/legacy PVK containers and provider gating behavior.
- **Risks:** Feature-flag sensitivity is high; build-time disables silently skip this coverage branch.
- **Study notes:** This fixture is the key reason the test recipe carries explicit skip logic around legacy/RC4/PVKKDF availability.

