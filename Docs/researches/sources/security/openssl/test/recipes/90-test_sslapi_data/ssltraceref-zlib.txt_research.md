# Research: sources/security/openssl/test/recipes/90-test_sslapi_data/ssltraceref-zlib.txt

Source group: `group-027201-39b681609cf0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/test/recipes/90-test_sslapi_data/dhparams.pem`

- **Purpose**: Test input for SSL API config loading of DH params in `test_load_dhfile()` (`sslapitest.c`), invoked by `90-test_sslapi.t` as the `dhfile` argument.
- **Important symbols/config**: Mixed PEM bundle containing `PKCS7`, `CERTIFICATE`, `DH PARAMETERS`, and `PRIVATE KEY` blocks. The key tested behavior is that `SSL_CONF_cmd(..., "DHParameters", dhfile)` succeeds.
- **Dependencies**: `ssl_conf.c:cmd_DHParameters()` uses `OSSL_DECODER_CTX_new_for_pkey(..., "DH", OSSL_KEYMGMT_SELECT_DOMAIN_PARAMETERS, ...)` and scans the file until it decodes DH domain params.
- **Integration role**: Verifies the config loader can extract DH params from a noisy multi-object PEM, not just a minimal one-object DH file.
- **Risks**:  
  - Sensitive-looking material (`PRIVATE KEY`) can trigger scanner/policy noise even though this is test data.  
  - Reordering/removing the DH block can break `test_load_dhfile`.  
  - Tight coupling to decoder behavior over mixed PEM streams.
- **Study notes**: This is a parser-robustness fixture; unlike `04-test_pem_read_depr_data/dhparams.pem` (minimal), this file is intentionally “messy”.

### FILE: `sources/security/openssl/test/recipes/90-test_sslapi_data/passwd.txt`

- **Purpose**: SRP verifier database used by SRP tests in `sslapitest` (`test_srp` cases that call `SRP_VBASE_init` with `srpvfile`).
- **Important symbols/config**: Single tab-separated `V` row with fields matching SRP vbase format: verifier, salt, username (`test`), group id (`8192`), and user info (`A test user`).
- **Dependencies**: Parsed by `SRP_VBASE_init()` (TXT_DB-based parser in `crypto/srp/srp_vfy.c`); consumed via `SSL_CTX_set_srp_username_callback` path in SRP handshake tests.
- **Integration role**: Provides deterministic SRP credentials so tests can validate both success and intentional failure (`badpass`) paths.
- **Risks**:  
  - Format is strict (column order/tab separation); minor edits can cause parse/init failures.  
  - SRP APIs here are legacy/deprecated areas, so long-term maintenance risk is higher.
- **Study notes**: This fixture is only for test auth flow; it is not tied to cert chain/DH fixtures.

### FILE: `sources/security/openssl/test/recipes/90-test_sslapi_data/ssltraceref-zlib.txt`

- **Purpose**: Golden reference trace for `SSL_trace()` comparison when zlib support is present.
- **Important symbols/config**: Includes wildcard placeholders `?` for nondeterministic values and explicitly includes `compress_certificate(27)` with `zlib (1)`.
- **Dependencies**: Selected in `sslapitest.c:test_ssl_trace()` and `quicapitest.c:test_ssl_trace()` when `OPENSSL_NO_ZLIB` is **not** defined; compared by `compare_with_reference_file()`.
- **Integration role**: Locks expected textual handshake trace for TLS 1.3 + PQ groups (e.g., `MLKEM512`) under zlib-enabled builds.
- **Risks**:  
  - Very brittle to formatting/name/order changes in `SSL_trace()`.  
  - Wildcards reduce brittleness but can mask subtle regressions in wildcarded fields.  
  - Build-flag/provider-gated coverage means this may be skipped in many environments.
- **Study notes**: Difference from non-zlib reference is primarily certificate-compression extension presence.

### FILE: `sources/security/openssl/test/recipes/90-test_sslapi_data/ssltraceref.txt`

- **Purpose**: Golden reference trace for `SSL_trace()` comparison in non-zlib builds.
- **Important symbols/config**: Same handshake skeleton as zlib variant (TLS 1.3, `TLS_AES_128_GCM_SHA256`, PQ/hybrid group list), but no `compress_certificate` extension block.
- **Dependencies**: Selected when `OPENSSL_NO_ZLIB` is defined; same comparator path (`compare_with_reference_file`) and same producer (`SSL_trace` callback to memory BIO).
- **Integration role**: Baseline expected trace output for environments without zlib certificate compression support.
- **Risks**:  
  - Same textual-golden fragility as zlib variant.  
  - Divergence risk if one reference file is updated without the other for shared handshake changes.
- **Study notes**: Keep `ssltraceref.txt` and `ssltraceref-zlib.txt` aligned except for compression-specific deltas to avoid accidental branch-specific drift.

