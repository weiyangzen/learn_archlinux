# Research: sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/more-certificates/blacklisted-turktrust-e-islem.kktcmerkezbankasi.org.pem

Source group: `group-016395-b3bfa7c52ab2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `aspiriniks.ca.crt`
- **Purpose:** Baseline self-signed cert fixture for generic parse/load behavior in `qsslcertificate` tests.
- **Important symbols/config:** RSA key, `sha1WithRSAEncryption`, same issuer/subject (self-signed), 2008–2009 validity, CN `aspiriniks.troll.no`.
- **Dependencies / integration role:** Consumed by Qt TLS backends via `QSslCertificate` parsing paths; useful for subject/issuer/date extraction checks.
- **Risks / study notes:** Legacy SHA-1 and expired validity are intentional test traits; do not treat as trust material.

### `badguy-nul-cn.crt`
- **Purpose:** Negative fixture for NUL-byte hostname confusion in **CN**.
- **Important symbols/config:** Subject CN encoded as `www.bank.com\0.badguy.com`; leaf cert (`CA:FALSE`), RSA-2048, SHA-1 signature.
- **Dependencies / integration role:** Exercises hostname validation and string handling in CN fallback logic when SAN is absent/ignored.
- **Risks / study notes:** Classic embedded-NUL attack case; parser must not truncate at NUL and mis-accept `www.bank.com`.

### `badguy-nul-san.crt`
- **Purpose:** Negative fixture for embedded NUL behavior in **SAN** handling.
- **Important symbols/config:** Subject CN `www.badguy.com`; SAN sequence contains `www.bank.com\0www.badguy.com`-style payload encoding.
- **Dependencies / integration role:** Drives SAN-first hostname matching behavior in `QSslCertificate`/TLS backend interop paths.
- **Risks / study notes:** Regression-sensitive because some libraries historically truncated SAN DNS names at NUL.

### `blacklisted-anssi-tresor.pem`
- **Purpose:** Real-world blacklist fixture (ANSSI/Trésor-related cert) for explicit distrust logic.
- **Important symbols/config:** Short-lived 2013–2014 cert, CA-related constraints present, SHA-1 era chain material.
- **Dependencies / integration role:** Used by certificate blacklist tests (`isBlacklisted`-style behavior) rather than chain validation success.
- **Risks / study notes:** Represents policy distrust, not syntax failure; test intent is “parseable but must be rejected by blacklist policy.”

### `blacklisted-google.com-diginotar.pem`
- **Purpose:** Canonical DigiNotar mis-issuance blacklist test cert.
- **Important symbols/config:** Subject `*.google.com`, issuer DigiNotar Public CA 2025, 2011 issuance window.
- **Dependencies / integration role:** Validates hardcoded distrust handling for notorious compromised CA incidents.
- **Risks / study notes:** Critical historical security regression target; acceptance would indicate severe blacklist/policy failure.

### `blacklisted-nic-india-2007.pem`
- **Purpose:** Blacklist fixture for NIC India CA (2007 lineage).
- **Important symbols/config:** Issuer chain rooted in `CCA India 2007`, CA certificate profile markers.
- **Dependencies / integration role:** Used in policy-level reject tests across TLS backends.
- **Risks / study notes:** Distinguish from generic expiry/algorithm failures; expected failure reason is blacklist policy.

### `blacklisted-nic-india-2011.pem`
- **Purpose:** Blacklist fixture for NIC India CA (2011 lineage).
- **Important symbols/config:** Issuer `CCA India 2011`, CA constraints and revocation/AIA metadata.
- **Dependencies / integration role:** Complements 2007/2014 fixtures to ensure serial/issuer-specific blacklist coverage.
- **Risks / study notes:** Helps catch partial blacklist table bugs where only one vintage is blocked.

### `blacklisted-nic-india-2014.pem`
- **Purpose:** Blacklist fixture for NIC India CA (2014 lineage).
- **Important symbols/config:** Issuer `CCA India 2014`, long validity window to 2024.
- **Dependencies / integration role:** Ensures blacklist logic is not tied to one generation of NIC India certs.
- **Risks / study notes:** Good for testing blacklist matching robustness across similar subject names.

### `blacklisted-turktrust-e-islem.kktcmerkezbankasi.org.pem`
- **Purpose:** TURKTRUST-related blacklist fixture for known mis-issuance ecosystem.
- **Important symbols/config:** Domain `e-islem.kktcmerkezbankasi.org`, issuer from TURKTRUST server cert hierarchy.
- **Dependencies / integration role:** Policy reject case in blacklist tests.
- **Risks / study notes:** Real incident material; parsing should succeed while trust decision must fail.

### `blacklisted-turktrust-ego.gov.tr.pem`
- **Purpose:** TURKTRUST wildcard-style blacklist fixture.
- **Important symbols/config:** Subject includes `*.EGO.GOV.TR`; issuer chain from TURKTRUST SSL service cert path.
- **Dependencies / integration role:** Tests blacklist behavior for wildcard-domain certs.
- **Risks / study notes:** Useful to verify blacklist does not miss due to wildcard subject differences.

### `blacklisted1.pem`
- **Purpose:** Synthetic blacklist fixture set item.
- **Important symbols/config:** CN `mail.google.com`, self-issued-looking test CA fields (`Internet Widgits Pty Ltd`), SHA-1/RSA-1024.
- **Dependencies / integration role:** Likely mapped by fingerprint/serial in test blacklist tables.
- **Risks / study notes:** Not a real trust anchor; acceptance/rejection expectation depends on explicit test vector mapping.

### `blacklisted2.pem`
- **Purpose:** Synthetic blacklist fixture set item.
- **Important symbols/config:** CN `www.google.com`, test issuer profile similar to `blacklisted1.pem`.
- **Dependencies / integration role:** Expands blacklist vector coverage with distinct cert bytes.
- **Risks / study notes:** Same nominal issuer pattern prevents overfitting to one exact fingerprint.

### `blacklisted3.pem`
- **Purpose:** Synthetic blacklist fixture set item.
- **Important symbols/config:** CN `login.yahoo.com`, RSA-1024, self-issued test profile.
- **Dependencies / integration role:** Additional vector for blacklist matching in data-driven tests.
- **Risks / study notes:** Ensures blacklist code handles multiple CN domains uniformly.

### `blacklisted4.pem`
- **Purpose:** Synthetic blacklist fixture set item.
- **Important symbols/config:** Another `login.yahoo.com` variant with different serial/key/signature bytes.
- **Dependencies / integration role:** Prevents single-cert hardcoding mistakes in blacklist checks.
- **Risks / study notes:** Important for matching by fingerprint/serial, not just subject string.

### `blacklisted5.pem`
- **Purpose:** Synthetic blacklist fixture set item.
- **Important symbols/config:** `login.yahoo.com` again, distinct key material/serial.
- **Dependencies / integration role:** Strengthens regression coverage for multi-entry blacklist logic.
- **Risks / study notes:** Helps reveal dedup or lookup-collision bugs.

### `blacklisted6.pem`
- **Purpose:** Synthetic blacklist fixture set item.
- **Important symbols/config:** CN `login.skype.com`, same test issuer style.
- **Dependencies / integration role:** Cross-domain variant in blacklist tests.
- **Risks / study notes:** Confirms logic is cert-identity driven, not domain allow/deny heuristics.

### `blacklisted7.pem`
- **Purpose:** Synthetic blacklist fixture set item.
- **Important symbols/config:** CN `addons.mozilla.org`.
- **Dependencies / integration role:** Another independent vector for blacklist table/path validation.
- **Risks / study notes:** Broadens domain diversity for blacklist regression cases.

### `blacklisted8.pem`
- **Purpose:** Synthetic blacklist fixture set item.
- **Important symbols/config:** CN `login.live.com`.
- **Dependencies / integration role:** Used with sibling fixtures to test repeated blacklist checks.
- **Risks / study notes:** Useful for catching order-dependent bugs in blacklist iteration.

### `blacklisted9.pem`
- **Purpose:** Synthetic blacklist fixture set item.
- **Important symbols/config:** CN `global trustee`.
- **Dependencies / integration role:** Likely final vector in bundled blacklist sample set.
- **Risks / study notes:** Non-hostname-like CN helps ensure parser/policy code does not assume FQDN format.

### `broken-pubkey-cert.pem`
- **Purpose:** Malformed cert fixture for broken public key decoding.
- **Important symbols/config:** EC cert where SubjectPublicKey bytes are intentionally invalid (`////...` pattern).
- **Dependencies / integration role:** Exercises ASN.1/SPKI parse failure paths in `QSslCertificate`.
- **Risks / study notes:** Should fail gracefully without crash/UB; high-value parser hardening case.

