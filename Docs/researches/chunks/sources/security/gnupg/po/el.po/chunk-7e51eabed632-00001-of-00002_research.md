### `sources/security/gnupg/po/el.po` (chunk `00001/00002`)

- **Purpose**
  - Greek (`Language: el`) gettext PO catalog for GnuPG-family tools (core `gpg`, `gpg-agent`, `gpgsm`, `scdaemon`, pinentry-facing prompts, trust/TOFU/certificate/key management messages).
  - Provides localized CLI output, interactive prompts, warnings, help/usage text, and policy/security UI strings.

- **Important symbols/configuration**
  - PO header metadata: `Project-Id-Version`, `PO-Revision-Date: 2017-09-14`, translator/team fields, UTF-8 encoding.
  - Plural rule: `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Many entries marked `#, fuzzy` (needs review).
  - Numerous untranslated entries (`msgstr ""`).
  - Format-sensitive entries: `c-format` with `%s/%d/%u/%lu/%zu/...`; also escaped pinentry line breaks like `%%0A`.
  - Pinentry-special keys/prefixes that must be preserved exactly (e.g., `|pinentry-label|...`, `|pinentry-tt|...`, `|audit-log-result|...`) and accelerator underscores (`_`).

- **Dependencies**
  - GNU gettext toolchain and runtime message lookup.
  - Strings are consumed by multiple binaries/components; correctness depends on exact key match and placeholder compatibility.
  - Pinentry behavior depends on special formatting conventions documented in translator comments.

- **Integration role**
  - Central localization layer for user-visible security flows: passphrase/PIN handling, key import/export, trust decisions, revocation, smartcard/PIV workflows, TLS/X.509 validation, and diagnostics.
  - Affects usability and operator decisions in sensitive operations (allow/deny, revoke, trust, delete, reset PIN, etc.).

- **Risks observed in this chunk**
  - **Staleness risk**: header indicates old revision date (2017) for an actively evolved message set.
  - **Coverage risk**: many empty `msgstr` entries likely fall back to English, creating mixed-language UX.
  - **Semantic risk**: `fuzzy` strings may be inaccurate for current msgids.
  - **Runtime-format risk**: any mismatch in `%` placeholders, `%%0A`, or special prefixes can break display or produce wrong prompts.
  - **Security UX risk**: mistranslations in trust/revocation/confirmation prompts can lead to unsafe user choices.
  - **Chunk boundary note**: this chunk ends mid-entry (`"failed to create a new cache object: %s\n"`), so final record validation needs chunk 2.

- **Study notes / next checks**
  - Run gettext validation (`msgfmt --check --check-format`) on full file.
  - Prioritize review of `fuzzy` and empty entries tied to security decisions and pinentry prompts.
  - Verify placeholder parity (`msgid` vs `msgstr`) and plural forms.
  - Preserve mandated literal segments/prefixes from translator comments exactly.

