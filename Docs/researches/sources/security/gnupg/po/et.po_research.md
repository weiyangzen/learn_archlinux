# Research: sources/security/gnupg/po/et.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/gnupg/po/et.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/gnupg/po/et.po/chunk-66a8858954f0-00001-of-00002_research.md` |
| 2 | 262144-299555 | `Docs/researches/chunks/sources/security/gnupg/po/et.po/chunk-66a8858954f0-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-66a8858954f0-00001-of-00002`

### `sources/security/gnupg/po/et.po` (CHUNK `chunk-66a8858954f0-00001-of-00002`)

**Purpose**
- Estonian (`et`) gettext catalog for GnuPG-facing text across multiple components (not just `gpg`): `gpg-agent`, `pinentry` flows, `scdaemon`, `dirmngr`, `gpgsm`, `gpgconf`, import/export, trustdb, cert/CRL/OCSP, smartcard/TPM, and CLI help.
- Maps English `msgid` strings to Estonian `msgstr` for prompts, warnings, status lines, and command usage output.

**Important symbols/configuration**
- PO header is old (`Project-Id-Version: gnupg 1.2.2`, revision date 2004-06-17), suggesting long-lived legacy base.
- Mixed entry states:
- Many `#, fuzzy` entries.
- Many empty `msgstr ""` entries (untranslated fallback points).
- `#, c-format` entries with format placeholders (`%s`, `%d`, `%u`, `%lu`, `%zu`, `%F`, etc.).
- Pinentry-specific control markers must be preserved exactly:
- Prefixes like `|pinentry-label|...`, `|pinentry-tt|...`, `|audit-log-result|...`.
- Escaped linebreak tokens like `%%0A`.
- Accelerator markers `_` (and escaped `__`) in button labels.
- Contains pluralized entries (`msgid_plural`, `msgstr[0/1]`), plus many obsolete strings marked `#~`.

**Dependencies**
- GNU gettext toolchain and runtime localization lookup.
- Upstream source msgids from many GnuPG binaries/libraries; correctness depends on exact key matching.
- Formatting safety depends on gettext format checks (`c-format` compatibility).

**Integration role**
- Central localization layer for security-critical UX text: passphrase/PIN prompts, key deletion/revocation confirmations, trust decisions, crypto warnings, and network/certificate diagnostics.
- Impacts both interactive terminal flows and pinentry GUI prompts, where clarity and wording directly affect user security decisions.

**Risks observed in this chunk**
- Staleness risk: catalog metadata and wording are old vs. newer GnuPG features (TOFU, OCSP/Tor modes, keyboxd, Kyber/ECC additions).
- Incomplete localization risk: fuzzy/empty translations can yield mixed-language UX during sensitive operations.
- Format-token risk: any `%`/placeholder mismatch in translated `c-format` strings can cause runtime formatting errors.
- Semantic-security risk: mistranslated confirmation prompts (`delete`, `revoke`, `trust`, `show passphrase`) could lead to dangerous user actions.
- UI behavior risk: broken pinentry markers/accelerators (`|...|`, `_`, `%%0A`) can degrade prompt layout or button semantics.

**Study notes**
- Prioritize review of high-impact prompts first: passphrase visibility, key deletion/revocation, trust assignment, certificate validity warnings.
- Validate with gettext checks focused on format integrity and plural forms consistency.
- Preserve special control tokens verbatim when editing (`|prefix|`, `%%0A`, accelerator underscores).
- Treat `#~` entries as historical context only; active quality work should target current non-obsolete entries.

### Chunk 2: `chunk-66a8858954f0-00002-of-00002`

## `sources/security/gnupg/po/et.po` (chunk `66a8858954f0-00002-of-00002`)

- **Purpose**: Estonian localization data for GnuPG user-facing text, especially CLI help, prompts, warnings, key management flows, trust model guidance, and error/status messages.
- **What this chunk mostly contains**: A large block of **obsolete entries** (`#~`) and many **fuzzy translations** (`#, fuzzy`), indicating historical strings retained for translator/reference workflow rather than active runtime translations.
- **Important symbols/configuration**:
  - `msgid` / `msgstr`: source string and Estonian translation.
  - `#~`: obsolete message entries.
  - `#, fuzzy`: translation marked uncertain/outdated.
  - Format placeholders like `%s`, `%d`, `%u`, `%08lX` appear frequently and must remain structurally compatible with source strings.
- **Dependencies**:
  - GNU gettext PO pipeline (extraction, merge, compile to `.mo`/runtime catalogs).
  - GnuPG components referenced by text domains: `gpg`, `gpgsm`, `gpgconf`, `scdaemon`, agent/trustdb/keyserver flows.
- **Integration role**:
  - Provides localized UX for sensitive operations (key generation, revocation, trust decisions, passphrase prompts, crypto warnings).
  - Even obsolete/fuzzy entries influence translator maintenance and future merge conflict resolution when source strings reappear.
- **Risks in this chunk**:
  - Fuzzy/obsolete strings can mask untranslated or stale security-critical wording.
  - Placeholder mismatch risk if obsolete strings are reactivated without validation.
  - Some strings reflect legacy crypto guidance (e.g., DSA/ElGamal-era constraints), which may be historically accurate but outdated for modern defaults.
- **Study notes**:
  - Verify active (non-`#~`) entries in the other chunk(s) before drawing runtime conclusions.
  - Check PO header/plural forms and msgfmt validation status to catch format issues.
  - Prioritize review of trust/revocation/passphrase/error texts for clarity and correctness, since these directly affect user security decisions.