### `cert-cn.pem`
- **Purpose:** Positive fixture emphasizing **CN present** in subject DN.
- **Important symbols/config:** Long-lived RSA cert, subject includes `CN=YOUR name`.
- **Dependencies / integration role:** Used for subjectInfo/CN extraction tests.
- **Risks / study notes:** Not suitable for trust semantics; primarily metadata parsing fixture.

### `cert-large-expiration-date.pem`
- **Purpose:** Date-handling fixture with far-future `Not After` (2051).
- **Important symbols/config:** Validity `2010 -> 2051`, RSA-1024, self-issued CA-like constraints.
- **Dependencies / integration role:** Tests `QDateTime` conversion and overflow-safe certificate date parsing.
- **Risks / study notes:** Prevents Y2038-like or backend-formatting edge regressions.

### `cert-large-expiration-date.txt.1.1.1`
- **Purpose:** Reference decode output for the same cert under OpenSSL 1.1.1 formatting.
- **Important symbols/config:** Shows `RSA Public-Key` label style and AKI text with `keyid:` prefix.
- **Dependencies / integration role:** Golden text fixture for version-specific parser/output comparison tests.
- **Risks / study notes:** Formatting is tool-version dependent; tests must avoid brittle assumptions across OpenSSL versions.

### `cert-large-expiration-date.txt.3.0.5`
- **Purpose:** Reference decode output for OpenSSL 3.0.5 formatting of same cert.
- **Important symbols/config:** Uses `Public-Key` wording and different AKI presentation; explicit `Signature Value` block.
- **Dependencies / integration role:** Companion baseline to ensure Qt tests tolerate OpenSSL output drift.
- **Risks / study notes:** Highlights why textual fixture comparisons need per-version baselines.

