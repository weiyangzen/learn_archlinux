# Research: sources/desktop/kwin/po/fr/kcm_kwin_virtualdesktops.po

Source group: `group-011011-a65760a49ea9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/fr/kcm_animations.po`
- **Purpose:** French localization for the KWin Animations KCM (global animation speed and per-effect animation toggles).
- **Important symbols/config:** PO header (`Language: fr`, plural rule `nplurals=2`), UI keys from `ui/main.qml` and `ui/AnimationComboBox.qml`, context-rich entries (`@info:tooltip`, `Animation speed`).
- **Dependencies:** KDE i18n/ki18n pipeline, QML UI strings, gettext PO tooling (`Lokalize`).
- **Integration role:** Supplies runtime French labels/tooltips for animation controls and effect configuration entry points.
- **Risks:** Tooltip text around GTK behavior/security of expectations must stay accurate with upstream behavior; translation freshness risk as POT is 2026-04-23 while PO revision is 2025-05-04.
- **Study notes:** Verify semantic consistency of “Instant/Instantané(e)” across KWin modules and cross-check animation names with effect identifiers.

## FILE: `sources/desktop/kwin/po/fr/kcm_kwin_effects.po`
- **Purpose:** French localization for the Desktop Effects KCM list/filter/config UI.
- **Important symbols/config:** Strings in `ui/Effect.qml`, `ui/main.qml`; includes actions like `Get New…`, filter controls, unsupported-effects filtering.
- **Dependencies:** KWin effects model/UI, KDE store integration (“Get New…”), gettext contexts.
- **Integration role:** User-facing translation layer for browsing and configuring desktop effects.
- **Risks:** PO revision (2023-06-27) is much older than POT (2025-11-17), so missing/new strings are likely; archived obsolete strings indicate historical drift.
- **Study notes:** Audit for untranslated additions since 2023 and normalize punctuation style (`…` vs `...`) with KDE French conventions.

## FILE: `sources/desktop/kwin/po/fr/kcm_kwin_scripts.po`
- **Purpose:** French localization for KWin Scripts KCM (install/import/delete scripts, get-new flow, error/success notifications).
- **Important symbols/config:** `module.cpp` operational messages (import file filter `*.kwinscript`, install/uninstall outcomes), `ui/main.qml` actions.
- **Dependencies:** KWin script package handling, KNS “Get New…” path, error propagation from install service.
- **Integration role:** Localized messaging around script lifecycle operations and UI controls.
- **Risks:** Error strings with placeholders (`%1`) must remain precise for troubleshooting; potential mismatch between backend failure causes and translated phrasing.
- **Study notes:** Confirm terminology consistency for “script import/install” across KCMs and ensure quote style for script names is uniform.

## FILE: `sources/desktop/kwin/po/fr/kcm_kwin_virtualdesktops.po`
- **Purpose:** French localization for Virtual Desktops KCM (rows/layout, add/rename/remove, switching behavior, animation/OSD toggles).
- **Important symbols/config:** Pluralized desktop naming in `desktopsmodel.cpp`; compositor error strings; many controls in `ui/main.qml`.
- **Dependencies:** `desktopsmodel.cpp` backend, compositor communication, QML settings UI.
- **Integration role:** Provides translated controls and warning text for desktop topology and switching UX.
- **Risks:** Concurrency warning (“changed outside this settings application”) is critical and must remain unambiguous; outdated removed strings suggest long-term behavior changes.
- **Study notes:** Validate translations for “row/desktop/switching” against current KWin terminology and confirm OSD/animation labels align with other modules.

## FILE: `sources/desktop/kwin/po/fr/kcm_kwindecoration.po`
- **Purpose:** French localization for Window Decorations KCM plus CLI helper (`kwin-applywindowdecoration`).
- **Important symbols/config:** Button role labels (`buttonsmodel.cpp`), border size names (`utils.cpp`), titlebar customization UI, CLI status/error outputs.
- **Dependencies:** KWin decoration themes (Aurorae/etc.), QML config pages, command-line apply tool, package metadata.
- **Integration role:** Localizes both interactive settings and automation/CLI feedback for decoration theme management.
- **Risks:** One string appears semantically inconsistent (“applied pointer theme” in window decoration tool), likely upstream/source issue or translation carryover; security/privacy-sensitive wording for screenshot-hiding button must be exact.
- **Study notes:** Compare CLI text with English originals for correctness, especially theme-application outcomes and failure modes.

## FILE: `sources/desktop/kwin/po/fr/kcm_kwinrules.po`
- **Purpose:** French localization for the Window Rules KCM (rule matching, property policies, import/export, editor UI).
- **Important symbols/config:** Extensive options from `optionsmodel.cpp`, `rulesmodel.cpp`, `ui/RulesEditor.qml`, `ui/ValueEditor.qml`; many tooltips explain behavioral semantics.
- **Dependencies:** KWin rules engine, property models, QML editors/dialogs, file import/export (`*.kwinrule`).
- **Integration role:** Core localization for advanced per-window behavior tuning and rule authoring workflows.
- **Risks:** Highest semantic risk due to complex policy distinctions (“Apply initially/now/Remember/Force/Force temporarily”); mistranslation can cause unintended window behavior/security side effects.
- **Study notes:** Prioritize glossary validation for matching modes, focus policies, geometry overrides, and accessibility of long explanatory tooltips.

