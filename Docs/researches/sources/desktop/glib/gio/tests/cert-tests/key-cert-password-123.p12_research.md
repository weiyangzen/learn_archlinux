# Research: sources/desktop/glib/gio/tests/cert-tests/key-cert-password-123.p12

Source group: `group-009802-54a0d2747db4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/gio/tests/cert-tests/cert-crlf.pem`
- **Purpose:** Certificate fixture using CRLF line endings to test newline-tolerant PEM parsing.
- **Important symbols/configuration:** One `BEGIN/END CERTIFICATE` block; content matches `cert1.pem` (same serial/subject), but encoded with `\r\n`.
- **Dependencies:** Consumed by `g_tls_certificate_new_from_files()` in `tls-certificate.c` (`from_files_crlf`).
- **Integration role:** Verifies GLib TLS parsing preserves/accepts CRLF PEM data and returns expected `certificate-pem`.
- **Risks:** Line-ending normalization bugs can break Windows-generated PEM handling.
- **Study notes:** This is a format-compatibility fixture, not a distinct identity certificate.

## `sources/desktop/glib/gio/tests/cert-tests/cert-key.pem`
- **Purpose:** Combined PEM fixture in `certificate -> private key` order.
- **Important symbols/configuration:** Contains one certificate plus one PKCS#1 RSA private key.
- **Dependencies:** Used by `g_tls_certificate_new_from_pem()` in `pem_parser`.
- **Integration role:** Confirms parser accepts combined bundles when cert appears before key.
- **Risks:** Order-sensitive parsers could fail or mis-assign properties.
- **Study notes:** Paired logically with `key-cert.pem` (same material, reversed order).

## `sources/desktop/glib/gio/tests/cert-tests/cert-list.pem`
- **Purpose:** Multi-certificate chain fixture with extra non-PEM garbage and trailing private key.
- **Important symbols/configuration:** Three cert blocks (`cert1`, `cert2`, `cert3`), text garbage markers (`>>>> Garbage to be ignore <<<<`), and one RSA key.
- **Dependencies:** Used by `pem_parser_handles_chain` and `list_from_file`.
- **Integration role:** Tests chain construction (`issuer` links), list extraction (3 certs), key association only with first cert, and garbage tolerance.
- **Risks:** Parser strictness differences could reject noisy real-world bundles; weak garbage-skipping could hide malformed input.
- **Study notes:** Critical fixture for robustness against mixed-content certificate files.

## `sources/desktop/glib/gio/tests/cert-tests/cert1.pem`
- **Purpose:** Baseline single-certificate fixture.
- **Important symbols/configuration:** One X.509 cert (serial `8C9B014C50F00963`), legacy validity window (2011–2012).
- **Dependencies:** Core reference loaded into `ref.cert_pems[0]`; used across most success and failure tests.
- **Integration role:** Canonical cert for PEM parse, file-based parse, PKCS#1/PKCS#8 key pairing, and non-NUL-terminated buffer test.
- **Risks:** Expired dates can confuse readers, but tests validate parsing/identity, not trust-time validity.
- **Study notes:** Treat as the primary “expected certificate-pem” comparator.

## `sources/desktop/glib/gio/tests/cert-tests/cert2.pem`
- **Purpose:** Second certificate in chain and negative-input fixture for missing key.
- **Important symbols/configuration:** One cert (serial `953B7E2F7B0E24BD`), same subject/public key family as `cert1` but different serial/signature.
- **Dependencies:** Loaded into `ref.cert_pems[1]`; used in `cert-list.pem` and `from_files` failure path.
- **Integration role:** Ensures list ordering and detects that a cert file is not acceptable as private key input.
- **Risks:** Similar subject to `cert1` may obscure that it is intentionally distinct.
- **Study notes:** Used as “wrong type in key slot” testcase.

## `sources/desktop/glib/gio/tests/cert-tests/cert3.pem`
- **Purpose:** Third certificate fixture for chain/list completeness.
- **Important symbols/configuration:** One cert (serial `FD9F2EEC69E6270C`).
- **Dependencies:** Loaded into `ref.cert_pems[2]`; used via `cert-list.pem`.
- **Integration role:** Validates 3-deep chain/list traversal and terminal issuer behavior.
- **Risks:** If reordered accidentally, chain/list assertions fail.
- **Study notes:** Mainly for ordered multi-cert parsing coverage.

## `sources/desktop/glib/gio/tests/cert-tests/key-cert-password-123.p12`
- **Purpose:** PKCS#12 container fixture with password `"123"`.
- **Important symbols/configuration:** Binary P12; OpenSSL reports MAC and encrypted safe contents (legacy PBE profile).
- **Dependencies:** Used by `g_tls_certificate_new_from_file_with_password()` and `g_tls_certificate_new_from_file()` in `from_pkcs12_file`.
- **Integration role:** Coverage for PKCS#12 entry points in GLib API.
- **Risks:** In this test backend, expected result is `G_IO_ERROR_NOT_SUPPORTED`; can be mistaken for parse failure.
- **Study notes:** Real semantic validation is deferred to backend-specific tests (not this fixture set).