### `cert-large-serial-number.pem`
- **Purpose:** Serial-number edge-case fixture.
- **Important symbols/config:** Large multi-byte serial (`01 02 03 ... ff` style encoded sequence), RSA/SHA-1 cert.
- **Dependencies / integration role:** Tests bigint serial parsing/stringification in `QSslCertificate`.
- **Risks / study notes:** Important for leading-byte/sign handling bugs in ASN.1 INTEGER decoding.

### `cert-noname.pem`
- **Purpose:** Subject-field variation fixture with **no CN**, but email in subject DN.
- **Important symbols/config:** Subject contains country/state/city/emailAddress; CN absent.
- **Dependencies / integration role:** Exercises fallback behavior in `subjectInfo()` and hostname-related accessor logic.
- **Risks / study notes:** CN-absent certs should not accidentally inherit wrong field as common name.

### `cert-on.pem`
- **Purpose:** Subject-field variation fixture emphasizing **O (Organization Name)**.
- **Important symbols/config:** Subject includes O and location fields, no explicit CN.
- **Dependencies / integration role:** Used to validate extraction of organization attributes from DN.
- **Risks / study notes:** Ensures DN parser maps O correctly and does not over-assume CN existence.

### `cert-oun.pem`
- **Purpose:** Subject-field variation fixture emphasizing **OU (Organizational Unit Name)**.
- **Important symbols/config:** Subject includes `OU=Foundations`, no CN.
- **Dependencies / integration role:** Validates OU extraction and DN attribute ordering behavior.
- **Risks / study notes:** Useful for checking multi-attribute DN parsing consistency.

