# Research: sources/desktop/kwin/po/hr/kcm_kwin_virtualdesktops.po

Source group: `group-011030-7b89889c2cd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/hr/kcm_kwin_virtualdesktops.po`
- Purpose: Croatian localization for KWin Virtual Desktops KCM (desktop count/layout, navigation behavior, switching visuals, and compositor error messages).
- Important symbols/configuration: `Plural-Forms` for `hr`; many `msgctxt` UI contexts; source refs include `desktopsmodel.cpp` and `ui/main.qml`; several entries are marked `fuzzy`.
- Dependencies: KDE i18n/gettext PO loading; strings consumed by KCM backend (`desktopsmodel`) and QML frontend.
- Integration role: Provides localized labels/tooltips/warnings in System Settings for virtual desktop management.
- Risks: File revision is old (`PO-Revision-Date: 2010`) vs new template date (`2026-04-14`); many untranslated strings (`msgstr ""`) and fuzzy carryovers can cause mixed Croatian/English UI and incorrect wording.
- Study notes: Prioritize untranslated runtime warnings and action labels (`Add Desktop`, `Rename`, compositor errors); verify pluralized `Desktop %1` behavior and row/layout wording consistency.

## `sources/desktop/kwin/po/hr/kcm_kwindecoration.po`
- Purpose: Croatian localization for Window Decoration KCM, including titlebar button configuration, border sizes, and the `kwin-applywindowdecoration` CLI helper text.
- Important symbols/configuration: Button names from `declarative-plugin/buttonsmodel.cpp`; border size labels from `utils.cpp`; QML pages `ui/main.qml`, `ui/ConfigureTitlebar.qml`, `ui/Buttons.qml`; multiple `fuzzy` entries.
- Dependencies: KWin decoration KCM backend, declarative plugin models, QML UI, and KI18n translation runtime.
- Integration role: Localizes both graphical decoration settings and command-line feedback when applying/listing decoration themes.
- Risks: Many new strings untranslated; at least one fuzzy mismatch (`Window menu` mapped from old “Get New Decorations...” translation) indicates semantic drift; old PO revision (2011) vs POT 2026 increases regression risk.
- Study notes: Audit all fuzzy entries first, then untranslated titlebar/security-related options (e.g., hiding from screenshots) because they affect user trust and discoverability.

## `sources/desktop/kwin/po/hr/kcm_kwinrules.po`
- Purpose: Croatian localization for KWin Window Rules editor (matching conditions, per-window/app property enforcement, import/export flows).
- Important symbols/configuration: Core policy vocabulary in `optionsmodel.cpp` (`Apply initially`, `Remember`, `Force`, etc.); large property taxonomy in `rulesmodel.cpp` (matching, size/position, arrangement/access, appearance/fixes); QML editors (`RulesEditor.qml`, `ValueEditor.qml`, `OptionsComboBox.qml`).
- Dependencies: KWin rules backend/models, QML rule editor UI, `.kwinrule` import/export handling, KDE translation pipeline.
- Integration role: Critical for advanced per-window behavior control; strings explain nuanced semantics and side effects.
- Risks: High untranslated volume for tooltips/explanations; some pluralized entries still empty; old translation baseline (2011) against POT 2026-05-22 can mislead users configuring high-impact settings (focus, shortcuts, compositing, geometry).
- Study notes: Treat explanatory tooltip translations as high priority (they encode behavior contracts); validate terminology consistency for “focus protection/prevention,” “activities,” and “adaptive sync/tearing.”

## `sources/desktop/kwin/po/hr/kcm_kwintabbox.po`
- Purpose: Croatian localization for Alt+Tab/task switcher KCM (content filtering, sorting, shortcuts, visualization/effects, preview tooling).
- Important symbols/configuration: `layoutpreview.cpp` CLI options; `main.ui` controls for desktops/activities/screens/minimization filters; shortcut action labels in `shortcutsettings.cpp`; effect/delay/screen display options.
- Dependencies: KWin tabbox subsystem, QML switcher layouts, shortcut registration infrastructure, KDE i18n.
- Integration role: Localizes user-facing configuration of both primary and alternative window switchers.
- Risks: Numerous untranslated strings in modern UI sections (content/filter/shortcut headings), causing mixed-language configuration screens; fuzzy legacy mappings around desktop-related wording.
- Study notes: Verify consistency between “Peek at Desktop,” “Current application,” and “Alternative” switcher action names across UI and shortcut labels.

## `sources/desktop/kwin/po/hr/kcmkwinscreenedges.po`
- Purpose: Croatian localization for screen-edge/corner and touch-edge action configuration in KWin.
- Important symbols/configuration: Action enums in `main.cpp`/`touch.cpp` (`No Action`, `Overview`, `Grid`, task switching toggles); `kcfg_` options in `main.ui` for maximize/tiling triggers, delays, corner/edge barriers, desktop switching behavior.
- Dependencies: KWin edge-activation engine, touch gesture handling, KConfig-bound UI controls, KI18n.
- Integration role: Provides localized controls for edge-triggered workflows and multi-screen pointer barrier behavior.
- Risks: Many newer strings untranslated (barrier features, behavior labels), so important accessibility/usability settings may appear in English; old PO revision (2010) indicates substantial drift.
- Study notes: Focus on translating barrier/trigger semantics accurately, since small wording errors can lead to major interaction confusion on multi-monitor setups.

## `sources/desktop/kwin/po/hr/kcmkwm.po`
- Purpose: Croatian localization for the broad KWin window behavior KCM: focus policy, titlebar/window actions, movement/snap, advanced placement, and picture-in-picture placement.
- Important symbols/configuration: Extensive `kcfg_*` action mappings (`CommandWindow*`, `CommandAll*`, titlebar/maximize button actions), focus/placement policies (`kcfg_FocusStealingPreventionLevel`, `kcfg_Placement`, `kcfg_ActivationDesktopPolicy`), snap zones (`kcfg_BorderSnapZone`, etc.), PiP corner/margin settings.
- Dependencies: KWin options module backends, multiple Qt `.ui` forms (`focus.ui`, `actions.ui`, `mouse.ui`, `moving.ui`, `advanced.ui`, `pip.ui`), descriptive policy text in `windows.cpp`.
- Integration role: Central localization surface for core window-management behavior in Plasma System Settings.
- Risks: Very large file with mixed old/new terminology and many fuzzy entries; mistranslations here can directly alter user understanding of focus/raise/click behavior and lead to misconfiguration.
- Study notes: Prioritize policy-description blocks (`windows.cpp`, focus-stealing docs) and action verbs (raise/lower/activate/pass click), then normalize terminology across tabs for consistency.

