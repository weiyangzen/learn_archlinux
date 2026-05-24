# Research: sources/desktop/kscreen/po/hu/plasma_applet_org.kde.kscreen.po

Source group: `group-010845-9fb182019541`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

**[sources/desktop/kscreen/po/hu/hdrcalibrator.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/hu/hdrcalibrator.po)**
- **Purpose:** Hungarian localization for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`), including wizard navigation, calibration guidance text, and completion actions.
- **Important symbols/config:** Uses gettext PO metadata (`Plural-Forms: nplurals=2`), KDE contexts (`msgctxt` like `@action:button`, `@info`), and runtime placeholders (`%1cd/m²`) for luminance values.
- **Dependencies:** KDE i18n pipeline (`kde-format`), QML string bindings, accessibility labels, and correct substitution of `%1`.
- **Integration role:** Provides user-facing text for HDR tuning UX and cross-platform compatibility toggle (“Assume Windows HDR applications…”).
- **Risks:** Multiple `#, fuzzy` entries and several empty `msgstr` values mean partial/unreviewed Hungarian output; sensitive calibration wording can mislead users if mistranslated; `%1` and units must remain exact.
- **Study notes:** Track fuzzy strings around brightness guidance and finish button accessibility text; confirm typography consistency for quotes and unit formatting (`cd/m²`).

**[sources/desktop/kscreen/po/hu/kcm_kscreen.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/hu/kcm_kscreen.po)**
- **Purpose:** Main Hungarian translation catalog for the KScreen KCM (Display Settings module), covering errors, layout controls, per-output options, HDR/EDR, color management, scaling, and brightness behavior.
- **Important symbols/config:** Heavy use of contextual keys (`@label`, `@info:tooltip`, `@option:check`), plurals, placeholders (`%1`, `%2`, `%3:%4`), and KUIT markup (`<nl/>`) embedded in strings.
- **Dependencies:** Bound to many QML views (`ui/main.qml`, `ui/OutputPanel.qml`, etc.) plus C++ model text (`output_model.cpp`, `kcm.cpp`); depends on translator preserving placeholders and markup.
- **Integration role:** This is the core locale layer for nearly all display configuration UX in Plasma’s KScreen module.
- **Risks:** Some untranslated/new strings remain blank (e.g., newer adaptive/backlight/ambient-light labels/tooltips); fuzzy historical entries in obsolete block indicate churn; malformed spacing exists in at least one live string (“felvéve.A”).
- **Study notes:** Prioritize QA on HDR/color pipeline strings, dock-specific color-resolution warnings, and performance-impact tooltips; verify plural/case consistency for system notifications and revert timer text.

**[sources/desktop/kscreen/po/hu/kscreen_common.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/hu/kscreen_common.po)**
- **Purpose:** Shared Hungarian strings for common display-switch actions (external only, built-in only, mirror, extend left/right, unchanged) and generic screen naming.
- **Important symbols/config:** Minimal catalog; direct mappings from `osdaction.cpp` and `utils.cpp`; no complex placeholders.
- **Dependencies:** OSD/display-switch logic in core KScreen components that react to hotkeys or quick layout actions.
- **Integration role:** Supplies concise action labels reused outside the full KCM UI, likely in OSD/shortcut-driven flows.
- **Risks:** Short imperative labels are high-visibility; small wording mistakes can invert meaning (“external only” vs “built-in only”).
- **Study notes:** Obsolete fuzzy OSD entries show terminology evolution; keep current active terms aligned with applet/KCM wording for consistency.

**[sources/desktop/kscreen/po/hu/plasma_applet_org.kde.kscreen.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/hu/plasma_applet_org.kde.kscreen.po)**
- **Purpose:** Hungarian translations for the Plasma KScreen applet (presentation mode status/action and quick screen layout section).
- **Important symbols/config:** Includes pluralized enforcement message with dual placeholders (`%2` app name + `%1` count) and context-tagged variants for reasons.
- **Dependencies:** Applet QML files (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`) and KDE pluralization rules.
- **Integration role:** Localizes quick-access tray UX for presentation-mode control and launching display settings.
- **Risks:** `PO-Revision-Date` is older than template creation date, so newly added source strings may be missing/stale; plural and placeholder order must remain correct to avoid broken runtime messages.
- **Study notes:** Verify update coverage against newer POT; review phrasing for “enforcing presentation mode” to keep actor/action clarity in Hungarian.