### `malformed-begin-end-dates.pem`
- **Purpose:** Corruption fixture targeting malformed validity date parsing.
- **Important symbols/config:** Non-standard date encodings (`...,000Z`, `...+...`-style anomalies) and visibly corrupted extension payload text.
- **Dependencies / integration role:** Negative-path test for robust ASN.1 time decoding and malformed extension handling.
- **Risks / study notes:** Should be rejected or parsed defensively; must never crash on malformed-but-PEM-looking input.

### `malformed-just-begin-no-newline.pem`
- **Purpose:** Minimal malformed PEM fixture (header only).
- **Important symbols/config:** Contains only `-----BEGIN CERTIFICATE-----` with no body/footer.
- **Dependencies / integration role:** Tests PEM reader behavior on truncated input.
- **Risks / study notes:** Expected parse failure; good for EOF and incomplete-buffer safety.

### `malformed-just-begin.pem`
- **Purpose:** Same malformed-header-only scenario with trailing space/newline variant.
- **Important symbols/config:** Header line plus trailing whitespace.
- **Dependencies / integration role:** Exercises whitespace-tolerant but correctness-preserving PEM parsing.
- **Risks / study notes:** Parser should not accept empty-body certs just because whitespace is present.

### `natwest-banking.pem`
- **Purpose:** Real EV server certificate fixture (NatWest banking domain).
- **Important symbols/config:** EV-related policy/AIA/OCSP extensions, issuer VeriSign EV chain, historical validity window.
- **Dependencies / integration role:** Positive parse fixture for rich extension sets and long DN fields.
- **Risks / study notes:** Expired in real time; still valuable for metadata parsing coverage.

### `no-ending-newline.pem`
- **Purpose:** PEM formatting tolerance fixture (no terminal newline).
- **Important symbols/config:** Full cert material with final line ending omitted.
- **Dependencies / integration role:** Tests file-loader robustness for common text-file edge condition.
- **Risks / study notes:** Should parse identically to newline-terminated variant.

### `test-cn-two-cns-cert.pem`
- **Purpose:** Multi-CN subject fixture plus embedded OpenSSL text dump.
- **Important symbols/config:** Subject has two CNs (`www.example.com`, `www2.example.com`); includes OCSP AIA extension.
- **Dependencies / integration role:** Exercises DN parsing when attribute appears multiple times and selection/order semantics.
- **Risks / study notes:** Different libraries may return first/last/all CN values; tests should assert intended Qt behavior explicitly.

### `test-cn-with-drink-cert.pem`
- **Purpose:** Unusual DN attribute fixture with custom `favouriteDrink`.
- **Important symbols/config:** Subject string includes CN, emailAddress, and custom attribute OID rendered as `favouriteDrink=tequila`.
- **Dependencies / integration role:** Validates non-standard attribute preservation/parsing in subjectInfo APIs.
- **Risks / study notes:** Ensures unknown OIDs do not break DN parsing or get silently mis-mapped.

### `trailing-whitespace.pem`
- **Purpose:** PEM formatting tolerance fixture with trailing spaces on boundary/data lines.
- **Important symbols/config:** Same cert body as whitespace variants, but explicit trailing whitespace around markers.
- **Dependencies / integration role:** Verifies parser trims acceptable whitespace while decoding base64 safely.
- **Risks / study notes:** Guards against regressions where strict line parsing rejects otherwise valid PEM content.

