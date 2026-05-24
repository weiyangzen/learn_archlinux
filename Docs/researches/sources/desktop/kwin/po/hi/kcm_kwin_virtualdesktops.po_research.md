# Research: sources/desktop/kwin/po/hi/kcm_kwin_virtualdesktops.po

Source group: `group-011026-af78b61e9357`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/kwin/po/hi/kcm_kwin_effects.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/hi/kcm_kwin_effects.po)
- **Purpose:** Hindi localization catalog for the KWin Effects KCM UI.
- **Important symbols/config:** Standard PO header (`Plural-Forms: nplurals=2; plural=(n!=1);`), `msgctxt` usage for button/tooltip semantics, source refs in `ui/Effect.qml` and `ui/main.qml`.
- **Dependencies:** KDE i18n runtime (KI18n/Gettext) and KWin QML UI files that consume these keys.
- **Integration role:** Supplies user-facing strings for effect browsing, configuration, and “Get New…” flow.
- **Risks:** All shown `msgstr` entries are empty, so Hindi users likely see fallback English; missing translations on filter options can reduce discoverability.
- **Study notes:** Low-volume file; quick win for completion and context-accurate translation.

## [sources/desktop/kwin/po/hi/kcm_kwin_scripts.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/hi/kcm_kwin_scripts.po)
- **Purpose:** Hindi translations for KWin Scripts management KCM (install/import/delete scripts).
- **Important symbols/config:** Placeholder-heavy messages (`%1`) for install/uninstall results; `msgctxt` clarifies placeholder meaning.
- **Dependencies:** `module.cpp` backend messages + `ui/main.qml` actions.
- **Integration role:** Localizes script lifecycle UX and error handling.
- **Risks:** Empty `msgstr` means import failures/success notices remain English; placeholder mishandling could break readability.
- **Study notes:** Validate newline-preserving error message (`Cannot import... \n %1`) when translating.

## [sources/desktop/kwin/po/hi/kcm_kwin_virtualdesktops.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/hi/kcm_kwin_virtualdesktops.po)
- **Purpose:** Hindi catalog for Virtual Desktops KCM.
- **Important symbols/config:** Very old revision metadata (2008) vs recent POT (2026-04-14); pluralized `Desktop %1`; multiple `#, fuzzy` markers.
- **Dependencies:** `desktopsmodel.cpp` compositor communication strings and `ui/main.qml` desktop grid/options UI.
- **Integration role:** Covers naming, add/remove/rename, wrap behavior, animation/OSD options.
- **Risks:** Staleness is high; fuzzy or outdated mappings (e.g., “Add Desktop” previously mapped incorrectly) can cause semantic errors.
- **Study notes:** Prioritize this file for modernization and fuzzy cleanup before release.

## [sources/desktop/kwin/po/hi/kcm_kwindecoration.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/hi/kcm_kwindecoration.po)
- **Purpose:** Hindi translations for window decoration settings (themes, titlebar buttons, border sizes).
- **Important symbols/config:** Large mixed catalog: declarative button model labels, CLI tool (`kwin-applywindowdecoration.cpp`) messages, QML config strings, many fuzzy/obsolete entries.
- **Dependencies:** QML (`ui/*.qml`), C++ helper/CLI, and utility string providers (`utils.cpp`).
- **Integration role:** Localizes both GUI KCM and command-line theme application feedback.
- **Risks:** Very old PO revision (2007) against 2026 POT; many untranslated/fuzzy strings; security/privacy-relevant text (“Hide from screenshots...”) needs precise wording.
- **Study notes:** Split review by domain: button labels, border size taxonomy, and CLI diagnostics.

## [sources/desktop/kwin/po/hi/kcm_kwinrules.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/hi/kcm_kwinrules.po)
- **Purpose:** Hindi localization for the KWin window rules editor (matching conditions + per-property enforcement modes).
- **Important symbols/config:** Dense option taxonomy from `optionsmodel.cpp` (`Apply initially`, `Force`, `Remember`, etc.); long rich-text tooltips with XML-like tags (`<nl/>`, `<interface>`, `<shortcut>`); many enum-like value labels in `rulesmodel.cpp`.
- **Dependencies:** `kcmrules.cpp`, `rulesmodel.cpp`, `optionsmodel.cpp`, and QML editor views (`ui/*.qml`).
- **Integration role:** Critical translation surface for advanced window behavior automation/import/export.
- **Risks:** Partial translation and fuzzy strings in a high-complexity UI can cause misconfiguration; placeholder/plural handling must remain exact.
- **Study notes:** Validate technical consistency of policy terms (focus, placement, compositing, layering) across all rule categories.

