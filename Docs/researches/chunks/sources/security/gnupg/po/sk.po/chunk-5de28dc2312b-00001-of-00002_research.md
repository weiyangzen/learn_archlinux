## CHUNK: `sources/security/gnupg/po/sk.po` (bytes 0–262144)

### Purpose
This chunk is a Slovak GNU gettext `.po` catalog for GnuPG, covering UI/CLI strings across many components (not just `gpg`, but also `gpg-agent`, `pinentry`, `scdaemon`, `dirmngr`, `gpgsm`, and related tools). It localizes prompts, errors, warnings, and help text.

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: gnupg 1.2.5`
  - `PO-Revision-Date: 2004-07-20`
  - `Language: sk`
- Core PO constructs used heavily:
  - `msgid` / `msgstr`
  - flags like `#, fuzzy`, `#, c-format`
  - plural entries (`msgid_plural`, `msgstr[n]`)
  - obsolete translations marked with `#~`
- Special translation tokens that must be preserved:
  - pinentry prefixes like `|pinentry-label|...`, `|pinentry-tt|...`
  - escaped format/newline sequences like `%%0A`, `%s`, `%d`, `%u`, `%lu`
  - accelerator markers (`_`) for button hotkeys

### Dependencies
- GNU gettext toolchain (`msgfmt`, runtime locale loading).
- Runtime consumers inside GnuPG ecosystem:
  - `gpg`, `gpg-agent`, `pinentry`, `scdaemon`, `dirmngr`, `gpgsm`, `gpgconf`, etc.
- Correct C-format placeholder handling is required by calling code (`c-format` entries).

### Integration role
- Compiled to binary message catalog (`.mo`) for Slovak locale.
- Affects:
  - security-sensitive confirmations (delete/revoke/trust/passphrase prompts),
  - diagnostics for crypto operations,
  - smartcard/TPM/SSH/X.509 workflows,
  - command help/usage text.

### Risks
- Translation age is very old (2004 metadata) versus much newer message surface.
- Large number of `fuzzy` and empty `msgstr` entries means mixed Slovak/English UX at runtime.
- Placeholder/escape mistakes (`%` tokens, `%%0A`) can break rendering or produce wrong runtime output.
- Potential pluralization quality risk: Slovak plural handling should be checked carefully against catalog/header/plural entries.
- Security UX risk: mistranslated trust/revocation/deletion prompts can cause incorrect user decisions.

### Study notes
- This chunk appears to contain broad cross-component strings and many obsolete legacy entries; treat it as a long-lived, accumulated catalog.
- High-priority audit targets:
  - all `fuzzy` entries tied to passphrase, trust, revocation, deletion, and certificate validation;
  - pinentry label/tooltip entries with special prefixes;
  - all `c-format` entries for placeholder parity.
- For full assessment, compare with chunk `...00002-of-00002` to confirm:
  - final header/plural-form state,
  - whether any newer overrides or cleanup exist later in file.
