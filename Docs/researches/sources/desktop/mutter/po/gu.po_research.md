# Research: sources/desktop/mutter/po/gu.po

Source group: `group-011592-e137e77b1895`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/gu.po`

- **Purpose**: Gujarati gettext catalog for Mutter UI/CLI/runtime messages, including keybinding labels, schema descriptions, compositor/runtime errors, and theme parser diagnostics.
- **Important symbols/configuration**:
  - Standard PO header fields (`Language: gu`, plural rule `nplurals=2; plural=(n!=1);`).
  - Extensive `msgid` coverage from:
    - Keybinding XML templates (`50-mutter-navigation/system/windows.xml`).
    - GSettings schema docs (`org.gnome.mutter*.gschema.xml`).
    - Runtime C sources (`src/core/*`, `src/ui/theme*.c`, `src/x11/*`, Wayland VT switch strings).
  - Contains many obsolete entries (`#~`) from older Metacity-era strings; useful for history but not active.
- **Dependencies**:
  - GNU gettext toolchain and locale loading.
  - Mutter build message extraction from XML/schema/C sources.
  - Correct format specifiers and markup preservation (`%s`, `%d`, `%g`, XML-like fragments, `_` accelerators).
- **Integration role**:
  - Localizes user-visible behavior across window management, workspace switching, dialogs, and parser errors.
  - Bridges both modern Mutter paths and legacy compatibility strings in translation history.
- **Risks**:
  - Placeholder or accelerator mismatch can break runtime formatting or shortcuts.
  - Mixed legacy/obsolete strings can hide translation drift during updates.
  - Terminology consistency risk across workspace/monitor/navigation phrases.
- **Study notes**:
  - Prioritize active (non-`#~`) entries when auditing quality.
  - Cross-check strings tied to parser errors and schema docs, since they are high-impact for debugging.
  - Track upstream source changes around Wayland/monitor/workspace features to prevent stale translations.

## `sources/desktop/mutter/po/ha.po`

- **Purpose**: Hausa PO catalog largely aligned with older **Metacity** message domain, retained under Mutter tree for legacy/compat translation coverage.
- **Important symbols/configuration**:
  - Header indicates older baseline (`Project-Id-Version: metacity-2.0`, `POT-Creation-Date: 2009-01-17`).
  - Heavy presence of `#, fuzzy` and some empty translations, indicating partial/uncertain localization.
  - Strong references to legacy stack:
    - `GConf` keys and `metacity.schemas.in.in`.
    - Metacity-specific binaries/dialogs (`metacity-dialog`, `metacity-theme-viewer`).
    - Classic keybinding/help text blocks with accelerator syntax guidance.
- **Dependencies**:
  - gettext/i18n pipeline.
  - Legacy schema/config ecosystem (GConf-era semantics in strings).
  - Strict preservation of format tokens and escaped markup (`&lt;...&gt;`, `%d`, `%s`, `%lu`).
- **Integration role**:
  - Provides Hausa text for legacy WM concepts and diagnostic messages that may still surface in compatibility paths or historical components.
  - Serves as linguistic fallback/history for migration from Metacity-centric strings to newer Mutter/GSettings flows.
- **Risks**:
  - `fuzzy` entries may ship low-confidence translations.
  - Old terminology may not match current Mutter behavior, causing UX confusion.
  - Untranslated/blank msgstr entries lead to mixed-language UI.
  - Complex long-form schema docs increase risk of malformed placeholders or semantic drift.
- **Study notes**:
  - Audit and resolve `fuzzy` markers first.
  - Validate placeholder safety with `msgfmt --check` in CI/research workflows.
  - Map Metacity-era schema text to current Mutter settings model to identify obsolete vs still-referenced messages.

