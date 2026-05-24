# Research: sources/desktop/kwin/po/th/kcm_kwin_virtualdesktops.po

Source group: `group-011191-02d2a5179ca1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/th/kcm_kwin_effects.po`
- **Purpose:** Thai localization for the KWin Effects KCM UI (effect metadata, configure button, discovery/filter controls).
- **Important symbols/config:** `ui/Effect.qml` (`Author: %1`, `License: %2`, `Configure…`), `ui/main.qml` (`Get New…`, filter options, unsupported-effects toggle).
- **Dependencies:** KDE i18n (`kde-format`), gettext PO flow, QML IDs in the effects KCM.
- **Integration role:** Supplies Thai strings for effects browsing/configuration UI in System Settings.
- **Risks:** Limited string set; one obsolete string kept as `#~` indicates upstream UI churn.
- **Study notes:** Verify punctuation consistency (`…` vs `...`) and confirm unsupported-effects wording is clear in Thai UX context.

## FILE: `sources/desktop/kwin/po/th/kcm_kwin_scripts.po`
- **Purpose:** Thai localization for KWin Script management (install/import/delete paths).
- **Important symbols/config:** `module.cpp` import/uninstall success/error messages; `ui/main.qml` actions (`Install from File…`, `Get New…`, `Delete…`).
- **Dependencies:** KCM backend C++ (`module.cpp`) plus QML frontend, file filter `*.kwinscript`.
- **Integration role:** Localizes both file dialog flow and user-facing operation results.
- **Risks:** Runtime error placeholders (`%1`) must remain intact; mistranslation can break troubleshooting clarity.
- **Study notes:** Check newline-preserving message (`Cannot import... \n %1`) renders correctly in Thai.

## FILE: `sources/desktop/kwin/po/th/kcm_kwin_virtualdesktops.po`
- **Purpose:** Thai localization for Virtual Desktops KCM (layout, naming, navigation behavior, switching visuals).
- **Important symbols/config:** `desktopsmodel.cpp` error/status strings; `ui/main.qml` rows, add/rename/remove, wrap navigation, per-screen switching, animation/OSD timing.
- **Dependencies:** Compositor interaction messages imply KWin compositor API and model-backed QML UI.
- **Integration role:** Drives Thai UX for desktop topology and switching behavior settings.
- **Risks:** Very old PO revision (`2010`) vs recent POT (`2026`), many empty/fuzzy entries, likely incomplete Thai coverage.
- **Study notes:** High-priority candidate for `msgmerge`/retranslation pass; verify plural handling around `"Desktop %1"` and modern terminology consistency.

## FILE: `sources/desktop/kwin/po/th/kcm_kwindecoration.po`
- **Purpose:** Thai localization for window decoration/theme KCM and related CLI tool messaging.
- **Important symbols/config:** Titlebar button names (`buttonsmodel.cpp`), border size labels (`utils.cpp`), theme application CLI text (`kwin-applywindowdecoration.cpp`), QML config UI labels.
- **Dependencies:** KCM UI (QML), declarative plugin model, theme discovery/apply utility.
- **Integration role:** Localizes both interactive settings UI and command-line feedback for theme changes.
- **Risks:** Multiple untranslated/fuzzy strings in newly added features (e.g., screenshot-hiding button), plus one suspicious English source line (“pointer theme” in window-decoration tool) worth upstream review.
- **Study notes:** Validate terminology for new privacy-related controls and ensure border-size string set maps correctly to all enum values.

## FILE: `sources/desktop/kwin/po/th/kcm_kwinrules.po`
- **Purpose:** Thai localization for the KWin Window Rules editor (matching rules, property enforcement modes, import/export).
- **Important symbols/config:** `optionsmodel.cpp` rule modes (`Apply initially`, `Force`, `Remember`, etc.); `rulesmodel.cpp` extensive property catalog (position, size, focus, layering, opacity, activities, adaptive sync, tearing, screenshot hiding); QML editor/import/export strings.
- **Dependencies:** Strong coupling to rules engine models (`rulesmodel`, `optionsmodel`) and QML rule editor components.
- **Integration role:** Core localization for advanced per-window policy management.
- **Risks:** Large surface with many untranslated new entries and long tooltips; translation drift can mislead users on high-impact behavior (focus, shortcuts, geometry override).
- **Study notes:** Prioritize QA on tooltip-heavy policy semantics; verify `%1`/plural forms and property category grouping labels.

