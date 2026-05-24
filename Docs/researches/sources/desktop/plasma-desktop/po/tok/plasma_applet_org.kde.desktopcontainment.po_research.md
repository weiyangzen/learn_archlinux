# Research: sources/desktop/plasma-desktop/po/tok/plasma_applet_org.kde.desktopcontainment.po

Source group: `group-012332-4ea75753f823`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/tok/plasma_applet_org.kde.desktopcontainment.po`

- **Purpose**: Toki Pona (`Language: tok`) localization catalog for the Plasma Desktop containment/folder-view applet UI (desktop icons, sorting, filtering, location, overlays, context-menu actions).
- **Important symbols/config**:
  - Standard gettext PO header (`Project-Id-Version: plasma-desktop`, `Plural-Forms: nplurals=2; plural=n != 1;`).
  - Heavy use of `msgctxt` for UI disambiguation (e.g., `@action:button`, `@item:inlistbox`, `@info`).
  - Source anchors span QML and C++ (`package/contents/ui/*.qml`, `plugins/folder/*.cpp`).
  - Many entries have empty `msgstr`; some are marked `#, fuzzy` with reused older translations (e.g., “Desktop and Wallpaper” -> `ijo monsi`).
- **Dependencies**:
  - KDE i18n/gettext pipeline and runtime catalog loading.
  - Upstream strings from Plasma Desktop QML and folder plugin C++.
- **Integration role**:
  - Provides user-visible text for desktop containment config dialogs and folder actions (`Refresh`, `Empty Trash`, `Sort By`, icon/view settings).
  - Affects both configuration UX and context menus/notifications.
- **Risks**:
  - Large untranslated surface likely causes fallback to English and mixed-language UX.
  - `fuzzy` mappings can produce semantically incorrect labels in settings/actions.
  - Action/menu strings with accelerators (`&`) and terse labels are high-impact if mistranslated.
- **Study notes**:
  - Prioritize completion of core interaction strings (file operations, sort/view, location modes).
  - Review all `fuzzy` entries first; they are likely stale after upstream wording/context changes.
  - Validate terminology consistency across QML config labels and C++ context-menu actions.

## `sources/desktop/plasma-desktop/po/tok/plasma_applet_org.kde.plasma.kickoff.po`

- **Purpose**: Toki Pona localization for the Kickoff application launcher applet (favorites, categories, sidebar, launcher config, power/session buttons, places/history).
- **Important symbols/config**:
  - PO metadata similar to other catalogs; newer template stamp (`POT-Creation-Date: 2026-05-20`).
  - Mixed completion: some translated core strings (`Add/Remove from Favorites`, `Applications`, `Places`, “No matches”), many empty/fuzzy.
  - Context-rich keys from JS and QML (`code/tools.js`, `ConfigGeneral.qml`, `Footer.qml`, delegates/views).
- **Dependencies**:
  - Kickoff QML/JS UI components and KDE translation lookup.
  - Localization tooling (`Lokalize` indicated in header).
- **Integration role**:
  - Controls text in launcher configuration and runtime navigation (apps grid/list modes, sidebar position, search/plugin config, activity placement).
- **Risks**:
  - Incomplete localization in high-traffic launcher UI can reduce usability for tok users.
  - Fuzzy reuse of broad terms like “Applications” (`ilo`) may be too generic in nuanced contexts.
  - Accessibility/tooltip strings are often untranslated, impacting screen-reader and discoverability quality.
- **Study notes**:
  - Focus first on config options that alter behavior (sorting, sidebar, button modes) to avoid ambiguity.
  - Audit accessible labels/tooltips (`@info:whatsthis`, icon-only buttons) after visible labels.
  - Check consistency between list/grid mode phrasing for favorites vs other applications.

## `sources/desktop/plasma-desktop/po/tok/plasma_shell_org.kde.plasma.desktop.po`

- **Purpose**: Broad Toki Pona localization for Plasma shell desktop components: activity manager, applet configuration/about pages, panel configuration, widget explorer, lock screen, and edit mode UI.
- **Important symbols/config**:
  - Large, cross-module catalog; includes singular/plural entries (`msgid_plural` with empty `msgstr[0/1]` in places).
  - Extensive `msgctxt` usage for accessibility, tooltips, dialog roles, and action semantics.
  - Source coverage includes many QML subtrees (`contents/configuration/*`, `contents/explorer/*`, `contents/lockscreen/*`, `contents/views/*`).
  - Multiple `fuzzy` entries from older text; many untranslated strings remain.
- **Dependencies**:
  - Plasma shell QML modules and gettext catalog resolution.
  - Correct handling of accelerator markers (`&`) and multi-line strings in UI actions/tooltips.
- **Integration role**:
  - Central localization layer for shell-wide interaction: panel management, widget lifecycle, lock/unlock flow, activities, and configuration dialogs.
  - Directly affects both everyday desktop operation and administrative/customization workflows.
- **Risks**:
  - Scope is wide; untranslated/fuzzy strings lead to inconsistent language across core shell surfaces.
  - Missing plural translations can degrade grammatical correctness in count-based status/action text.
  - Mislocalized safety-critical UI (lockscreen actions, delete/remove controls) can cause user mistakes.
- **Study notes**:
  - Triage by user impact: lockscreen + panel controls + widget install/uninstall actions first.
  - Resolve plural forms and accessible-only text (`@info:other`, icon-only buttons) early; these are easy to miss.
  - Recheck legacy fuzzy strings where source meaning shifted (“Report an issue” vs older “Report a Bug”, etc.).

