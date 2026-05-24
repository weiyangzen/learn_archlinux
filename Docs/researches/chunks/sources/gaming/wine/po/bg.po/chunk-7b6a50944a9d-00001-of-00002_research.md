## `sources/gaming/wine/po/bg.po` (chunk 1/2)

**Purpose**
- Bulgarian (`bg`) gettext catalog for Wine UI/resources.
- Maps English source strings (`msgid`) from many Wine `.rc`, `.mc`, and related resource files into localized `msgstr`.

**Important symbols/configuration**
- PO header defines language metadata and encoding (`UTF-8`, `8bit`), project (`Wine`), and translation team info.
- Standard PO units: source refs (`#:`), `msgid`, `msgstr`.
- Quality/state markers present:
  - `#, fuzzy` (needs review; potentially outdated/inexact translation).
  - `#| msgid` previous source text hints for changed strings.
  - `msgctxt` for disambiguation (e.g., hotkey/object-state/time-unit contexts).
- Many keyboard accelerators are encoded with `&` and must remain coherent in translation.
- Format placeholders appear in multiple styles and must be preserved exactly:
  - C-style (`%s`, `%d`)
  - Windows format (`%1!s!`, `%2!lu!`)
  - Bracketed MSI tokens (`[1]`, `[Date]`, etc.).
- Multi-line strings include escaped newlines and embedded links/HTML.

**Dependencies and integration role**
- Consumed by Wine localization/i18n pipeline (gettext-like catalog usage for resource strings).
- Integrates with many Wine subsystems shown by references in this chunk: `shell32`, `comdlg32`, `cryptui/crypt32`, `msi`, `kernelbase` error messages, `inetcpl`, `joy.cpl`, `tzres`, etc.
- If `msgstr` is empty or invalid, runtime UI generally falls back to English source text.

**Risks observed in this chunk**
- Large number of untranslated entries (`msgstr ""`) in major UI paths.
- Numerous `fuzzy` entries increase risk of semantic drift.
- High placeholder/accelerator breakage risk if translators alter token structure.
- Context-sensitive terms may be mistranslated without respecting `msgctxt`.
- Some legacy/duplicated or mixed-quality strings suggest potential inconsistency across dialogs.
- Chunk ends mid-file, so completeness/consistency cannot be assessed yet.

**Study notes**
- Prioritize QA on: placeholders, accelerator uniqueness, `fuzzy` cleanup, and security/installer/error-path strings.
- Validate high-impact flows first: shell dialogs, installer (`msi`), certificate UI, and system error text.
- For later pass: run PO lint/check tools (format-specifier and accelerator checks) once full file is available.
