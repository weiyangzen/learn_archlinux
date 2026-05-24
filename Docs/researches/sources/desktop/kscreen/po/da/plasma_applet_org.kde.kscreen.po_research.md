# Research: sources/desktop/kscreen/po/da/plasma_applet_org.kde.kscreen.po

Source group: `group-010830-57c696efff84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kscreen/po/da/kcm_kscreen.po`

- **Purpose**: Danish localization catalog for the KScreen KCM (System Settings display configuration module), covering core backend errors, output model formatting, and most display-related QML UI text.
- **Important symbols/configuration**:
  - PO header metadata: `Language: da`, `Plural-Forms: nplurals=2; plural=n != 1;`, Lokalize generator/version.
  - Extensive `msgctxt` usage (`@label`, `@info:tooltip`, `@action:button`) to disambiguate identical English strings.
  - Format-sensitive tokens: `%1`, `%2`, `%3`, `%4`, plural blocks, XML-like `<nl/>` in `kde-kuit-format`, and mnemonic markers like `&Keep`.
  - Source mapping shows breadth: `kcm.cpp`, `output_model.cpp`, and many `ui/*.qml` files.
- **Dependencies**:
  - KDE/Qt i18n pipeline (`kde-format`, `kde-kuit-format`) and gettext PO tooling.
  - Runtime coupling to KScreen KCM QML/C++ components (HDR, ICC profiles, scaling, orientation, adaptive sync, brightness, etc.).
- **Integration role**:
  - Provides end-user Danish text for the full display-settings workflow in Plasma System Settings.
  - Acts as locale overlay; missing entries fall back to source language.
- **Risks**:
  - Several active entries have empty `msgstr` (not yet translated), so mixed-language UI is likely.
  - Presence of `#, fuzzy` markers indicates review-needed translations that may be semantically stale.
  - High placeholder/markup sensitivity (`%n`, `<nl/>`, `&`) means translation edits can break rendering or meaning if altered incorrectly.
- **Study notes**:
  - Obsolete `#~` entries document historical UI/feature churn; useful for archaeology but not runtime-active.
  - Good candidate for `msgfmt --check`/l10n QA pass focused on untranslated + fuzzy strings and placeholder parity.

---

### `sources/desktop/kscreen/po/da/kscreen_common.po`

- **Purpose**: Danish translations for shared/common KScreen strings, mainly display-switch OSD actions and generic naming.
- **Important symbols/configuration**:
  - Compact catalog with key actions from `osdaction.cpp` (`external only`, `built-in only`, `mirror`, `extend left/right`, `leave unchanged`).
  - Includes `utils.cpp` naming string (`Built-in Screen`).
  - Standard Danish plural rule in header, though active entries are mostly singular simple strings.
- **Dependencies**:
  - Consumed by shared KScreen components that present OSD/action text.
  - Same KDE/gettext localization toolchain and format conventions.
- **Integration role**:
  - Centralizes reusable strings so OSD/display-switch flows are consistent across modules.
- **Risks**:
  - Legacy `#~`/fuzzy obsolete strings suggest historical behavior changes; low runtime risk, but can confuse maintainers during updates.
  - Action wording precision matters because these are user-facing mode-switch commands.
- **Study notes**:
  - Small file, high UX impact: quick manual review of action clarity in Danish is worthwhile after upstream string changes.

---

### `sources/desktop/kscreen/po/da/plasma_applet_org.kde.kscreen.po`

- **Purpose**: Danish localization for the Plasma KScreen applet UI, especially presentation mode and quick access to display configuration/layout.
- **Important symbols/configuration**:
  - Strings tied to `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`.
  - Includes pluralized enforcement message with two placeholders (`%2` app name + `%1` count).
  - Header shows older PO revision date than POT date, indicating likely pending sync work.
- **Dependencies**:
  - Plasma applet QML UI and KDE i18n runtime.
  - Correct placeholder ordering is critical for pluralized enforcement notices.
- **Integration role**:
  - Supplies localized text for taskbar/panel display applet interactions, complementing the larger KCM module.
- **Risks**:
  - If upstream strings changed since last PO revision, untranslated/fuzzy drift may appear on newer builds.
  - Presentation-mode messaging can become ambiguous if placeholder grammar/order is mishandled.
- **Study notes**:
  - Cross-check with current POT for drift, then run plural/placeholder validation.
  - Terminology consistency with `kcm_kscreen.po` (e.g., “skærm”, “præsentationstilstand”) is important for cohesive UX.

