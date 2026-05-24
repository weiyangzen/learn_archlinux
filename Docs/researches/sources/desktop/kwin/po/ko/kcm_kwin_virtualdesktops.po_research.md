# Research: sources/desktop/kwin/po/ko/kcm_kwin_virtualdesktops.po

Source group: `group-011068-885e87f30d25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/ko/kcm_animations.po`
- **Purpose:** Korean localization for KWin’s Animations KCM (global animation speed + per-effect animation selectors).
- **Important symbols/config:** `ui/main.qml` strings for speed (`Slow`, `Instant`), effect groups (`Desktop animations`), per-action listboxes, and GTK compatibility tooltip; `AnimationComboBox.qml` includes `None`.
- **Dependencies:** KWin KCM QML UI, KDE i18n (`kde-format`, `kde-kuit-format`), Lokalize workflow metadata.
- **Integration role:** Provides Korean labels/tooltips for animation settings surfaced in System Settings.
- **Risks:** Behavior-critical tooltip text (GTK limitation + Instant behavior) must stay semantically precise; mistranslation could mislead expectation.
- **Study notes:** File appears current (POT 2026-04, recent PO revision 2025-06); good baseline terminology consistency for animation-related modules.

## FILE: `sources/desktop/kwin/po/ko/kcm_kwin_effects.po`
- **Purpose:** Korean localization for Desktop Effects KCM list/filter UI.
- **Important symbols/config:** `Get New…`, `Configure Filter`, `Exclude unsupported effects`, author/license display in `Effect.qml`.
- **Dependencies:** Effects model/UI in KWin; KDE “Get New” integration text conventions.
- **Integration role:** Localizes effect browsing/discovery/compatibility filtering interface.
- **Risks:** PO is older (`PO-Revision-Date: 2023-07`) versus newer POT (`2025-11`), increasing chance of missing/new untranslated strings.
- **Study notes:** Many `#~` obsolete strings indicate UI evolution; only non-obsolete entries are active runtime content.

## FILE: `sources/desktop/kwin/po/ko/kcm_kwin_scripts.po`
- **Purpose:** Korean localization for KWin Scripts KCM including import/install/delete flows.
- **Important symbols/config:** `module.cpp` import dialog filter (`*.kwinscript`), success/failure messages with `%1`; QML actions `Install from File…`, `Get New…`, `Delete…`.
- **Dependencies:** KWin script installer service and QML frontend; error propagation placeholders.
- **Integration role:** User-facing script lifecycle management text.
- **Risks:** Install/uninstall error messages are operationally important; placeholder handling must remain intact.
- **Study notes:** Revision is relatively recent (2024-12) and aligned with 2025 POT.

## FILE: `sources/desktop/kwin/po/ko/kcm_kwin_virtualdesktops.po`
- **Purpose:** Korean localization for Virtual Desktops KCM (count/layout/navigation/OSD/animation options).
- **Important symbols/config:** `desktopsmodel.cpp` default naming (`Desktop %1`), compositor error messages, QML controls for rows/add/rename/remove/wrap-around/per-screen switching/OSD duration.
- **Dependencies:** `desktopsmodel.cpp` compositor IPC path, QML settings UI, plural handling (`nplurals=1` Korean).
- **Integration role:** Localizes both normal configuration and conflict/error states (external changes warning).
- **Risks:** Compositor error strings and overwrite warning are high-impact; clarity affects recovery behavior.
- **Study notes:** Up-to-date translation metadata (PO revision 2026-04) suggests strong maintenance.

## FILE: `sources/desktop/kwin/po/ko/kcm_kwindecoration.po`
- **Purpose:** Korean localization for Window Decoration KCM + CLI helper (`kwin-applywindowdecoration`).
- **Important symbols/config:** Titlebar button names from `buttonsmodel.cpp`; border size labels from `utils.cpp`; theme apply/list/error CLI strings; QML for titlebar button config and “Get New…”.
- **Dependencies:** KWin decoration plugins/themes (Aurorae), declarative plugin models, KCM QML UI, command-line apply utility.
- **Integration role:** Bridges localization across GUI settings and scripted/CLI theme operations.
- **Risks:** At least one untranslated active string (`Hide from screenshots and screen recordings` has empty `msgstr`); several `#, fuzzy` entries indicate potentially stale/approximate translations for new privacy wording.
- **Study notes:** This file is broad and historically layered; review fuzzy + empty entries first for release quality.

## FILE: `sources/desktop/kwin/po/ko/kcm_kwinrules.po`
- **Purpose:** Korean localization for Window Rules KCM (match criteria + property enforcement semantics + import/export).
- **Important symbols/config:** `optionsmodel.cpp` rule policy modes (`Apply initially`, `Remember`, `Force`, etc.); `rulesmodel.cpp` large property taxonomy (matching, geometry, arrangement, appearance, focus/security flags); editor/import/export strings in QML.
- **Dependencies:** Rules model/options model C++ backend, QML rule editor, file format (`*.kwinrule`), KWin window metadata detection.
- **Integration role:** Core localization for advanced per-window policy engine in KWin settings.
- **Risks:** Semantics are dense; mistranslation can invert behavior (e.g., focus stealing, ignore geometry, global shortcuts). Also one visible untranslated UI string (`Select File`) remains English.
- **Study notes:** High-complexity domain file; best candidate for terminology glossary cross-check and QA screenshots.

