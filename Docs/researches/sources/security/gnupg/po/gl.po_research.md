# Research: sources/security/gnupg/po/gl.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/gnupg/po/gl.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/gnupg/po/gl.po/chunk-ac5ebcbee58f-00001-of-00002_research.md` |
| 2 | 262144-319510 | `Docs/researches/chunks/sources/security/gnupg/po/gl.po/chunk-ac5ebcbee58f-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ac5ebcbee58f-00001-of-00002`

## `sources/security/gnupg/po/gl.po` (chunk 1/2)

- **Purpose**: Galician (`gl`) gettext catalog for GnuPG user-facing text (CLI, agent, smartcard, keyserver, trust/TOFU, X.509, dirmngr, pinentry prompts, warnings, and errors).
- **Key structures/symbols**:
  - PO header metadata (`Project-Id-Version`, `PO-Revision-Date`, `Language`, charset UTF-8).
  - Standard gettext entries: `msgid`/`msgstr`, `msgid_plural` + `msgstr[n]`, and `#, fuzzy` markers.
  - Special translation control prefixes/tokens that must be preserved exactly, e.g. `|pinentry-label|`, `|pinentry-tt|`, `|audit-log-result|`, `@GPG@`, `@GPG_AGENT@`, `@EMAIL@`.
  - Format placeholders and escaped sequences: `%s`, `%d`, `%u`, `%lu`, `%zu`, `%0A`, `%%`.
- **Configuration/behavior implications**:
  - Many entries are empty or fuzzy, indicating incomplete/stale localization coverage.
  - Translator comments define strict UI behavior (accelerator underscores, button labels, pinentry formatting).
  - Contains plural-sensitive strings; correctness depends on proper plural handling in the full file.
- **Dependencies**:
  - GNU gettext toolchain (`msgfmt`, PO parsing).
  - GnuPG components consuming these strings (`gpg`, `gpg-agent`, `scdaemon`, `dirmngr`, `gpgsm`, related tools).
  - Pinentry UI for interactive passphrase/PIN dialogs.
- **Integration role**:
  - Compiled into locale catalogs (`.gmo`) used at runtime when `LANG/LC_MESSAGES` selects Galician.
  - Affects security-critical UX text (passphrase prompts, trust warnings, key deletion/revocation confirmations).
- **Risks**:
  - Placeholder/token mismatch can cause runtime formatting errors or broken prompts.
  - Fuzzy/outdated translations can invert meaning in high-risk actions (delete/revoke/trust decisions).
  - Untranslated strings degrade UX consistency and may increase operator error in security workflows.
- **Study notes**:
  - Treat this as a localization asset, not logic code; validation focus should be on token fidelity and semantic accuracy.
  - High-priority review areas: destructive prompts, trust/cert validation messages, pinentry labels/tooltips, and plural forms.
  - This chunk appears to be a partial file view; final QA should include whole-file checks (syntax, plural rules, and msgfmt validation).

### Chunk 2: `chunk-ac5ebcbee58f-00002-of-00002`

## CHUNK Research: `sources/security/gnupg/po/gl.po` (bytes 262144–319510)

**Purpose**
- This chunk is Galician localization data for GnuPG user-facing text, primarily CLI prompts/errors/help for key management, trust DB, keyserver, crypto algorithm handling, and interactive edit commands.
- It is a late-file segment dominated by **obsolete entries** (`#~`) and many **fuzzy translations** (`#, fuzzy`), indicating historical strings retained for translator reference rather than active runtime use.

**Important Symbols / Configuration**
- `msgid` / `msgstr`: source English string to Galician translation mapping.
- `#~ msgid` / `#~ msgstr`: obsolete (removed/retired upstream) translation units.
- `#, fuzzy`: translation marked uncertain/outdated and needing review.
- The content includes many option/help texts (`--pgp2`, keyserver, trustdb, signing modes, key generation prompts), suggesting broad CLI surface coverage in the catalog.

**Dependencies**
- Depends on GNU gettext PO tooling and GnuPG i18n message extraction workflow.
- Runtime dependency is locale selection + compiled message catalog usage (standard gettext behavior).

**Integration Role**
- Acts as localization resource for Galician output in GnuPG-related binaries/components.
- This chunk appears to preserve legacy compatibility text (PGP2-era behaviors, deprecated algorithms, older command wording), useful for translation continuity and upstream diffing.

**Risks**
- High obsolete/fuzzy density can hide stale terminology or inconsistent security wording if reactivated or copied into active entries.
- Security-critical prompts/errors (passphrase, key trust, revocation, keyserver failures) are present; mistranslation could affect operator decisions.
- Legacy crypto messaging (e.g., deprecated algorithms, old key-size guidance) may confuse users if surfaced in mixed-version contexts.

**Study Notes**
- Treat this chunk as mostly archival translation state, not definitive active UI strings.
- For behavior/security analysis, cross-check active non-`#~` entries and source call sites before drawing conclusions about current runtime UX.
- Prioritize review of fuzzy entries tied to trust, revocation, passphrase, and keyserver error handling.