## FILE: `sources/desktop/kwin/po/fr/kcm_kwintabbox.po`
- **Purpose:** French localization for task switcher (Alt+Tab/tabbox) settings and layout preview tooling.
- **Important symbols/config:** `layoutpreview.cpp` preview CLI/help strings, `main.ui` filtering/sorting/shortcut/visualization options, `shortcutsettings.cpp` action names.
- **Dependencies:** Tabbox layouts/effects, shortcut subsystem, desktop effects availability.
- **Integration role:** Translates both KCM configuration and preview utility text for window switcher behavior.
- **Risks:** Focus-policy warning must stay clear since it impacts feature availability; screen/desktop/activity filtering labels can be confused if inconsistent.
- **Study notes:** Check consistency for “Current screen/desktop/application” and reverse/forward shortcut labels across all switcher variants.

## FILE: `sources/desktop/kwin/po/fr/kcm_kwinxwayland.po`
- **Purpose:** French localization for XWayland legacy app security-compatibility controls (keystroke listening, mouse button listening, input control permissions).
- **Important symbols/config:** Graduated security options in `ui/main.qml`, explicit risk warnings, allowed-apps management text.
- **Dependencies:** XWayland input forwarding/permission policy backend, KCM QML settings page.
- **Integration role:** Communicates security tradeoffs for legacy X11 compatibility in Wayland sessions.
- **Risks:** Security-critical wording; unclear translation could lead users to unsafe settings. Distinctions between modifier-only and unrestricted capture must be precise.
- **Study notes:** Validate threat-model language with upstream docs and keep warning tone consistent with KDE security UX.

## FILE: `sources/desktop/kwin/po/fr/kcm_virtualkeyboard.po`
- **Purpose:** French localization for virtual keyboard KCM visibility policy.
- **Important symbols/config:** Provider “None” option from `kcmvirtualkeyboard.cpp`; display policy modes in `ui/main.qml`.
- **Dependencies:** Virtual keyboard backend/provider enumeration, touch/tablet/mouse capability signaling.
- **Integration role:** Localized selection of when/if on-screen keyboard appears.
- **Risks:** Minimal scope but high UX impact if mode labels are ambiguous (especially mixed touch/tablet/mouse modes).
- **Study notes:** Confirm terminology for “touch/tablet” reflects actual device classes used by KWin input stack.

## FILE: `sources/desktop/kwin/po/fr/kcmkwincommon.po`
- **Purpose:** Shared French localization for common KWin KCM pieces, especially effects categories and scripted-config error reporting.
- **Important symbols/config:** `effectsmodel.cpp` category headers; `genericscriptedconfig.cpp` metadata/file error messages.
- **Dependencies:** Common KWin effects model, scripted configuration loader, package metadata (`metadata.json`).
- **Integration role:** Reusable translation base consumed by multiple KWin settings modules.
- **Risks:** Generic error strings are reused widely; ambiguity here degrades troubleshooting across modules.
- **Study notes:** Keep category naming synchronized with effects KCM and ensure metadata-path errors remain technically accurate.

## FILE: `sources/desktop/kwin/po/fr/kcmkwinscreenedges.po`
- **Purpose:** French localization for active screen edges/corners and touch-edge gestures KCM.
- **Important symbols/config:** Action enums (`main.cpp`, `touch.cpp`), timing/barrier settings in `main.ui`, touch gesture guidance in `touch.ui`.
- **Dependencies:** KWin edge activation engine, present windows/overview/grid effects, multi-screen barrier logic.
- **Integration role:** Localized control plane for edge-triggered actions and anti-crossing pointer barriers.
- **Risks:** Mislabeling edge/corner barriers or delays can cause accidental activation or perceived input bugs.
- **Study notes:** Verify action names match current effect names (“Overview”, “Grid”, “Present Windows”) and confirm units (`ms`, `px`, `%`) are clearly conveyed.

## FILE: `sources/desktop/kwin/po/fr/kcmkwm.po`
- **Purpose:** French localization for broad window behavior KCM (focus, titlebar/window actions, movement/snap zones, advanced placement, PiP behavior).
- **Important symbols/config:** Large UI surface from `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`; explanatory policy text in `windows.cpp`; tab labels in `main.cpp`.
- **Dependencies:** KWin core window policy engine (focus, raise/lower, placement), input action mapping, virtual desktop behavior, PiP settings.
- **Integration role:** Primary localization for core user-tunable KWin interaction model.
- **Risks:** Very high due to policy complexity and dense option matrices; small translation errors can significantly alter expected window-management behavior.
- **Study notes:** Build a terminology map for focus/activation/raise/lower/snap concepts and cross-check duplicated policy descriptions for internal consistency.