## FILE: `sources/desktop/kwin/po/ko/kcm_kwintabbox.po`
- **Purpose:** Korean localization for Alt+Tab/task switcher KCM (main + alternative switchers, filters, visualization, shortcuts).
- **Important symbols/config:** `main.ui` groups for content/filter/shortcuts/visualization; `layoutpreview.cpp` preview CLI/help text and sample app names; `shortcutsettings.cpp` command names for forward/reverse and current-app variants.
- **Dependencies:** Tabbox effect/layout system, QML/Qt UI, global shortcut infrastructure.
- **Integration role:** Localizes task-switching behavior configuration and preview tooling.
- **Risks:** Shortcut/action names must be consistent with KGlobalAccel to avoid user confusion in shortcut settings.
- **Study notes:** Translation is recent (2026-04) and appears functionally complete for active strings.

## FILE: `sources/desktop/kwin/po/ko/kcm_kwinxwayland.po`
- **Purpose:** Korean localization for XWayland security-compatibility controls (keystroke/mouse listening and input-control permissions).
- **Important symbols/config:** Progressive security options (`Prohibited` → modifier-only → broader shortcuts → `Always allowed`), pointer/keyboard control section, “See Allowed Applications…” flow.
- **Dependencies:** XWayland permission policy UI, allowed-apps list backend, KCM QML.
- **Integration role:** Presents security posture choices for legacy X11 app interoperability under Wayland.
- **Risks:** Multiple fuzzy or untranslated active entries (e.g., `See Allowed Applications…`, allowed-apps warning text, window title, revoke tooltip). This is security-sensitive text; ambiguity is high risk.
- **Study notes:** Prioritize full translation + wording QA here before release due to direct security implications.

## FILE: `sources/desktop/kwin/po/ko/kcm_virtualkeyboard.po`
- **Purpose:** Korean localization for Virtual Keyboard KCM (provider selection + display behavior policy).
- **Important symbols/config:** `kcmvirtualkeyboard.cpp` provider fallback (`None`); new QML selector `Show Virtual Keyboard:` with mode options (`Never`, `With Touch and Tablet`, `With Touch, Tablet, and Mouse`).
- **Dependencies:** Virtual keyboard backend/provider discovery and KCM QML frontend.
- **Integration role:** Localizes input-method visibility behavior in Plasma session settings.
- **Risks:** File is stale (`PO-Revision-Date: 2021`) vs POT 2026; several new active strings are fuzzy/untranslated (empty `msgstr`), likely causing English leakage.
- **Study notes:** Needs refresh pass; this file shows clear version drift.

## FILE: `sources/desktop/kwin/po/ko/kcmkwincommon.po`
- **Purpose:** Shared Korean localization for common KWin effect infrastructure.
- **Important symbols/config:** `effectsmodel.cpp` category headers (Accessibility, Appearance, Focus, etc.); `genericscriptedconfig.cpp` package metadata/loader error strings.
- **Dependencies:** Shared effects model and scripted config loader used by multiple KCMs/effects.
- **Integration role:** Central vocabulary layer reused across effect-related settings pages.
- **Risks:** Loader error strings are diagnostic-critical; must preserve `%1/%2` placeholders and causality.
- **Study notes:** Compact but foundational; good candidate to harmonize category naming across other PO files.

## FILE: `sources/desktop/kwin/po/ko/kcmkwinscreenedges.po`
- **Purpose:** Korean localization for Active Screen Edges/Corners and touch-edge gesture KCM.
- **Important symbols/config:** Action catalog in `main.cpp`/`touch.cpp` (Peek, Lock, KRunner, Present Windows variants, Overview, Grid, switcher toggles); timing/barrier settings in `main.ui` (`activation delay`, `reactivation delay`, corner/edge barriers, px/ms units).
- **Dependencies:** KWin edge-trigger subsystem, touch gesture mapping, multi-screen pointer barrier behavior.
- **Integration role:** Localizes trigger/action mapping and tuning parameters for edge interactions.
- **Risks:** Terminology mismatch between “Peek at Desktop” Korean translation variants may confuse users; barrier descriptions must remain precise for multi-monitor behavior.
- **Study notes:** Up-to-date revision; active set appears complete.

## FILE: `sources/desktop/kwin/po/ko/kcmkwm.po`
- **Purpose:** Korean localization for classic Window Behavior KCM (focus, titlebar/window actions, movement/snapping, advanced policies, PiP placement).
- **Important symbols/config:** Extensive UI in `actions.ui`, `focus.ui`, `mouse.ui`, `moving.ui`, `advanced.ui`, `pip.ui`; policy enumerations for focus stealing prevention, placement modes, maximize-button click behavior; explanatory text in `windows.cpp`.
- **Dependencies:** KWin core window-management behavior settings, Qt Designer `.ui` forms, KCM tab structure (`main.cpp`).
- **Integration role:** Main user-facing policy layer for mouse/focus/window interaction semantics.
- **Risks:** Very high semantic density; incorrect translation can alter perceived policy meaning. Some historical complexity and legacy options increase regression risk during updates.
- **Study notes:** Translation is relatively recent (2025-10) and broad; prioritize consistency checks against `kcm_kwinrules.po` for shared terms (focus, placement, raise/lower, opacity).

