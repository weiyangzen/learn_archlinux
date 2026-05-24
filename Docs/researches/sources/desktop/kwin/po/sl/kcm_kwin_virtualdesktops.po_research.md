# Research: sources/desktop/kwin/po/sl/kcm_kwin_virtualdesktops.po

Source group: `group-011154-2c679a96633a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/kwin/po/sl/kcm_animations.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/sl/kcm_animations.po)
- **Purpose:** Slovenian localization for KWin’s Animations KCM (global speed + per-effect animation selectors).
- **Important symbols/config:** `msgctxt` values like `Animation speed`, `@label:listbox`, `@info:tooltip`; KUIT markup (`<interface>…</interface>`) in explanatory tooltip.
- **Dependencies & integration role:** Consumed by KDE i18n/gettext at runtime by QML UI (`ui/main.qml`, `AnimationComboBox.qml`) to render translated labels/tooltips in System Settings.
- **Risks:** One visible spacing issue in translation (`onemogočileanimacije`) and tightly concatenated interface tags may reduce readability or render awkwardly.
- **Study notes:** `POT-Creation-Date` (2026-04-23) is newer than `PO-Revision-Date` (2025-04-25), suggesting potential untranslated/new upstream strings.

### FILE: [sources/desktop/kwin/po/sl/kcm_kwin_effects.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/sl/kcm_kwin_effects.po)
- **Purpose:** Slovenian strings for Desktop Effects KCM list/filter/configure flow.
- **Important symbols/config:** Effect metadata display (`Author: %1\nLicense: %2`), actions like `Get New…`, `Configure Filter`, `Exclude unsupported effects`.
- **Dependencies & integration role:** Used by QML (`ui/Effect.qml`, `ui/main.qml`) in KWin effects management UI and KNewStuff acquisition flow.
- **Risks:** `PO-Revision-Date` (2023-06-08) is significantly older than POT (2025-11-17); risk of stale or missing coverage. Many obsolete (`#~`) entries indicate UI churn.
- **Study notes:** Keep `%1/%2` and newline formatting exact; these are structured metadata strings.

### FILE: [sources/desktop/kwin/po/sl/kcm_kwin_scripts.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/sl/kcm_kwin_scripts.po)
- **Purpose:** Localization for KWin Scripts KCM, especially install/import/uninstall UX.
- **Important symbols/config:** File picker filter (`*.kwinscript`), import success/failure messages with `%1`, destructive action label `Delete…`.
- **Dependencies & integration role:** Bridges C++ backend (`module.cpp`) and QML UI (`ui/main.qml`) for script package lifecycle operations.
- **Risks:** Error messaging relies on placeholder preservation and line breaks; mistranslation can hide root causes from install service output.
- **Study notes:** POT is 2025-11-17 while PO revision is 2024-09-26; check if newly added strings remain untranslated.

### FILE: [sources/desktop/kwin/po/sl/kcm_kwin_virtualdesktops.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/sl/kcm_kwin_virtualdesktops.po)
- **Purpose:** Slovenian localization of Virtual Desktops KCM (layout, naming, switching options, compositor errors).
- **Important symbols/config:** Pluralized desktop naming (`msgid_plural` + `msgstr[0..3]`), toggles for wrap-around navigation/per-screen switching/OSD/animation.
- **Dependencies & integration role:** Used by `desktopsmodel.cpp` and QML editor UI; messages expose compositor communication/save failures to users.
- **Risks:** High sensitivity of plural forms and `%1` placeholders (`Desktop %1`, `%1 ms`); wrong form harms UX quality.
- **Study notes:** `PO-Revision-Date` equals the 2026-04-14 POT date, suggesting timely synchronization.

### FILE: [sources/desktop/kwin/po/sl/kcm_kwindecoration.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/sl/kcm_kwindecoration.po)
- **Purpose:** Localization for Window Decorations KCM and related CLI helper (`kwin-applywindowdecoration`).
- **Important symbols/config:** Titlebar button taxonomy (`Window menu`, `Minimize`, `Hide from screenshots...`), border-size labels (`utils.cpp`), theme apply/list messages.
- **Dependencies & integration role:** Feeds both QML config UI (`Buttons.qml`, `ConfigureTitlebar.qml`, `Themes.qml`) and command-line session theme apply tool.
- **Risks:** Large surface area and many long technical messages increase chance of subtle translation defects; some strings show spacing/word-join artifacts.
- **Study notes:** POT/PO both mid-May 2026, so localization is recent; still worth QA pass on long CLI diagnostics and KUIT-adjacent text.

### FILE: [sources/desktop/kwin/po/sl/kcm_kwinrules.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/sl/kcm_kwinrules.po)
- **Purpose:** Localization for KWin Window Rules editor (matching criteria + per-property override policies).
- **Important symbols/config:** Core policy verbs (`Apply initially`, `Force`, `Remember`, etc.), extensive property catalog (`Size & Position`, `Arrangement & Access`, `Appearance & Fixes`), many tooltip explanations with KUIT tags.
- **Dependencies & integration role:** Central to `rulesmodel.cpp`/`optionsmodel.cpp` and QML editors (`RulesEditor.qml`, `ValueEditor.qml`, import/export dialogs).
- **Risks:** High complexity and many `%1`/plural/KUIT strings make this file error-prone; mistranslation can change behavior semantics users pick.
- **Study notes:** POT is 2026-05-22 vs PO revision 2026-05-14, so upstream changed after translation update; likely delta to review.