## FILE: `sources/desktop/kwin/po/th/kcm_kwintabbox.po`
- **Purpose:** Thai localization for task switcher (Alt+Tab/tabbox) configuration and layout preview tooling.
- **Important symbols/config:** `layoutpreview.cpp` preview CLI/options and sample app names; `main.ui` filtering/sorting/scope/shortcuts/visualization options; `shortcutsettings.cpp` action names.
- **Dependencies:** QWidget `.ui` forms, preview executable, shortcut settings backend.
- **Integration role:** Localizes both configuration UI and preview-related strings for window switch behavior.
- **Risks:** Old translation baseline (`2010`) with many blank/fuzzy modern strings (activities/screens/minimization/current-application paths).
- **Study notes:** Reconcile terminology between old “desktop-only” phrasing and modern multi-screen/activity model.

## FILE: `sources/desktop/kwin/po/th/kcm_virtualkeyboard.po`
- **Purpose:** Thai localization for virtual keyboard activation policy KCM.
- **Important symbols/config:** Backend option labels (`None`, disable message), QML selector and trigger modes (`Never`, touch/tablet/mouse combinations).
- **Dependencies:** KCM C++ options provider + QML selector UI.
- **Integration role:** Controls end-user labeling for input-modality-triggered virtual keyboard behavior.
- **Risks:** One fuzzy selector-label translation may not reflect updated semantics (“Show Virtual Keyboard:”).
- **Study notes:** Confirm Thai phrasing distinguishes “disabled entirely” vs “show policy by input type”.

## FILE: `sources/desktop/kwin/po/th/kcmkwincommon.po`
- **Purpose:** Shared Thai localization for common KWin KCM components (effect categories, scripted config loader errors).
- **Important symbols/config:** Effect category headers in `effectsmodel.cpp`; package/metadata/widget-load errors in `genericscriptedconfig.cpp`.
- **Dependencies:** Shared model/util code used across multiple KWin KCMs.
- **Integration role:** Central terminology source reused by several modules; error strings affect diagnosability.
- **Risks:** Missing translation for `Error loading widget from %1: %2` reduces Thai completeness for failure paths.
- **Study notes:** Because this is common/shared, terminology updates here have broad downstream impact; treat as glossary anchor.

## FILE: `sources/desktop/kwin/po/th/kcmkwinscreenedges.po`
- **Purpose:** Thai localization for active screen edges/corners and touch-edge gesture actions.
- **Important symbols/config:** Action list (`Peek at Desktop`, `KRunner`, `Overview`, `Grid`, present windows variants), edge behavior options (activation delay/cooldown, corner/edge barriers), mouse and touch instructions.
- **Dependencies:** `main.cpp` + `touch.cpp` action registries, QWidget `.ui` forms for desktop and touch configuration.
- **Integration role:** Localizes gesture/edge-trigger configuration affecting core navigation workflows.
- **Risks:** Many newly added strings untranslated; ambiguous translations around “edge/corner barrier” could confuse multi-monitor setups.
- **Study notes:** Validate consistency between pointer-based and swipe-based instruction texts; QA multi-screen terminology carefully.

## FILE: `sources/desktop/kwin/po/th/kcmkwm.po`
- **Purpose:** Thai localization for general KWin window behavior KCM (focus, titlebar/window actions, movement/snapping, advanced, PiP).
- **Important symbols/config:** Extensive `.ui` options across `actions.ui`, `mouse.ui`, `focus.ui`, `advanced.ui`, `moving.ui`, `pip.ui`; explanatory focus-policy text in `windows.cpp`.
- **Dependencies:** Mixed QWidget UI and backend docs/help text; multiple config keys (`kcfg_*`) for behavior policies.
- **Integration role:** High-coverage module for global window interaction model; translation quality directly affects usability of advanced behavior tuning.
- **Risks:** Old PO revision (`2010`) vs modern POT (`2026`), large fuzzy backlog, untranslated new labels (multiscreen, PiP, modern focus descriptions).
- **Study notes:** This file needs staged modernization: first fill blank critical controls, then harmonize legacy terms (focus/raise/snap) across all tabs.

