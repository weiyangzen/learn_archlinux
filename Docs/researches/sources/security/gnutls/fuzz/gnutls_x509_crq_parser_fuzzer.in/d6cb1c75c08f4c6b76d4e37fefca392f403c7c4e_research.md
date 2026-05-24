# Research: sources/security/gnutls/fuzz/gnutls_x509_crq_parser_fuzzer.in/d6cb1c75c08f4c6b76d4e37fefca392f403c7c4e

Source group: `group-026612-fb5264efa2b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_x509_crq_parser_fuzzer.in/00da5667fcf94c6753aff43d0e8cf7a2c0e28233`
- **Purpose**: Stress CSR parsing with extreme subject/SAN length (`super-very-...-long.com`) and normal RSA/SPKI framing.
- **Important symbols/config**: `pkcs-9-at-extensionRequest` attribute; long `CN`; SAN includes the same very long DNS name; includes BasicConstraints, KeyUsage, and EKU entries (visible `...7.3.8` and `...7.3.17` arcs).
- **Dependencies exercised**: ASN.1 DER length decoding, DN string handling, GeneralName/SAN decode, extension request parsing in GnuTLS/libtasn1.
- **Integration role**: Corpus seed for boundary conditions around long IA5/ASN.1 strings in CRQ parser fuzzing.
- **Risks**: Length arithmetic bugs, truncation/overflow, excessive allocation, and inconsistent validation between subject CN and SAN.
- **Study notes**: Good candidate for targeted mutations around SAN count and label length near limits.

### `sources/security/gnutls/fuzz/gnutls_x509_crq_parser_fuzzer.in/2ac00bb62cce4c5a85ba7d59d167e8cecbfb468d`
- **Purpose**: Baseline host-style CSR with challenge password and small extension set.
- **Important symbols/config**: Subject `CN=dhcp-2-127.brq.redhat.com`; visible `challengePassword` value `1234`; extensionRequest carries BasicConstraints and KeyUsage.
- **Dependencies exercised**: Attribute-set parsing (including non-extension PKCS#9 attrs), extension decoding, RSA public key parse.
- **Integration role**: “Mostly valid” seed that anchors parser behavior before malformed/extreme variants.
- **Risks**: Attribute ordering/dup handling, weak assumptions that only extensionRequest exists, string-type handling for challenge password.
- **Study notes**: Useful control specimen for differential parsing across versions.

### `sources/security/gnutls/fuzz/gnutls_x509_crq_parser_fuzzer.in/2e7defbf265715d2c2d5ea8bc464071ce19e667a`
- **Purpose**: Exercise mixed-validity attributes and extensions, including IDN/punycode SAN and unusual extension mix.
- **Important symbols/config**: Subject contains comma-bearing org text (`none to, mention`); `challengePassword=foo`; SAN includes `apa`, `foo`, and `xn--kxawhk.com`; EKU shows common server/client auth arcs; includes non-standard/private OID-looking extensions and explicit validity-style timestamps in requested extensions.
- **Dependencies exercised**: DN escaping/string parsing, SAN GeneralName decode, EKU/OID mapping, tolerance of unknown extensions.
- **Integration role**: Seed for semantic edge cases rather than only structural ASN.1 breakage.
- **Risks**: Incorrect acceptance/rejection of semantically inconsistent extension content, IDNA handling bugs, unknown OID criticality handling.
- **Study notes**: Verify how parser reports unknown requested extensions vs hard failures.

### `sources/security/gnutls/fuzz/gnutls_x509_crq_parser_fuzzer.in/9a926fe3e62b45ba45705ef482a04289a942804f`
- **Purpose**: Heavy extension/OID stress case with many unusual/private OID arcs and large octet-string payloads.
- **Important symbols/config**: Rich subject (`Cindy Lauper`, org/unit/location/country, UID-like field); extensionRequest includes many non-standard OIDs (`*3.*`, `*.7.*`-like arcs), repeated large extension bodies, plus standard BasicConstraints/KeyUsage/EKU presence.
- **Dependencies exercised**: OID parser, extension loop/iteration, unknown extension storage, large blob handling.
- **Integration role**: High-entropy corpus entry to drive parser through uncommon extension code paths.
- **Risks**: OID decode confusion, extension count/size amplification, parser state desync when unknown extensions appear in sequence.
- **Study notes**: Strong seed for mutation-based discovery in extension critical flag toggling and duplicate OID placement.

### `sources/security/gnutls/fuzz/gnutls_x509_crq_parser_fuzzer.in/b63e395f3b22408f4c03a9ef249afedb48b64609`
- **Purpose**: Multi-name SAN/email stress with broader subject attributes and additional PKIX extension types.
- **Important symbols/config**: Subject extends prior “Cindy Lauper” profile with extra RDNs (`Dr.`, `jackal`); SAN has multiple DNS names/emails and possibly malformed/odd GeneralName entry; EKU contains uncommon purpose (`...7.3.9`-like OCSP-signing arc); includes `id-pe` extension arc ending in `.24` (TLS feature family) with integer list.
- **Dependencies exercised**: GeneralNames parser, RFC822Name handling, EKU/PE extension decode.
- **Integration role**: Corpus seed for cross-extension interactions and SAN heterogeneity.
- **Risks**: Incorrect GeneralName tag handling, email/DNS validation mismatch, unsupported-yet-present extension behavior.
- **Study notes**: Inspect parser behavior when mixed SAN entry types include malformed elements.

### `sources/security/gnutls/fuzz/gnutls_x509_crq_parser_fuzzer.in/d1e497073008aa907e2c79e236234eff7a21e43e`
- **Purpose**: Minimal/degenerate CSR with empty subject and tiny extension payloads.
- **Important symbols/config**: Subject appears empty (`Name` length zero); extensionRequest includes BasicConstraints/KeyUsage and SAN carrying `foo`.
- **Dependencies exercised**: Empty-DN handling, minimal attributes set parsing, optional-field validation.
- **Integration role**: Edge-case seed for “structurally present but nearly empty” request content.
- **Risks**: Null/empty object assumptions, mandatory-field validation inconsistencies, edge-case crashes on zero-length sequences.
- **Study notes**: Good for regression checks around strict-vs-lenient empty-subject policy changes.

### `sources/security/gnutls/fuzz/gnutls_x509_crq_parser_fuzzer.in/d6cb1c75c08f4c6b76d4e37fefca392f403c7c4e`
- **Purpose**: Large RSA CSR with unusual DN strings and no requested attributes/extensions.
- **Important symbols/config**: Subject includes atypical values (`C=NN1`, long org name, CN “Nothern Nowhere Trust Anchor”); attributes set appears empty (`A0 00` pattern).
- **Dependencies exercised**: DN parser robustness with unusual but printable values, large key decode, handling of absent extensionRequest.
- **Integration role**: Seed for parser paths where only core CertificationRequest fields exist.
- **Risks**: Over-strict DN semantic validation causing parser divergence, assumptions that attributes/extensions must exist, large-key performance pressure.
- **Study notes**: Useful baseline for comparing behavior with and without extensionRequest attribute present.

