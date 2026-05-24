## `sources/security/gnupg/po/it.po` (chunk 1/2)

### Purpose
Italian gettext catalog for GnuPG user-facing strings. This chunk covers a very large cross-module surface: `pinentry`, `gpg-agent`, `gpg`, key management/edit flows, import/export, trust/TOFU, smartcard (`scdaemon`), X.509/CRL/OCSP (`dirmngr`/`gpgsm`), and assorted CLI usage/help/error text.

### Important symbols and configuration
- PO header metadata:
  - `Project-Id-Version: GNU gnupg 2.3.0`
  - `Language: it_IT`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `PO-Revision-Date: 2021-04-15`
- Format-sensitive entries:
  - `#, c-format` strings with `%s`, `%d`, `%u`, `%lu`, `%zu`, etc.
  - Pinentry line-break encoding via `%%0A`.
  - Context/prefix markers that must remain exact before separator, e.g. `|pinentry-label|`, `|pinentry-tt|`, `|audit-log-result|`.
- Translation state markers:
  - `#, fuzzy` entries indicate potentially stale/incorrect translations.
  - Some `msgstr ""` entries are untranslated in this chunk.

### Dependencies
- GNU gettext runtime/build tooling (`msgfmt`, PO loader behavior).
- GnuPG components consuming these msgids:
  - `gpg`, `gpg-agent`, `gpgsm`, `scdaemon`, `dirmngr`, `pinentry`, helper tools (`kbxutil`, `gpg-connect-agent`, etc.).
- UI behavior depends on exact format token preservation and special pinentry conventions.

### Integration role
This file is a centralized localization layer for operational and security-critical UX across the GnuPG stack. It directly affects:
- Interactive prompts (PIN/passphrase, trust/revocation confirmations).
- Error diagnostics and warnings.
- Command help/usage discoverability.
- Compliance/security messaging (algorithm deprecation, trust model, certificate validity).

### Risks observed in this chunk
- Placeholder integrity risk: mistranslated strings tied to `c-format` can break runtime formatting or produce misleading text.
- Semantic drift risk from `fuzzy` entries, especially where old msgids were reused for new meanings.
- Untranslated/partially translated strings cause mixed-language UX in sensitive flows.
- Prefix corruption risk: some entries appear to alter required technical prefixes (e.g. audit-log marker variants), which may break parsing or display conventions.
- Security-UX risk: mistranslations in trust/revocation/deletion prompts may cause wrong user decisions.

### Study notes
- Validate with gettext checks (`msgfmt --check-format`) and review all `fuzzy`/empty `msgstr`.
- Prioritize manual review of:
  - Pinentry prompts and confirmation dialogs.
  - Revocation/deletion/trust prompts.
  - Crypto/compliance warnings.
- In chunk 2, continue consistency checks for terminology (`chiave`, `sottochiave`, `firma`, `revoca`, `attendibilità`) and placeholder fidelity across the remaining file tail.
