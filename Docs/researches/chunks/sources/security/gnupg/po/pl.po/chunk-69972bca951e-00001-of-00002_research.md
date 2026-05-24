## `sources/security/gnupg/po/pl.po` (Chunk 1/2) — Research Notes

### Purpose
Polish gettext catalog for GnuPG components. This chunk contains user-facing strings for:
- `gpg`, `gpg-agent`, `gpgsm`, `dirmngr`, `scdaemon`, `pinentry`, and related tools
- CLI help/usage text, diagnostics, prompts, trust/cert workflows, and crypto-policy warnings

### Important Symbols / Configuration
- PO metadata:
  - `Project-Id-Version: gnupg-2.4.4`
  - `PO-Revision-Date: 2024-03-07`
  - `Language: pl`
  - Polish plural rule: `nplurals=3; plural=...`
- High-risk formatting tokens heavily used:
  - `c-format` placeholders: `%s`, `%d`, `%u`, `%lu`, `%zu`, etc.
  - Pinentry linebreak encoding: `%%0A` / `%0A`
  - Context prefixes that must remain literal: `|pinentry-label|`, `|pinentry-tt|`, `|audit-log-result|`
  - Macro placeholders: `@GPG@`, `@GPG_AGENT@`, `@DIRMNGR@`, `@GNUPG@`, `<@EMAIL@>`
- Workflow markers:
  - `#, fuzzy` appears on some entries (translation may be stale/needs review)
  - Some `msgstr` are empty in this chunk (fallback likely to source English)

### Dependencies
- GNU gettext PO/MO toolchain (`msgfmt`, runtime locale loading)
- Call-site formatting correctness in C code (`printf`-style)
- Pinentry protocol conventions (`%%0A`, button labels, accelerator underscores)

### Integration Role
This file is a localization boundary for security-sensitive UX:
- Passphrase/PIN prompts, smartcard/PIV flows, trust decisions, revocation actions
- Compliance and algorithm warnings (including newer “quantum-resistant” messaging)
- Certificate/OCSP/CRL status reporting and keyserver interaction messages

### Risks
- Placeholder mismatch can break runtime formatting or mislead users in critical flows.
- Incorrect handling of Pinentry escapes/label prefixes can break dialogs.
- `fuzzy` or empty translations can create mixed-language UX in high-stakes prompts.
- Terminology drift can weaken security comprehension (trust/revocation/compliance wording).

### Study Notes
- This is a cross-module mega-catalog, not a single-feature translation file.
- For auditing, prioritize:
  1. `c-format` parity checks
  2. `fuzzy` entries
  3. Empty `msgstr`
  4. Security-decision prompts and warnings (trust, revocation, deletion, passphrase policy).
