## `sources/security/gnupg/po/sv.po` (chunk 1/2)

### Purpose
Swedish gettext catalog for GnuPG user-facing strings across multiple components (not just one binary), including CLI messages, pinentry prompts, smartcard flows, key management, trust/TOFU, OCSP/CRL, and daemon diagnostics.

### Important symbols and configuration
- PO header defines locale behavior and tooling:
  - `Language: sv`, `charset=utf-8`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `PO-Revision-Date: 2026-01-10`
  - `X-Generator: Poedit 3.8`
- Format-sensitive entries:
  - `#, c-format` with `%s/%d/%u/%lu/%zu/...`
  - `msgid_plural` + `msgstr[0]/msgstr[1]`
- Special protocol/UI markers that must be preserved:
  - `|pinentry-label|...`, `|pinentry-tt|...`, `|audit-log-result|...`
  - escaped newlines and pinentry line breaks (`%%0A`)
  - alignment/control markers (`\x1f`-related strings)
  - template tokens (`@GPG@`, `@GPG_AGENT@`, `@DIRMNGR@`, `@EMAIL@`)
- Keyboard accelerator semantics are encoded with `_` in pinentry labels.

### Dependencies and coupling
- Coupled to GNU gettext/libintl behavior and PO tooling (`msgfmt`, Poedit).
- Strings are consumed by many GnuPG programs: `gpg`, `gpg-agent`, `scdaemon`, `dirmngr`, `gpgsm`, `gpg-connect-agent`, `kbxutil`, etc.
- Pinentry-specific strings depend on pinentry parser conventions (prefix tags, accelerator handling, `%%0A` rendering).

### Integration role
This file is a localization boundary between core crypto/daemon code and Swedish UX. It directly affects operator decisions in high-risk paths (deletion/revocation prompts, trust decisions, passphrase handling, cert validation warnings).

### Risks observed in this chunk
- One clearly untranslated entry:  
  - `msgid "update even unchanged keys"` has empty `msgstr ""`.
- At least one `#, fuzzy` entry indicates uncertain/stale translation mapping (needs review before release quality).
- High breakage risk if placeholders or escape patterns are altered (`c-format`, `%%0A`, `@...@`, `|...|` prefixes, `_` accelerators).
- Large number of security-critical prompts increases impact of wording ambiguity/inconsistency.

### Study notes for continuation/review
- Run strict PO validation (`msgfmt --check --check-format`) on full file.
- Audit all `fuzzy` and empty translations before shipping.
- Verify accelerator usability/collisions in pinentry button labels.
- In chunk 2, continue checking for truncated/incomplete entries and format-token parity.
