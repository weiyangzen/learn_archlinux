# Research: sources/desktop/kwin/po/fi/kcm_kwin_virtualdesktops.po

Source group: `group-011009-f5c5571213e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/fi/kcm_animations.po`
- **Purpose**: Finnish localization for KWin’s Animations KCM (global animation speed + per-effect toggles/configure actions).
- **Important symbols/config**: `Plural-Forms: nplurals=2`; UI keys from `ui/main.qml` and `ui/AnimationComboBox.qml`; tooltip explains GTK limitation with animation duration.
- **Dependencies**: KWin KCM QML IDs, KDE i18n runtime (`kde-format`, `kde-kuit-format`), translation tooling metadata (`Lokalize`).
- **Integration role**: Supplies localized labels/tooltips for animation policy controls shown in System Settings.
- **Risks**: POT is 2026-04-23 while PO revision is 2025-05-25; likely drift. GTK caveat text is long and nuance-sensitive.
- **Study notes**: Check if any new animation options added since PO revision are missing in Finnish.

## `sources/desktop/kwin/po/fi/kcm_kwin_effects.po`
- **Purpose**: Finnish strings for Desktop Effects KCM list/filter/download UI.
- **Important symbols/config**: `Get New…`, `Configure Filter`, `Exclude unsupported effects`; `ui/Effect.qml` author/license format block.
- **Dependencies**: Effect model metadata exposed by KWin + KNewStuff flow (“Get New…”).
- **Integration role**: Localizes effect browsing/management surface.
- **Risks**: PO revision (2023-07-04) is much older than POT (2025-11-17), suggesting untranslated new strings possible. Large obsolete block indicates churn.
- **Study notes**: Audit for missing active entries vs many `#~` obsolete items.

## `sources/desktop/kwin/po/fi/kcm_kwin_scripts.po`
- **Purpose**: Finnish localization for KWin Scripts KCM (install/import/delete scripts).
- **Important symbols/config**: `module.cpp` messages for import filter `*.kwinscript`, success/failure notifications, uninstall error; QML actions `Install from File…`, `Get New…`, `Delete…`.
- **Dependencies**: Script installation service/backend, file dialog filters, KNS for script discovery.
- **Integration role**: Bridges backend script lifecycle errors/success into localized UX.
- **Risks**: Import failure string is generic placeholder `%1`; quality depends on backend error clarity. POT 2025-11-17 vs PO 2024-10-16 indicates potential lag.
- **Study notes**: Validate Finnish wording for install vs import consistency in UI flows.

## `sources/desktop/kwin/po/fi/kcm_kwin_virtualdesktops.po`
- **Purpose**: Finnish localization for Virtual Desktops KCM (rows, naming, switching behavior, OSD/animation toggles).
- **Important symbols/config**: `desktopsmodel.cpp` compositor error strings; pluralized desktop naming (`Desktop %1`); options like wrap-around and per-screen switching.
- **Dependencies**: Compositor communication layer (`desktopsmodel.cpp`), QML controls, virtual desktop backend state.
- **Integration role**: Localizes both normal config UI and runtime conflict/error messaging.
- **Risks**: One active string appears untranslated (`Switch desktops independently for each screen` has empty `msgstr`), causing English fallback. External-change warning indicates state race risk in UX.
- **Study notes**: Prioritize filling untranslated active entries and re-check plural handling remains correct.

## `sources/desktop/kwin/po/fi/kcm_kwindecoration.po`
- **Purpose**: Finnish localization for Window Decorations KCM and `kwin-applywindowdecoration` CLI messages.
- **Important symbols/config**: Titlebar button names (including screenshot/recording privacy button), border-size labels, theme apply/list/resolve strings.
- **Dependencies**: Decoration themes (Aurorae), declarative plugin button model, theme config/apply tooling.
- **Integration role**: Covers both GUI customization and command-line status/error output.
- **Risks**: Several new privacy-related strings are untranslated (`msgstr ""`). One source string says “pointer theme” in a window-decoration tool path, possibly upstream text inconsistency.
- **Study notes**: Verify untranslated privacy-button strings; verify whether “pointer theme” text is intended or a source bug needing upstream report.

## `sources/desktop/kwin/po/fi/kcm_kwinrules.po`
- **Purpose**: Finnish localization for Window Rules KCM (matching criteria + per-property enforcement policies).
- **Important symbols/config**: Core policy verbs (`Apply initially`, `Force`, `Remember`, etc.), matching modes (`Exact`, `Substring`, `Regex`), large taxonomy of rule properties from `rulesmodel.cpp`.
- **Dependencies**: Rules model/options model, property detection flow, import/export `.kwinrule`.
- **Integration role**: Critical for advanced per-window behavior configuration and warnings/tooltips.
- **Risks**: Multiple `fuzzy` flags and some untranslated entries (`Match`, `Has parent window`, privacy string). This module is semantics-heavy; mistranslation can cause misconfiguration.
- **Study notes**: High-priority localization QA target; validate nuanced focus/geometry tooltip texts and newly added properties.

