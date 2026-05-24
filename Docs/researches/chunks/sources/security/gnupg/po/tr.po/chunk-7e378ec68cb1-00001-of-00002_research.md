## `sources/security/gnupg/po/tr.po` (chunk 1/2) — Research Notes

### Purpose
Turkish gettext catalog for GnuPG ecosystem messages (CLI, agent daemons, pinentry UI, smartcard, keyserver, certificate/OCSP/CRL flows).  
This chunk is a broad localization surface for user-facing security prompts and diagnostics.

### Important Symbols / Configuration
- PO header metadata:
  - `Project-Id-Version: gnupg 2.4.0`
  - `PO-Revision-Date: 2025-02-12`
  - `Language: tr`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Format-sensitive constructs:
  - `#, c-format`, `msgid_plural`, `msgstr[0/1]`
  - placeholders: `%s`, `%d`, `%u`, `%lu`, `%zu`, `%0A`, `%%0A`
  - tokenized labels: `|pinentry-label|...`, `|pinentry-tt|...`, `|audit-log-result|...`
  - build/runtime substitutions: `@GPG@`, `@GPG_AGENT@`, `@DIRMNGR@`, `@EMAIL@`
- Includes both interactive prompts and policy/command help text; many strings are security-critical confirmations.

### Dependencies
- GNU gettext toolchain (`msgfmt`, runtime gettext loaders).
- GnuPG components inferred from msgids:
  - `gpg`, `gpg-agent`, `pinentry`, `scdaemon`, `dirmngr`, `gpgsm`, `gpg-connect-agent`, `kbxutil`, `dirmngr-client`.
- Relies on exact format-string compatibility with C callsites.

### Integration Role
Acts as the Turkish locale binding for virtually all major GnuPG workflows:
- key generation/import/export/revocation
- trust and TOFU decisions
- smartcard/PIN/PUK interactions
- encryption/decryption/signature verification
- cert validation (CRL/OCSP/X.509)
- daemon/network diagnostics

### Risks Observed in This Chunk
- Multiple `#, fuzzy` entries indicate unresolved/possibly stale translations.
- Placeholder integrity issues appear in some strings (example pattern anomalies like `%A` vs `%0A`, bracket/punctuation inconsistencies).
- Some semantic mismatches are visible (e.g., “good signature” translated as “kötü imza” in one plural entry).
- Some `msgstr` appear empty or possibly malformed in this partial view.
- Chunk ends with a stray `m`, suggesting truncation or potential syntax corruption (needs full-file validation).

### Study Notes / Next Checks
- Run strict PO validation on full file:
  - `msgfmt --check --check-format sources/security/gnupg/po/tr.po`
- Audit all `fuzzy` entries and all strings with `%` placeholders.
- Compare high-risk security prompts (delete/revoke/trust/TOFU decisions) against English originals for semantic accuracy.
- Confirm second chunk for continuity and whether this chunk-end truncation is just chunk boundary vs real file defect.
