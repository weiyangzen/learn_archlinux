# Research: sources/security/gnupg/doc/ldap/gnupg-ldap-ad-schema.ldif

Source group: `group-026452-3f637757a912`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/doc/ldap/README.ldap`

- **Purpose**: Operator-facing guide for enabling LDAP-backed cert/key lookup in GnuPG via `dirmngr`, covering both OpenLDAP and Active Directory (AD), for S/MIME and OpenPGP.
- **Important symbols/config**:
  - `dirmngr` is the network boundary for GnuPG (CRL/OCSP/keyserver/update checks).
  - OpenPGP LDAP placement centers on `pgpCertID=...` entries under `ou=GnuPG Keys` (or `cn=GnuPG Keys` in AD).
  - `pgpVersion` semantics matter (`2` plus server-type token like `openldap`, `ntds`, `cnfpr`).
  - Key config knobs: `gpgsm.conf` `keyserver ...`, `dirmngr.conf` `keyserver ...`, `dirmngr_ldapservers.conf`, `gpg.conf` `auto-key-locate local,ntds,wkd`.
- **Dependencies**:
  - OpenLDAP stack (`slapd`, `ldap-utils`, SASL modules), LDIF tooling (`ldapadd`, `ldapmodify`, `ldapsearch`, `ldifde` on AD).
  - External schema/init files from `gnupg.org/misc/...`.
  - TLS/CA material for `ldaps`/STARTTLS scenarios.
- **Integration role**:
  - Canonical runbook tying schema files (`gnupg-ldap-schema*.ldif`, `gnupg-ldap-init*.ldif`) to concrete server bootstrap, ACL setup, and client-side GnuPG config.
- **Risks**:
  - AD schema changes are irreversible; production-first rollout is dangerous.
  - Cleartext secrets in config examples (`password=abc`) and command history risk.
  - ACL regex mistakes can over-grant write access.
  - DN/base mismatch (`dc=...`) breaks lookups silently.
  - Mail attribute encoding caveat (`mail`/`rfc822Mailbox` not UTF-8) can cause internationalized-address edge cases.
- **Study notes**:
  - This file defines operational intent and migration path: classic key-id search compatibility plus future fingerprint/subkey/mailbox attributes.
  - Good reference for query translation behavior from GnuPG user-id patterns to LDAP filters.

---

## `sources/security/gnupg/doc/ldap/gnupg-ldap-ad-init.ldif`

- **Purpose**: Minimal AD bootstrap data after schema extension; creates the key container and discovery metadata object.
- **Important symbols/config**:
  - Creates `cn=GnuPG Keys,DC=EXAMPLEDC` as storage container.
  - Creates `cn=PGPServerInfo,DC=EXAMPLEDC` with `objectClass: pgpServerInfo`.
  - `pgpBaseKeySpaceDN` points clients to key subtree.
  - `pgpVersion: 2 ntds` advertises schema level and AD flavor.
- **Dependencies**:
  - Requires `pgpServerInfo` class and related attributes from `gnupg-ldap-ad-schema.ldif`.
  - Placeholder `DC=EXAMPLEDC` must be replaced using `ldifde -c` mapping.
- **Integration role**:
  - Connects abstract AD schema definitions to actual directory nodes GnuPG clients can discover/use.
- **Risks**:
  - Wrong naming-context replacement leads to objects in wrong location or import failure.
  - Missing permissions on these nodes can prevent client discovery.
- **Study notes**:
  - Equivalent to OpenLDAP init LDIF, but reduced and AD-oriented (`cn=` container model, `ntds` marker).

---

## `sources/security/gnupg/doc/ldap/gnupg-ldap-ad-schema.ldif`

- **Purpose**: AD schema extension for OpenPGP LDAP keyserver support, including legacy-compatible PGP attributes plus GnuPG extensions.
- **Important symbols/config**:
  - Adds attributeSchema entries: core (`pgpKey`, `pgpCertID`, `pgpUserID`, `pgpRevoked`, etc.) and extensions (`gpgFingerprint`, `gpgSubFingerprint`, `gpgMailbox`).
  - Adds classSchema entries:
    - `pgpServerInfo` (discovery object with `pgpBaseKeySpaceDN`).
    - `pgpKeyInfo` (actual key object; MUST `pgpCertID`, `pgpKey`; MAY extended metadata).
  - Uses explicit OIDs and `schemaIDGUID` sequence; includes `schemaUpdateNow` cache sync steps.
- **Dependencies**:
  - Imported via `ldifde` against AD schema naming context.
  - Paired with `gnupg-ldap-ad-init.ldif` to create runtime objects.
  - Consumed by GnuPG/dirmngr LDAP keyserver logic.
- **Integration role**:
  - Defines AD-side contract that lets GnuPG query/store OpenPGP material in AD/LDS while preserving compatibility with older PGP schema expectations.
- **Risks**:
  - Schema extension is non-revertible in AD; malformed import is high impact.
  - `pgpKeyID` kept for compatibility may tempt short-key-ID usage (collision-prone).
  - GUID/OID hygiene is critical; accidental reuse can corrupt schema evolution.
- **Study notes**:
  - Design intentionally keeps backward compatibility while introducing stronger lookup primitives (fingerprint/mailbox/subfingerprints).

---

## `sources/security/gnupg/doc/ldap/gnupg-ldap-init.ldif`

- **Purpose**: OpenLDAP-side initialization entries that instantiate schema usage for a domain.
- **Important symbols/config**:
  - Creates `cn=PGPServerInfo,...` with `pgpBaseKeySpaceDN`, `pgpSoftware: GnuPG`, `pgpVersion: 2 cnfpr`.
  - Creates `ou=GnuPG Keys` and `ou=GnuPG Users`.
  - Embedded comment defines `pgpVersion` token semantics and compatibility flags (`ntds`, `openldap`, `cnfpr`).
- **Dependencies**:
  - Requires prior import of `gnupg-ldap-schema.ldif`.
  - Requires domain DN substitution from example values.
- **Integration role**:
  - Bridges schema to concrete DIT layout and feature signaling that clients use to determine lookup/entry conventions.
- **Risks**:
  - Incorrect `dc=` edits or inconsistent base DN across files causes broken key publishing/discovery.
  - `pgpVersion` mislabeling can drive clients to wrong DN conventions (`pgpCertID=...` vs `cn=fingerprint` style).
- **Study notes**:
  - `cnfpr` token is a key migration hint for newer client behavior and should be tracked in interoperability testing.

---

## `sources/security/gnupg/doc/ldap/gnupg-ldap-schema.ldif`

- **Purpose**: OpenLDAP schema definition (`olcSchemaConfig`) for OpenPGP keyserver objects/attributes with GnuPG extensions.
- **Important symbols/config**:
  - Schema DN: `cn={1000}gnupg-keyserver,cn=schema,cn=config` (high index to avoid collisions).
  - Attribute types map nearly 1:1 with AD variant: `pgp*` core plus `gpgFingerprint`, `gpgSubFingerprint`, `gpgMailbox`.
  - Object classes:
    - `pgpServerInfo` for server capability/discovery.
    - `pgpKeyInfo` for stored keyblocks and metadata.
  - Matching rules (`caseIgnoreMatch`, substr/order) encode expected search behavior.
- **Dependencies**:
  - Loaded into `cn=config` via `ldapadd` with EXTERNAL auth.
  - Requires init entries from `gnupg-ldap-init.ldif` for usable tree objects.
  - Queried by dirmngr/GnuPG LDAP keyserver codepaths.
- **Integration role**:
  - Core OpenLDAP data model contract enabling LDAP-backed OpenPGP publication and retrieval.
- **Risks**:
  - Legacy fields (`pgpKeyID`) preserve compatibility but can reintroduce unsafe short-ID workflows.
  - Schema load order/index assumptions can break automation if scripts hardcode `{N}` values elsewhere.
  - UTF-8 mailbox extension exists, but ecosystem may still depend on legacy mail semantics.
- **Study notes**:
  - OpenLDAP and AD schemas are intentionally parallel; cross-reading both clarifies portability and version signaling expectations.

