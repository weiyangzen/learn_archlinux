# Research: sources/security/openssl/test/recipes/90-test_sysdefault_data/sysdefault-ignore.cnf

Source group: `group-027204-28ddbb2c0775`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/recipes/90-test_sysdefault_data/sysdefault-bad.cnf`
- **Purpose**: Negative test fixture for OpenSSL “system default SSL config” loading. It is designed to surface config-parse/validation failure.
- **Important symbols/config**
  - `config_diagnostics = 1`: enables strict diagnostics (errors are not silently ignored).
  - `openssl_conf = default_conf` + `[default_conf]`: activates config-driven module init.
  - `ssl_conf = ssl_sect` and `system_default = ssl_default_sect`: routes SSL defaults through `ssl_default_sect`.
  - `SignatureAlgorithms = RSA+SHA256:nonex`: includes invalid/unknown `nonex` token without optional marker.
  - `MinProtocol/MaxProtocol = TLSv1.2`: constrains protocol to TLS 1.2.
  - `oid_section` with `new-sig-oid`: also exercises OID section parsing.
- **Dependencies**: OpenSSL CONF loader, SSL config command parsing (`SignatureAlgorithms`, protocol bounds), test recipe harness `90-test_sysdefault`.
- **Integration role**: Expected to fail (or trigger diagnostic failure path) when system-default SSL config is applied.
- **Risks**: Behavior can shift if parser tolerance or algorithm-name handling changes across OpenSSL versions/providers.
- **Study notes**: Compare directly with `sysdefault.cnf` (`?nonex`) to see optional-token semantics.

### `sources/security/openssl/test/recipes/90-test_sysdefault_data/sysdefault-ignore.cnf`
- **Purpose**: Test fixture for “ignore config errors” mode when diagnostics are not enabled.
- **Important symbols/config**
  - `config_diagnostics` is intentionally unset/commented.
  - Same `openssl_conf`/`ssl_conf`/`system_default` wiring as other fixtures.
  - `SignatureAlgorithms = RSA+SHA256:nonex` and `Ciphersuites = INVALID_CIPHERSUITE`: introduces invalid SSL settings.
  - `MinProtocol/MaxProtocol = TLSv1.2`.
- **Dependencies**: Same CONF + SSL config parsing paths, plus ciphersuite parsing path.
- **Integration role**: Validates that invalid SSL directives can be tolerated/ignored under non-diagnostic config mode.
- **Risks**: Silent ignore behavior can mask real misconfiguration in production-like setups; test relies on subtle global error-handling policy.
- **Study notes**: Key contrast vs `sysdefault-bad.cnf` is just diagnostics mode; contrast vs `sysdefault.cnf` adds invalid `Ciphersuites`.

### `sources/security/openssl/test/recipes/90-test_sysdefault_data/sysdefault.cnf`
- **Purpose**: Baseline/lenient fixture for system-default SSL config with optional invalid signature token.
- **Important symbols/config**
  - `config_diagnostics = 1` keeps strict diagnostics active.
  - `SignatureAlgorithms = RSA+SHA256:?nonex`: `?` marks `nonex` as optional, so unknown value should not hard-fail.
  - Standard `openssl_conf` → `default_conf` → `ssl_conf` → `system_default` chain.
  - TLS pinned to `TLSv1.2`.
- **Dependencies**: CONF module, SSL signature algorithm parser supporting optional-item syntax (`?`).
- **Integration role**: Control case showing strict diagnostics can still pass when invalid algorithm entries are explicitly optional.
- **Risks**: If optional-token grammar changes, this fixture’s expected outcome may flip.
- **Study notes**: This file is the semantic midpoint between hard-fail (`sysdefault-bad.cnf`) and ignore-errors mode (`sysdefault-ignore.cnf`).

