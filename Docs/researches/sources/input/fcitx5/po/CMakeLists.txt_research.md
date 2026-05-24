# Research: sources/input/fcitx5/po/CMakeLists.txt

Source group: `group-022552-79705136f195`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/fcitx5/po/CMakeLists.txt`
- **Purpose:** Build-system hook for localization install in the `po/` subtree.
- **Important symbol/config:** `fcitx5_install_translation(fcitx5)` installs translation catalogs for domain `fcitx5`.
- **Dependencies:** Requires the custom CMake macro/function `fcitx5_install_translation` (defined elsewhere in project build tooling) and gettext-style `.po` processing in the build.
- **Integration role:** Connects `po/*.po` artifacts into packaging/install so runtime UI strings can be localized.
- **Risks:** If macro definition or translation domain naming drifts, translations may silently not install or install under wrong domain.
- **Study notes:** Verify where `fcitx5_install_translation` is defined and confirm output paths/domain match runtime `gettext` lookups.

## `sources/input/fcitx5/po/LINGUAS`
- **Purpose:** Declares enabled translation locales for this module.
- **Important config:** Locale list includes `ca, da, de, es, fr, he, ja, ka, ko, ru, vi, zh_CN, zh_TW`.
- **Dependencies:** Consumed by gettext/packaging scripts to decide which catalogs are built/installed.
- **Integration role:** Acts as a language allowlist for release artifacts.
- **Risks:** Missing locale here can exclude an existing `.po`; extra locale without `.po` may cause build/tooling warnings depending on scripts.
- **Study notes:** Keep this list synchronized with actual `.po` files and release language policy.

## `sources/input/fcitx5/po/ca.po`
- **Purpose:** Catalan localization catalog for the `fcitx5` text domain.
- **Important symbols/configuration:**
  - Header metadata (`Project-Id-Version`, `POT-Creation-Date: 2026-05-20`, `Language: ca`, translators).
  - Plural rule: `nplurals=2; plural=(n != 1);`.
  - Mixed format markers: `c++-format`, `sh-format`, `sh-printf-format`, `msgctxt "Key name"`.
- **Dependencies:** Source strings from many components (`src/lib`, `src/modules`, `src/ui`, scripts in `data/`), gettext toolchain, runtime locale loading.
- **Integration role:** Cross-cutting UI/diagnostic translation layer spanning keyboard IM, Wayland/X11 integration, notifications, config tools, and shell diagnostics.
- **Risks:**
  - Many `msgstr ""` entries indicate incomplete coverage.
  - Format placeholders (`{0}`, `${1}`, `%`-style) must be preserved exactly; translation mistakes can break runtime formatting.
  - Long diagnostic/script strings increase risk of quoting/escaping issues.
- **Study notes:** Prioritize untranslated strings tied to setup/diagnostics (`fcitx5-diagnose.sh`) and high-frequency UI labels; run `msgfmt --check` to catch placeholder/format issues.

## `sources/input/fcitx5/po/da.po`
- **Purpose:** Danish localization catalog for `fcitx5`.
- **Important symbols/configuration:**
  - Header and locale metadata (`Language: da`, `POT-Creation-Date: 2026-05-20`).
  - Plural rule identical to Catalan (`nplurals=2; plural=(n != 1);`).
  - Uses contextual/typed entries (`msgctxt`, `c++-format`, shell-format markers).
- **Dependencies:** Same gettext pipeline and same broad source footprint (core, modules, UI, desktop files, diagnose/config scripts).
- **Integration role:** Supplies Danish UX for both interactive UI and troubleshooting scripts.
- **Risks:**
  - Still contains untranslated entries (`msgstr ""`) across newer/technical strings.
  - Some translations appear semantically fragile for parameterized texts (e.g., “N-th” wording), which may reduce clarity.
  - Placeholder integrity remains critical for script/runtime safety.
- **Study notes:** Validate terminology consistency (input method, candidate, preedit, fallback) and run format validation checks before release.

## `sources/input/fcitx5/po/de.po`
- **Purpose:** German localization catalog for `fcitx5`.
- **Important symbols/configuration:**
  - Rich translator history; `Last-Translator` updated to 2025.
  - Header with `POT-Creation-Date: 2026-05-20`.
  - Extensive use of `msgctxt`, `c++-format`, and shell-format strings.
- **Dependencies:** Same gettext/build/runtime stack; references nearly all major fcitx5 subsystems.
- **Integration role:** German-language surface for configuration UI, key names, notifications, and diagnostics.
- **Risks:**
  - Incomplete entries remain (`msgstr ""`).
  - A few visible wording/typo anomalies suggest potential QA debt (e.g., inconsistent term choices and spelling in some labels).
  - Formatting tokens in long script messages are high-risk if altered.
- **Study notes:** Focus QA on: placeholder correctness, glossary consistency (especially keyboard/modifier terms), and high-impact setup guidance text in `fcitx5-diagnose.sh`.

