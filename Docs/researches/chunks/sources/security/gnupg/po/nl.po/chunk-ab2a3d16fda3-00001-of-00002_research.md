## CHUNK Notes — `sources/security/gnupg/po/nl.po` (chunk `ab2a3d16fda3-00001-of-00002`)

### Purpose
This chunk is the Dutch (`nl`) gettext catalog for GnuPG-family tools. It localizes user-facing CLI output, prompts, warnings, and errors across multiple binaries (`gpg`, `gpg-agent`, `gpgsm`, `scdaemon`, `dirmngr`, helpers).

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version`, `PO-Revision-Date`, `Language: nl`, `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `charset=UTF-8`, generated/edited via Poedit.
- Gettext structures used heavily:
  - `msgid` / `msgstr`, `msgid_plural` with `msgstr[0]/[1]`
  - Flags: `#, c-format`, `#, fuzzy`
- Special token conventions that must remain structurally exact:
  - Placeholders: `%s`, `%d`, `%u`, `%lu`, `%zu`, `%F`, `%c`
  - Escapes in protocol/UI strings: `%%0A`, `%0A`, `%%25`
  - Context-like prefixes used by pinentry/audit: `|pinentry-label|`, `|pinentry-tt|`, `|audit-log-result|`
  - Build-time substitution tokens: `@GPG@`, `@GPG_AGENT@`, `@DIRMNGR@`, `@GNUPG@`
  - Accelerator markers with underscores (`_OK`, `_Cancel`).

### Dependencies
- GNU gettext runtime and PO/MO compilation pipeline.
- GnuPG subsystems expecting exact format signatures:
  - pinentry integration,
  - agent/card/smartcard flows,
  - trustdb/TOFU logic,
  - keyserver/dirmngr/CRL/OCSP messaging.
- UI behavior depends on preserved control sequences and placeholders, not just literal text.

### Integration role
This file is a cross-cutting localization asset: one PO file supplies Dutch strings for many modules and security-sensitive interaction points (passphrase prompts, trust decisions, revocation, key deletion, certificate validation).

### Risks
- `fuzzy` entries may be stale or semantically wrong.
- Format-specifier drift can cause runtime format errors or misleading output.
- Security prompt mistranslation can alter user decisions (delete/revoke/trust/sign).
- Accelerator/shortcut collisions or broken `|...|` prefixed labels can degrade pinentry UX.
- Inconsistent handling of `%0A`/`%%0A` and newline semantics can break multi-line prompts.
- Some entries appear untranslated or awkward, increasing inconsistency risk.

### Study notes
- Prioritize review of:
  - `#, fuzzy` entries,
  - all `c-format` strings (placeholder parity),
  - destructive-action prompts (`delete`, `revoke`, `factory reset`),
  - trust/verification language (`trusted`, `bad signature`, `forgery`),
  - pinentry label/tooltip strings with control prefixes.
- Run gettext validation (`msgfmt --check-format`) and UI spot checks in Dutch locale for pinentry and key-management flows.