### FILE: [sources/desktop/kwin/po/sl/kcm_kwintabbox.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/sl/kcm_kwintabbox.po)
- **Purpose:** Localization for Task Switcher (Alt+Tab/tabbox) configuration and preview tool.
- **Important symbols/config:** Switching modes (`Recently used`, `Stacking order`), filters (desktop/activity/screen/minimization), shortcut labels, visualization timing/screen targeting.
- **Dependencies & integration role:** Connected to Qt Widgets `.ui` forms, shortcut settings backend, and QML preview launcher.
- **Risks:** Dense configuration vocabulary; wrong translation of forward/reverse/current-app shortcuts can mislead keybinding setup.
- **Study notes:** POT and PO dates both 2026-04-14 indicate good currency.

### FILE: [sources/desktop/kwin/po/sl/kcm_kwinxwayland.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/sl/kcm_kwinxwayland.po)
- **Purpose:** Localization for XWayland security/compatibility controls (keystroke listening, mouse buttons, input control permissions).
- **Important symbols/config:** Security-tier radio options (`Prohibited` → `Always allowed`), “allowed apps” control list, explicit risk warnings.
- **Dependencies & integration role:** QML settings page for policy decisions affecting legacy X11 app behavior under Wayland.
- **Risks:** Security text must be precise; wording drift can cause users to underestimate password/keylogging/control risks.
- **Study notes:** POT 2026-05-05 and PO 2026-04-29 are close; check if final upstream warning text changed after PO revision.

### FILE: [sources/desktop/kwin/po/sl/kcm_virtualkeyboard.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/sl/kcm_virtualkeyboard.po)
- **Purpose:** Localization for selecting virtual keyboard backend and auto-show behavior.
- **Important symbols/config:** Option triad (`Never`, `With Touch and Tablet`, `With Touch, Tablet, and Mouse`) plus backend `None`.
- **Dependencies & integration role:** Used by C++ selector (`kcmvirtualkeyboard.cpp`) and QML dropdown in input settings.
- **Risks:** Small file but behavior-critical wording; ambiguity in trigger conditions (touch/tablet/mouse) can cause wrong expectation.
- **Study notes:** POT 2026-05-16 and PO same day; appears up-to-date.

### FILE: [sources/desktop/kwin/po/sl/kcmkwincommon.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/sl/kcmkwincommon.po)
- **Purpose:** Shared localization for common KWin KCM components (effect categories, scripted config loader errors).
- **Important symbols/config:** Category headers (`Accessibility`, `Window Management`, etc.), metadata/file-missing error strings for scripted configs.
- **Dependencies & integration role:** Cross-module common strings used by effects model and generic scripted config loading paths.
- **Risks:** Error strings are diagnostic; translation typo (`mepatpodatkov`) may reduce clarity during failure triage.
- **Study notes:** Shared catalogs deserve extra consistency checks since many KCMs inherit these labels.

### FILE: [sources/desktop/kwin/po/sl/kcmkwinscreenedges.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/sl/kcmkwinscreenedges.po)
- **Purpose:** Localization for screen-edge and corner actions (mouse edges + touch gestures).
- **Important symbols/config:** Action enum (`No Action`, `Lock Screen`, `Overview`, `Grid`, switchers), activation/reactivation delays, corner/edge barrier controls with `ms`, `%`, `px`.
- **Dependencies & integration role:** Used by both pointer-edge (`main.cpp`, `main.ui`) and touch-edge (`touch.cpp`, `touch.ui`) configuration flows.
- **Risks:** Spatial/temporal parameter labels must stay unambiguous; translation mistakes here directly affect usability on multi-monitor setups.
- **Study notes:** PO/POT dates match (2026-03-20), indicating fresh sync.

### FILE: [sources/desktop/kwin/po/sl/kcmkwm.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/sl/kcmkwm.po)
- **Purpose:** Large localization catalog for general KWin window behavior KCM (focus, titlebar/window actions, movement/snap, advanced placement, PiP).
- **Important symbols/config:** Extensive action matrices for click/middle/right/wheel on active/inactive/titlebar/frame; focus policies and stealing prevention levels; snap zones and placement policies.
- **Dependencies & integration role:** Backs multiple Qt Designer forms (`actions.ui`, `focus.ui`, `mouse.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) plus explanatory strings from `windows.cpp`.
- **Risks:** Very high translation-maintenance burden; semantic precision matters because strings map directly to behavior choices. Many obsolete entries suggest historical churn and potential drift.
- **Study notes:** POT (2026-05-12) newer than PO revision (2025-08-02), so this file is likely lagging and should be prioritized for update/QA.

