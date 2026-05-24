# Research: sources/input/xkeyboard-config/po/meson.build

Source group: `group-022832-885b6021a2d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/xkeyboard-config/po/ky.po`
- **Purpose**: Kyrgyz gettext catalog for `xkeyboard-config` UI strings (keyboard models, layouts, options) consumed from `rules/base.xml(.in)` and `base.extras.xml(.in)`.
- **Important symbols/config**:
  - PO header shows **very old baseline**: `Project-Id-Version: 1.6.99`, `POT-Creation-Date: 2009-09-15`.
  - Standard PO structure: `msgid` source English, `msgstr` Kyrgyz translation.
  - Contains active entries plus many `#~` obsolete entries and at least one `#, fuzzy` obsolete translation.
  - Many entries are untranslated (`msgstr ""`) in this snapshot.
- **Dependencies**: GNU gettext toolchain; strings extracted from XKB rule XML headers (`base.xml.in.h`, `base.extras.xml.in.h`).
- **Integration role**: Provides localized labels in tools/UI that surface XKB layout and option names when Kyrgyz locale is selected.
- **Risks**:
  - **Staleness** vs modern schema/options (file reflects 2009-era catalog format).
  - Incomplete translation coverage causes English fallback and mixed-language UI.
  - Terminology inconsistency/typos likely (manual translation + legacy carryover).
- **Study notes**:
  - Compare against current POT/domain to measure drift.
  - Prioritize filling empty `msgstr` and reconciling obsolete entries during refresh.
  - Validate keyboard-option semantics carefully (small wording changes can mislead behavior).

### `sources/input/xkeyboard-config/po/lt.po`
- **Purpose**: Lithuanian gettext catalog for `xkeyboard-config`, covering both core and extras keyboard/layout/options strings.
- **Important symbols/config**:
  - Modern header: `Project-Id-Version: 2.40.99`, `POT-Creation-Date: 2024-01-26`, `PO-Revision-Date: 2024-01-28`.
  - Declares `Language: lt` and explicit Lithuanian plural formula.
  - References current source paths/line numbers (`rules/base.xml`, `rules/base.extras.xml`), indicating tight sync with recent upstream data model.
  - Includes active translations plus historical `#~` obsolete entries for removed/renamed msgids.
- **Dependencies**: GNU gettext + Meson i18n flow; upstream XKB XML rules content.
- **Integration role**: Primary Lithuanian localization layer for keyboard selection UIs; high-coverage catalog likely used as a near-complete locale in packaged builds.
- **Risks**:
  - Large surface area increases maintenance burden when upstream options are renamed/split.
  - Some old obsolete entries suggest ongoing churn; regression risk if translators miss newly introduced msgids.
  - Minor phrasing inconsistencies can affect usability for technical options (Caps/Level/Compose behavior).
- **Study notes**:
  - This file is a good reference for current taxonomy and naming conventions.
  - Use it as a “healthy locale” baseline when auditing older catalogs (e.g., `ky.po`) for completeness and modernization.

### `sources/input/xkeyboard-config/po/meson.build`
- **Purpose**: Build-system wiring for translation extraction/compilation when `nls` is enabled.
- **Important symbols/config**:
  - Guarded by `if get_option('nls')`.
  - Imports Meson `i18n` module and registers two gettext domains:
    - Versioned domain: `xkeyboard-config-@xkc_version_major@`
    - Legacy unversioned domain: `xkeyboard-config`
  - Uses `preset: 'glib'`, extraction keywords `--keyword=_` and `--keyword=N_`, and ITS mapping `rules/xkb.its`.
  - Hard guard: errors unless `xkc_version_major == '2'` before creating legacy files.
- **Dependencies**: Meson, gettext/i18n module, GLib gettext conventions, `rules/xkb.its`.
- **Integration role**: Central switch that controls how PO files become installable translation catalogs; also manages backward compatibility for legacy domain consumers.
- **Risks**:
  - Future major-version bump will intentionally fail build unless legacy logic is updated/removed.
  - Dual-domain generation can create packaging/runtime confusion if consumers bind to wrong text domain.
  - ITS path or keyword mismatch would silently degrade extraction quality.
- **Study notes**:
  - The explicit version gate is a migration checkpoint; watch this file first during major-format transitions.
  - Verify runtime textdomain binding in consumers matches the generated domain strategy.

