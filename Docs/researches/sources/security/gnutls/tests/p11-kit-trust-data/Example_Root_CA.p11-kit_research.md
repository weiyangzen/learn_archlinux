# Research: sources/security/gnutls/tests/p11-kit-trust-data/Example_Root_CA.p11-kit

Source group: `group-026728-37c635131f3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnutls/tests/p11-kit-trust-data/Example_Root_CA.p11-kit`

**Purpose**
- Defines a `p11-kit-object-v1` trust object for an X.509 extension associated with the Example Root CA key.
- Encodes a CA restriction policy for `example.com` and `corp.example.com`.

**Important symbols/config**
- `class: x-certificate-extension`
- `object-id: 2.5.29.30` (Name Constraints extension OID)
- `label`: human-readable intent of the restriction.
- `value`: percent-encoded DER payload containing permitted DNS subtree constraints.
- Embedded `PUBLIC KEY` block: binds this extension object to the certificate/key identity.

**Dependencies**
- Parsed by p11-kit trust tooling/loader in GnuTLS test flows.
- Cryptographically tied to the corresponding CA certificate public key (see PEM fixture).

**Integration role**
- Acts as sidecar trust metadata, not a standalone certificate.
- Used in tests that verify trust-anchor constraints enforcement (domain-limited issuance behavior).

**Risks**
- Any key rotation in the PEM without updating this public key breaks linkage.
- Percent-encoded DER is hard to review manually and easy to corrupt.
- Fixture semantics depend on correct OID and DER structure; subtle parse errors may silently alter test meaning.

**Study notes**
- Good example of how p11-kit models extension objects separately from cert blobs.
- Demonstrates name constraints at trust-store metadata layer rather than only inside the certificate.

---

## FILE: `sources/security/gnutls/tests/p11-kit-trust-data/Example_Root_CA.pem`

**Purpose**
- Provides the Example Root CA certificate fixture used by trust-data tests.

**Important symbols/config**
- Self-issued/root-style identity: subject CN appears as `Example CA` (issuer matches same CA identity).
- Very long validity window (`2017-05-10` to `9999-12-31`) for stable test behavior.
- Includes CA-related X.509 extensions (Basic Constraints, Key Usage, Subject Key Identifier visible from extension OIDs in the PEM payload).

**Dependencies**
- Consumed by GnuTLS/p11-kit test harnesses as trust anchor material.
- Public key matches the one embedded in `Example_Root_CA.p11-kit` extension object.

**Integration role**
- Base certificate fixture; the `.p11-kit` file augments it with additional trust constraints.
- Together, they model a constrained root CA trust scenario.

**Risks**
- Long-lived synthetic cert is test-friendly but not production-representative.
- If extension expectations in tests change, this static fixture can become misleading.
- Any mismatch between cert key and `.p11-kit` key breaks extension attachment logic.

**Study notes**
- Useful paired-fixture pattern: certificate in PEM + trust policy in `.p11-kit`.
- Helps isolate trust-store policy behavior from certificate-encoding changes.

