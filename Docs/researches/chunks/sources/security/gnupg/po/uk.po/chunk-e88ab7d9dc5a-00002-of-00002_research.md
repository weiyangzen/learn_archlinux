## `sources/security/gnupg/po/uk.po` (Chunk `e88ab7d9dc5a-00002-of-00002`)

- **Purpose**
  - Ukrainian gettext catalog entries for GnuPG components, mostly `scdaemon`, `gpgsm`, `dirmngr`, `dirmngr-client`, `gpgconf`, and `gpg-connect-agent`.
  - Provides localized CLI usage text, prompts, validation output, daemon logs, and error/warning messages (smartcard, X.509, CRL/OCSP, network/Tor, cache/database handling).

- **Important symbols/configuration patterns**
  - Standard PO structures: `msgid`/`msgstr`, `msgid_plural` with indexed plural forms, and translator comments.
  - Flags:
    - `#, c-format` for printf-style placeholder safety.
    - `#, fuzzy` for potentially stale/needs-review translations.
    - `#~` obsolete/deprecated strings retained for history.
  - Control/prompt markers embedded in strings (must be preserved): examples include `||`, `|N|`, `|AN|`, `|RN|`, and the alignment separator hint (`\x1f` before `:`).
  - Escaped protocol-ish payload formatting appears in prompts, e.g. `%%0A`.
  - Build-time tokens like `@SCDAEMON@`, `@GPGSM@`, `@DIRMNGR@`, `@GNUPG@`.

- **Dependencies inferred from message domains**
  - Gettext toolchain (`xgettext`/`msgfmt`) and runtime locale loading.
  - Tight coupling to GnuPG subsystems and terms: Assuan IPC, keybox/keyDB/keyboxd, CRL/OCSP flows, LDAP/HTTP/Tor behavior, smartcard/PIN/KDF workflows.
  - Messages reference lower-level libs/concepts (`libksba`, `gcry_md_*`) via error text.

- **Integration role**
  - User-facing trust and crypto-status communication layer for certificate validation, revocation handling, and card operations.
  - Impacts both interactive UX (PIN/cert prompts) and diagnosability (detailed daemon log lines and status strings).

- **Risks / quality concerns in this chunk**
  - Several untranslated `msgstr ""` entries remain.
  - Multiple `fuzzy` entries suggest source-string drift and possible semantic mismatch.
  - High risk if placeholders/control prefixes are altered: `%s/%d/%lu`, `|...|` markers, `%%0A`, and alignment control chars must stay structurally correct.
  - Security-sensitive wording (revocation/validity/trust/Tor warnings) must remain precise to avoid operator misinterpretation.

- **Study notes**
  - Prioritize audit of: untranslated + fuzzy entries, then placeholder parity checks (`msgid` vs `msgstr`).
  - Validate consistency of terms across PKI concepts (`сертифікат`, `видавець`, `CRL`, `OCSP`, `довірений/чинний`).
  - `#~` block at end is historical; useful for migration context but not active runtime output.
