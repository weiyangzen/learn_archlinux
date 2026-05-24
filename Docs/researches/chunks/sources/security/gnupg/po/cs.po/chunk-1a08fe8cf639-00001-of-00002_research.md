## `sources/security/gnupg/po/cs.po` (chunk `00001/00002`)

**Purpose**  
Czech gettext catalog for GnuPG user-facing text (`msgid` → `msgstr`) across many binaries/components (not just one module): `gpg`, `gpg-agent`, `pinentry` prompts, `scdaemon`, `dirmngr`, `gpgsm`, key management, trust DB, CRL/OCSP, and smartcard workflows.

**Important symbols/configuration**  
- PO header metadata is present (`Project-Id-Version: gnupg2 2.4.2`, revision date, language `cs`, UTF-8).  
- Plural logic is explicitly configured: `nplurals=3; plural=(n==1)?0:(n>=2&&n<=4)?1:2;` (critical for Czech correctness).  
- Formatting-sensitive conventions appear repeatedly:
  - `c-format` placeholders (`%s`, `%d`, `%u`, `%lu`, `%F`, etc.) must be preserved.
  - Pinentry newline escape convention `%%0A` is documented and used.
  - Pinentry control prefixes like `|pinentry-label|...`, `|pinentry-tt|...`, `|audit-log-result|...`.
  - Accelerator semantics (`_` for hotkeys, `__` for literal underscore).
- Translator guidance comments include domain terminology choices (e.g., keybox vs keyring, legal terminology alignment).

**Dependencies**  
- Consumed by GNU gettext/libintl at runtime/build packaging.
- Coupled to GnuPG source strings and component protocols (pinentry formatting rules, trust/audit labels, command help text).
- Implicitly depends on translators keeping placeholder and escape compatibility with C format strings and pinentry parsers.

**Integration role**  
- Provides localized CLI/UI/security prompts and warnings for Czech users.
- Affects high-risk UX paths: passphrase entry, key deletion/revocation confirmation, trust decisions, CRL/OCSP validation, compliance warnings.
- Also localizes command help/options, so it impacts usability and operator correctness.

**Risks observed in this chunk**  
- Multiple `#, fuzzy` entries indicate potentially stale or approximate translations.
- Some entries appear untranslated/empty (`msgstr ""`) in this segment, e.g. certain help lines (`"|NAME|print the notation NAME to stdout"`, `update even unchanged keys`, `Revocable by:`), which can cause mixed-language UX.
- Translation quality inconsistencies/typos are visible in places; in security prompts this can reduce clarity and increase user error risk.
- Placeholder/escape-sensitive strings are abundant; any mismatch can cause runtime formatting issues or broken pinentry rendering.

**Study notes**  
- Treat this as a protocol-sensitive localization file, not just text copy: validate placeholders, `%%0A`, and prefix tokens first.  
- Prioritize review of fuzzy and empty `msgstr` entries, especially in security-critical prompts and destructive actions.  
- Because this is chunk `1/2`, final quality assessment needs cross-check with chunk `2/2` for completeness and consistency.
