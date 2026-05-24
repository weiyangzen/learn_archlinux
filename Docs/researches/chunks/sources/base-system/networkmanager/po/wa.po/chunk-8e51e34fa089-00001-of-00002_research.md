## `sources/base-system/networkmanager/po/wa.po` (chunk 1/2)

### Purpose
Walloon (`wa`) gettext catalog for NetworkManager. It localizes:
- Polkit action descriptions/errors (`org.freedesktop.NetworkManager.policy`).
- Runtime errors/validation messages from core/libnm/libnmc/nmcli/nmtui.
- Large end-user setting documentation text (from generated `settings-docs.h.in` entries).

### Important symbols / configuration
- PO header metadata:
  - `Language: wa`, `Plural-Forms: nplurals=2; plural=n > 1;`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2004-09-09` (very old vs template date)
- Standard gettext constructs used heavily:
  - `msgid`, `msgstr`, `msgctxt`, `#, c-format`, `#, fuzzy`
  - Source refs like `#: src/...:line`
- Many entries have empty `msgstr ""`; many others are marked `fuzzy`.

### Dependencies
- Depends on gettext/i18n toolchain (`xgettext`, `msgmerge`, `msgfmt`) and NetworkManager build integration for `.po` catalogs.
- String keys are extracted from many modules (`src/core`, `libnm-core-impl`, `libnmc-setting`, `nmcli`, `nmtui`, policy files), so translation correctness depends on upstream source string stability.

### Integration role
- Provides localized UI/CLI/policy text across NetworkManager stack.
- If untranslated or fuzzy, runtime typically falls back to English, affecting Walloon user experience in CLI dialogs, errors, and prompts.

### Risks
- **Staleness risk:** header revision date is much older than template date; likely incomplete/outdated coverage.
- **Coverage risk:** many empty/fuzzy entries means partial localization.
- **Format-safety risk:** `c-format` strings must preserve placeholders (`%s`, `%d`, `%u`, etc.); bad translations can break formatting or cause runtime warnings.
- **Context risk:** must preserve `msgctxt` distinctions (e.g., same English text used in different contexts).
- **Chunk boundary risk:** this chunk ends mid-entry (`settings-docs.h.in`), so full-file conclusions require chunk 2.

### Study notes
- For translation maintenance, prioritize:
  1. Resolve `fuzzy` entries.
  2. Fill empty `msgstr`.
  3. Validate with `msgfmt --check` for format/plural issues.
- Preserve technical tokens exactly (interface names, option keys, quoted literals, ranges).
- Cross-check long docs strings carefully; they are user-facing and easy to desynchronize during updates.