## `sources/desktop/kwin/po/fi/kcm_kwintabbox.po`
- **Purpose**: Finnish localization for Task Switcher (Alt-Tab/tabbox) KCM and preview helper.
- **Important symbols/config**: Sorting/filtering controls, shortcut labels, visualization options, preview app names, delay/screen selection controls.
- **Dependencies**: `main.ui`, `layoutpreview.cpp`, shortcut registration (`shortcutsettings.cpp`), desktop effects integration.
- **Integration role**: Localizes both configuration and preview/runtime naming for switching modes.
- **Risks**: Several active strings still empty or fuzzy (e.g., delay labels/tooltips, show-screen choices), leading partial English UI.
- **Study notes**: Reconcile newer “active/primary screen” terminology with existing Finnish screen-related wording for consistency.

## `sources/desktop/kwin/po/fi/kcm_kwinxwayland.po`
- **Purpose**: Finnish localization for XWayland security/compatibility KCM (keystroke/mouse listening and input-control permissions).
- **Important symbols/config**: Security-tier options (`Prohibited` → `Always allowed`), warnings about password/text exposure, allowed-apps control list.
- **Dependencies**: XWayland policy backend, permission prompts/list management UI.
- **Integration role**: Presents high-impact security decisions in user-facing terms.
- **Risks**: Several new strings untranslated/fuzzy around “Allowed apps” and control-of-pointer/keyboard list, which are security-critical and must be unambiguous.
- **Study notes**: Prioritize precise translation review for threat-model wording; mistranslation risk is high.

## `sources/desktop/kwin/po/fi/kcm_virtualkeyboard.po`
- **Purpose**: Finnish localization for Virtual Keyboard KCM (provider selection + auto-show policy).
- **Important symbols/config**: `None` provider, policy selector values (`Never`, touch/tablet/mouse modes).
- **Dependencies**: Virtual keyboard backend/provider enumeration, QML selector UI.
- **Integration role**: Localizes enabling/disabling behavior and trigger policy in input settings.
- **Risks**: PO revision is very old (2021) vs POT 2026; multiple new strings are untranslated/fuzzy.
- **Study notes**: Refresh entire file; likely significant delta from current upstream UI.

## `sources/desktop/kwin/po/fi/kcmkwincommon.po`
- **Purpose**: Shared Finnish strings for KWin effects/common KCM infrastructure.
- **Important symbols/config**: Effect category labels (`Accessibility`, `Appearance`, etc.), scripted config loader errors (`metadata.json` presence/validity).
- **Dependencies**: Effects model categorization and scripted package loading path.
- **Integration role**: Cross-module terminology baseline for effects-related UIs and load-time diagnostics.
- **Risks**: One active message has empty translation (`Error loading widget from %1: %2`), causing fallback in error paths.
- **Study notes**: Because this is common/shared, terminology consistency here propagates across multiple KCMs.

## `sources/desktop/kwin/po/fi/kcmkwinscreenedges.po`
- **Purpose**: Finnish localization for Screen Edges/Corners KCM (mouse-edge and touch-edge triggers, barriers, delays).
- **Important symbols/config**: Action catalog (`Peek at Desktop`, `Overview`, `Grid`, window switching toggles), edge/corner barrier controls, switch-on-edge policies.
- **Dependencies**: `main.cpp`, `touch.cpp`, Qt Designer UI files (`main.ui`, `touch.ui`), edge activation backend.
- **Integration role**: Localizes gesture/edge activation behavior controls and explanatory text.
- **Risks**: Some strings are fuzzy after “cursor”→“pointer” terminology updates; risk of inconsistent pointer wording across modules.
- **Study notes**: Do terminology pass for `cursor/pointer/osoitin` consistency in all input-related KCMs.

## `sources/desktop/kwin/po/fi/kcmkwm.po`
- **Purpose**: Finnish localization for core Window Behavior KCM (focus, titlebar/mouse actions, movement snapping, advanced placement, PiP).
- **Important symbols/config**: Extensive action enums across `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`; explanatory policy text from `windows.cpp`.
- **Dependencies**: KWin window-management config schema, multiple tabbed KCM pages, shortcut/action semantics shared with compositor behavior.
- **Integration role**: Central localization for day-to-day KWin behavior tuning.
- **Risks**: Very large and high-churn file; potential semantic drift despite recent PO revision. Complex explanatory strings are error-prone in translation maintenance.
- **Study notes**: Treat as glossary anchor for other KWin KCM files (focus, placement, raise/lower terms) to keep Finnish wording uniform.

