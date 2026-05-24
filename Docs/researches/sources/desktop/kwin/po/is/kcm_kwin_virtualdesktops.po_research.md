# Research: sources/desktop/kwin/po/is/kcm_kwin_virtualdesktops.po

Source group: `group-011046-8c092821dbf9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/is/kcm_animations.po`
- **Purpose:** Icelandic localization for KWin’s Animations KCM (global animation speed + per-effect animation selectors).
- **Important symbols/config:** `msgctxt`-scoped labels (`Animation speed`, `@info:tooltip`, group titles), plural form header `nplurals=2`.
- **Dependencies:** Strings map to `ui/main.qml` and `ui/AnimationComboBox.qml`; runtime uses KDE i18n in QML.
- **Integration role:** User-facing text for animation behavior, including GTK compatibility warning around “Instant”.
- **Risks:** Wording accuracy is important for behavior caveats; mistranslation can mislead users about cross-toolkit limitations.
- **Study notes:** Verify consistency of “Instant/Slow” terminology with related KWin modules.

## FILE: `sources/desktop/kwin/po/is/kcm_kwin_effects.po`
- **Purpose:** Localization for Desktop Effects listing/filtering KCM.
- **Important symbols/config:** “Get New…”, “Configure Filter”, “Exclude unsupported effects”, author/license tooltip text.
- **Dependencies:** `ui/main.qml`, `ui/Effect.qml`; KNewStuff integration implied by “Get New…”.
- **Integration role:** Controls discoverability/configuration language for effect plugins.
- **Risks:** `PO-Revision-Date` (2023) is much older than `POT-Creation-Date` (2025), so translation freshness may lag.
- **Study notes:** Check for missing newer strings not shown here and ensure outdated/obsolete entries (`#~`) are not relied on.

## FILE: `sources/desktop/kwin/po/is/kcm_kwin_scripts.po`
- **Purpose:** Localization for KWin Scripts KCM (import/install/remove scripts).
- **Important symbols/config:** Import flow strings in `module.cpp` (`*.kwinscript`, success/failure feedback), UI actions (“Install from File…”, “Get New…”, “Delete…”).
- **Dependencies:** C++ install/uninstall backend + QML frontend.
- **Integration role:** Communicates script lifecycle operations and error reporting.
- **Risks:** Error placeholders (`%1`) must remain intact; misplacement breaks diagnostics.
- **Study notes:** Validate translation tone for destructive action (“Delete…”) and consistency with other KCMs.

## FILE: `sources/desktop/kwin/po/is/kcm_kwin_virtualdesktops.po`
- **Purpose:** Localization for Virtual Desktops KCM (layout, naming, switching options, animations/OSD).
- **Important symbols/config:** Numbered desktop naming (`Desktop %1` pluralized), compositor error messages, rows/options toggles.
- **Dependencies:** `desktopsmodel.cpp` backend + `ui/main.qml`; compositor communication is user-visible.
- **Integration role:** Critical for desktop topology management UX and conflict warnings (“changed outside this app”).
- **Risks:** Ambiguous wording in overwrite warning could cause accidental config loss; many obsolete legacy strings indicate long evolution.
- **Study notes:** Review modern vs obsolete terminology (activities, shortcuts, animation names) for consistency.

## FILE: `sources/desktop/kwin/po/is/kcm_kwindecoration.po`
- **Purpose:** Localization for Window Decoration KCM and `kwin-applywindowdecoration` CLI.
- **Important symbols/config:** Titlebar button names, border size labels, theme apply/list messages, new “Hide from screenshots and screen recordings” feature text.
- **Dependencies:** QML UI, decoration plugin models, CLI helper; Aurorae/theme metadata resolution paths.
- **Integration role:** Bridges UI customization and command-line theme application feedback.
- **Risks:** Several `fuzzy`/unfinished-looking entries and at least one empty `msgstr` (new hide-from-screenshots string) can surface English fallback.
- **Study notes:** Prioritize cleanup of fuzzy strings around privacy-related button text and tooltips.