## `sources/desktop/glib/gio/tests/cert-tests/key-cert.pem`
- **Purpose:** Combined PEM fixture in `private key -> certificate` order.
- **Important symbols/configuration:** One RSA private key followed by one certificate.
- **Dependencies:** Used in `pem_parser`, `from_file`, and a `from_files` “dual-use combined file” path.
- **Integration role:** Confirms order-independent extraction and that combined files work in both API variants.
- **Risks:** Parsers that assume certificate-first ordering may regress.
- **Study notes:** Complementary to `cert-key.pem`; both should yield identical parsed properties.

## `sources/desktop/glib/gio/tests/cert-tests/key-crlf.pem`
- **Purpose:** CRLF-encoded RSA key fixture for newline compatibility.
- **Important symbols/configuration:** PKCS#1 RSA key with `\r\n` line endings.
- **Dependencies:** Paired with `cert-crlf.pem` in `from_files_crlf`.
- **Integration role:** Validates key parsing behavior with Windows-style text.
- **Risks:** Hidden line-ending conversion in tooling can silently alter fixture intent.
- **Study notes:** Functionally same key as `key.pem`, different transport formatting.

## `sources/desktop/glib/gio/tests/cert-tests/key.pem`
- **Purpose:** Baseline unencrypted PKCS#1 RSA private key fixture.
- **Important symbols/configuration:** `BEGIN/END RSA PRIVATE KEY`.
- **Dependencies:** Loaded into `ref.key_pem`; used in `from_files`, `pem_parser` negative (key-only), and reference comparisons.
- **Integration role:** Primary valid private key input for cert/key pairing tests.
- **Risks:** Contains test private key material; safe for tests but should never be reused operationally.
- **Study notes:** Canonical private-key comparator for PKCS#1 path.

## `sources/desktop/glib/gio/tests/cert-tests/key8.pem`
- **Purpose:** Unencrypted PKCS#8 private key variant of the same RSA key.
- **Important symbols/configuration:** `BEGIN/END PRIVATE KEY` (PKCS#8 wrapper).
- **Dependencies:** Loaded into `ref.key8_pem`; used in `from_files_pkcs8`.
- **Integration role:** Ensures GLib accepts PKCS#8 (not only PKCS#1).
- **Risks:** Backend support gaps for PKCS#8 can cause cross-platform behavior differences.
- **Study notes:** Confirms format-flexible key import.

## `sources/desktop/glib/gio/tests/cert-tests/key8enc.pem`
- **Purpose:** Encrypted PKCS#8 key fixture for negative parsing coverage.
- **Important symbols/configuration:** `BEGIN/END ENCRYPTED PRIVATE KEY`; requires passphrase.
- **Dependencies:** Used in `from_files_pkcs8enc`.
- **Integration role:** Verifies `g_tls_certificate_new_from_files()` returns `G_TLS_ERROR_BAD_CERTIFICATE` for encrypted key in this path.
- **Risks:** Could be misread as unsupported algorithm rather than “encrypted key not accepted here.”
- **Study notes:** Explicitly tests failure semantics, not decryption workflow.

## `sources/desktop/glib/gio/tests/cert-tests/key_missing-footer.pem`
- **Purpose:** Malformed key fixture missing PEM end marker.
- **Important symbols/configuration:** Has `BEGIN RSA PRIVATE KEY` but no matching `END`.
- **Dependencies:** Used in `from_files` negative case.
- **Integration role:** Confirms parser rejects truncated/incomplete PEM framing.
- **Risks:** Some lenient parsers might accept partial data; this test guards against that.
- **Study notes:** Structural corruption fixture (footer omission).

## `sources/desktop/glib/gio/tests/cert-tests/key_missing-header.pem`
- **Purpose:** Malformed key fixture missing PEM begin marker.
- **Important symbols/configuration:** Base64 body plus `END RSA PRIVATE KEY`, no `BEGIN`.
- **Dependencies:** Used in `from_files` negative case.
- **Integration role:** Confirms parser rejects orphaned PEM footer/body.
- **Risks:** Header/footer mismatch handling is a common parser hardening edge case.
- **Study notes:** Structural corruption fixture (header omission).

## `sources/desktop/glib/gio/tests/cert-tests/nothing.pem`
- **Purpose:** Empty-file fixture.
- **Important symbols/configuration:** Zero-byte file.
- **Dependencies:** Used in `g_tls_certificate_list_new_from_file()` test (`list_from_file`).
- **Integration role:** Asserts empty list is valid and not treated as an error.
- **Risks:** Implementations that conflate “no certs” with parse failure would regress here.
- **Study notes:** Defines API contract for empty certificate bundle inputs.