## [sources/desktop/kwin/po/hi/kcm_kwintabbox.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/hi/kcm_kwintabbox.po)
- **Purpose:** Hindi translations for task switcher (Alt+Tab) configuration.
- **Important symbols/config:** Old PO revision (2010) vs POT 2026; strings cover content filtering, shortcuts, visualization, delay, and preview tooling.
- **Dependencies:** `layoutpreview.cpp`, `main.cpp`, `main.ui`, `shortcutsettings.cpp`.
- **Integration role:** Localizes both configuration UI and switcher preview/shortcut labels.
- **Risks:** Many untranslated/new strings reduce usability for Hindi users; focus-policy warning text is important and currently untranslated.
- **Study notes:** Check consistency between “Main/Alternative” switcher profiles and shortcut labels.

## [sources/desktop/kwin/po/hi/kcm_kwinxwayland.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/hi/kcm_kwinxwayland.po)
- **Purpose:** Hindi localization for XWayland security/compatibility controls.
- **Important symbols/config:** Security-tiered options for keystroke listening, mouse-button listening, and pointer/keyboard control permissions; strong risk warnings.
- **Dependencies:** `ui/main.qml` only in this excerpt.
- **Integration role:** User-facing risk/compatibility guidance for legacy X11 app behavior under Wayland.
- **Risks:** All shown entries untranslated; this is security-critical text where misunderstanding can weaken system safety.
- **Study notes:** Translate warnings with high fidelity; preserve contrast between “most secure” and “least secure” choices.

## [sources/desktop/kwin/po/hi/kcm_virtualkeyboard.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/hi/kcm_virtualkeyboard.po)
- **Purpose:** Hindi strings for virtual keyboard enablement mode.
- **Important symbols/config:** Minimal set: provider choice (`None`) and trigger policy (`Never`, `With Touch and Tablet`, etc.).
- **Dependencies:** `kcmvirtualkeyboard.cpp` + `ui/main.qml`.
- **Integration role:** Localizes a compact but frequently used accessibility/input setting.
- **Risks:** Empty translations produce English fallback in a simple selector UI.
- **Study notes:** Verify wording aligns with backend behavior distinctions between touch-only and mouse-inclusive modes.

## [sources/desktop/kwin/po/hi/kcmkwincommon.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/hi/kcmkwincommon.po)
- **Purpose:** Shared Hindi strings reused across KWin KCMs (effect categories + generic scripted config errors).
- **Important symbols/config:** Category headers (`Accessibility`, `Window Management`, etc.) and package/metadata error diagnostics.
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`.
- **Integration role:** Common vocabulary layer that influences multiple modules’ consistency.
- **Risks:** Untranslated shared terms propagate broadly; metadata error strings are operationally important for troubleshooting.
- **Study notes:** Treat as terminology anchor file; align terms with per-KCM catalogs.

## [sources/desktop/kwin/po/hi/kcmkwinscreenedges.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/hi/kcmkwinscreenedges.po)
- **Purpose:** Hindi translations for active screen edges/corners and touch edge gestures.
- **Important symbols/config:** Action lists in `main.cpp`/`touch.cpp` (overview, grid, present windows variants) plus timing/barrier tuning in `main.ui`.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** Localizes gesture and pointer-edge behavior customization for multi-screen workflows.
- **Risks:** Old PO revision (2010) with newer POT; mixed translated/untranslated text and fuzzy entries may confuse edge-trigger semantics.
- **Study notes:** Confirm `%1 - <mode>` composed labels remain natural and unambiguous in Hindi.

## [sources/desktop/kwin/po/hi/kcmkwm.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/hi/kcmkwm.po)
- **Purpose:** Hindi localization for core window behavior KCM (focus, titlebar/window actions, movement/snap, advanced, PiP).
- **Important symbols/config:** Very large UI surface across `actions.ui`, `mouse.ui`, `focus.ui`, `advanced.ui`, `moving.ui`, `pip.ui`, plus explanatory HTML in `windows.cpp`.
- **Dependencies:** KCM UI forms + backend policy descriptions; many `kcfg_*` keys indicate direct config binding.
- **Integration role:** Central localization for interaction model choices (focus policy, click behavior, snapping, placement).
- **Risks:** POT (2026-05-12) ahead of PO revision (2021) implies drift; fuzzy entries and partially modernized terminology can mislead users configuring critical behavior.
- **Study notes:** Prioritize active (non-`#~`) strings, then normalize terminology across focus/raise/lower/activate actions.