## FILE: `sources/desktop/kwin/po/is/kcm_kwinrules.po`
- **Purpose:** Localization for KWin Window Rules editor/import/export.
- **Important symbols/config:** Rule match modes, property apply modes (“Apply initially/Force/Remember”), large taxonomy of rule properties/categories.
- **Dependencies:** `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, QML editors/dialogs.
- **Integration role:** Core text for advanced per-window policy authoring and safety warnings.
- **Risks:** Multiple fuzzy/new items; some empty translations (e.g., `Match`, new privacy strings) and complex tooltips increase risk of user misconfiguration.
- **Study notes:** Audit untranslated/fuzzy entries first; this module is high complexity and heavily dependent on precise semantics.

## FILE: `sources/desktop/kwin/po/is/kcm_kwintabbox.po`
- **Purpose:** Localization for Task Switcher (Alt+Tab/tabbox) settings and preview tool.
- **Important symbols/config:** Main/Alternative profiles, filter dimensions (desktop/activity/screen/minimization), delay/effect/screen placement options.
- **Dependencies:** `layoutpreview.cpp`, `shortcutsettings.cpp`, `main.ui`.
- **Integration role:** Defines navigation behavior and shortcut naming users see in settings/shortcuts UI.
- **Risks:** Inaccurate terms around filtering/sorting can cause confusion in multi-screen/multi-activity workflows.
- **Study notes:** Verify consistency between preview labels and real switcher behavior names.

## FILE: `sources/desktop/kwin/po/is/kcm_kwinxwayland.po`
- **Purpose:** Localization for XWayland security/compatibility policy KCM.
- **Important symbols/config:** Keystroke listening levels, mouse-button listening, pointer/keyboard control permissions, allowed-apps dialog labels.
- **Dependencies:** QML UI; integrates with permission/policy backend for legacy X11 app behavior under Wayland.
- **Integration role:** Exposes sensitive security posture choices with explicit risk messaging.
- **Risks:** Several new strings are untranslated (empty `msgstr`), including allowed-apps control wording; this is high-risk due to security implications.
- **Study notes:** Prioritize complete translation and clarity review for warning text and permission scope descriptions.

## FILE: `sources/desktop/kwin/po/is/kcm_virtualkeyboard.po`
- **Purpose:** Localization for Virtual Keyboard KCM behavior selector.
- **Important symbols/config:** Provider “None” entries plus display policy options (“Never”, “With Touch and Tablet”, etc.).
- **Dependencies:** `kcmvirtualkeyboard.cpp` + `ui/main.qml`.
- **Integration role:** Controls when on-screen keyboard appears based on input modality.
- **Risks:** New UI options are currently untranslated (empty `msgstr`), likely causing mixed-language UI.
- **Study notes:** Fill missing options and ensure wording matches Plasma input-method terminology.

## FILE: `sources/desktop/kwin/po/is/kcmkwincommon.po`
- **Purpose:** Shared localization for common KWin KCM components (effects categories, scripted config errors).
- **Important symbols/config:** Effect category section headers, generic scripted config error messages for metadata/widget loading.
- **Dependencies:** Shared C++ code (`effectsmodel.cpp`, `genericscriptedconfig.cpp`) consumed by multiple KCMs.
- **Integration role:** Cross-module baseline vocabulary and shared failure messages.
- **Risks:** Any terminology drift here propagates across several settings modules.
- **Study notes:** Keep category naming synchronized with effect modules (`kcm_animations`, `kcm_kwin_effects`).

## FILE: `sources/desktop/kwin/po/is/kcmkwinscreenedges.po`
- **Purpose:** Localization for screen edge/corner and touch-edge trigger configuration.
- **Important symbols/config:** Action catalog (“Peek at Desktop”, “Overview”, “Grid”, etc.), delay/cooldown/barrier parameters, edge-desktop switching modes.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** Maps physical pointer/touch gestures to desktop/window-management actions.
- **Risks:** Parameter labels (delay/barrier distances) need precise language to avoid incorrect tuning by users.
- **Study notes:** Check coherence between mouse-edge and touch-edge action naming.

## FILE: `sources/desktop/kwin/po/is/kcmkwm.po`
- **Purpose:** Localization for broad KWin Window Behavior KCM (focus, titlebar/mouse actions, movement snap zones, advanced policies, PiP placement).
- **Important symbols/config:** Extensive action enums (click/middle/right/wheel), focus policies and prevention levels, placement/snap settings, maximize-button behaviors.
- **Dependencies:** Multiple UI forms (`actions.ui`, `focus.ui`, `mouse.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) plus explanatory strings in `windows.cpp`.
- **Integration role:** Primary text layer for core interaction model of KWin window management.
- **Risks:** Very high semantic density; mistranslations can materially alter user expectations. Old `#~` history suggests frequent behavior/UI changes.
- **Study notes:** Treat this as a canonical terminology source; align wording with `kcm_kwinrules` and `kcm_kwintabbox` for focus/activation concepts.

