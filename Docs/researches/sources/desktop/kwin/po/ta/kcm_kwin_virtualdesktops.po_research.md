# Research: sources/desktop/kwin/po/ta/kcm_kwin_virtualdesktops.po

Source group: `group-011187-c2f0b0d4dafe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/ta/kcm_kwin_effects.po`
- **Purpose:** Tamil localization for the KWin “Desktop Effects” KCM UI (`ui/Effect.qml`, `ui/main.qml`).
- **Important symbols/config:** Standard PO header (`Language: ta`, plural rule `nplurals=2`), active strings for effect metadata, configure button, “Get New…”, filtering unsupported effects.
- **Dependencies:** Consumed by KDE i18n runtime (`kde-format`) and KCM QML files.
- **Integration role:** Provides user-facing Tamil labels/tooltips in Effects settings; obsolete history (`#~`) shows prior UI wording.
- **Risks:** Contains only a small active set; if upstream added new strings after `PO-Revision-Date: 2023-06-11`, missing coverage is likely.
- **Study notes:** Compare against current POT to catch newly introduced effect-management strings.

### `sources/desktop/kwin/po/ta/kcm_kwin_scripts.po`
- **Purpose:** Tamil localization for KWin Scripts KCM (import/install/delete flows).
- **Important symbols/config:** Strings tied to `module.cpp` import/uninstall feedback and `ui/main.qml` actions.
- **Dependencies:** C++ backend (`module.cpp`) + QML frontend; `.kwinscript` file filter text is user-critical.
- **Integration role:** Localizes script lifecycle UX and error messaging.
- **Risks:** Marked `#, fuzzy` on `KWin Script (*.kwinscript)` indicates translation review needed; potential UI inconsistency for file picker text.
- **Study notes:** Reconcile fuzzy entries and verify success/error messages remain precise after backend changes.

### `sources/desktop/kwin/po/ta/kcm_kwin_virtualdesktops.po`
- **Purpose:** Tamil localization for Virtual Desktops KCM (layout, naming, navigation behavior).
- **Important symbols/config:** Model errors from `desktopsmodel.cpp`; rich UI controls in `ui/main.qml` (rows, add/rename/remove, wraparound, per-screen switching, animation/OSD timing).
- **Dependencies:** Compositor communication paths surfaced via localized error strings.
- **Integration role:** Drives clarity for desktop topology edits and conflict warning (“changed outside this app”).
- **Risks:** Semantic mistranslation risk: English “Switch desktops independently for each screen” appears translated with opposite meaning (“switch together”).
- **Study notes:** Prioritize semantic QA on behavior toggles, not just grammar.

### `sources/desktop/kwin/po/ta/kcm_kwindecoration.po`
- **Purpose:** Tamil localization for window decoration/theme KCM, titlebar button config, and apply tool CLI help/messages.
- **Important symbols/config:** `buttonsmodel.cpp` button names, `kwin-applywindowdecoration.cpp` operational messages, border size names from `utils.cpp`.
- **Dependencies:** QML UI + C++ model + standalone apply utility text.
- **Integration role:** Localizes both interactive settings UI and command-line feedback.
- **Risks:** Multiple untranslated (`msgstr ""`) entries, plus `fuzzy` entries around “Hide from Screenshots and Screen Recordings”; potential mixed-language UX in security-sensitive controls.
- **Study notes:** Audit empty/fuzzy entries first; also sanity-check source/message consistency (one string references “pointer theme” in window-decoration tool context).

### `sources/desktop/kwin/po/ta/kcm_kwinrules.po`
- **Purpose:** Tamil localization for the KWin window-rules editor (matching criteria, property enforcement modes, import/export, rule editing).
- **Important symbols/config:** Dense taxonomy in `rulesmodel.cpp` (matching, size/position, arrangement, appearance), strategy labels in `optionsmodel.cpp` (`Apply initially`, `Force`, `Remember`, etc.).
- **Dependencies:** Rules engine model + QML editor (`RulesEditor.qml`, `ValueEditor.qml`) + file dialogs.
- **Integration role:** Critical for correctly configuring per-window behavior and policy overrides.
- **Risks:** Several empty/fuzzy translations in high-impact explanatory tooltips (focus, geometry, restrictions). Misinterpretation here can cause incorrect rule behavior.
- **Study notes:** Treat this file as high-priority linguistic QA due to policy semantics and long instructional strings.

### `sources/desktop/kwin/po/ta/kcm_kwintabbox.po`
- **Purpose:** Tamil localization for task/window switcher (Alt+Tab) configuration and preview utility.
- **Important symbols/config:** `layoutpreview.cpp` CLI/help strings, `main.ui` filtering/sorting/shortcuts/visualization controls, delay/show-screen options.
- **Dependencies:** Tabbox config module + preview launcher + shortcut settings.
- **Integration role:** Localizes both user settings and preview tooling.
- **Risks:** Multiple untranslated strings (e.g., delay labels/tooltips, “Show on screen”), and fuzzy updates around “Peek at Desktop”/screen options.
- **Study notes:** Validate terminology consistency between tabbox, screen edges, and effects modules (all now use “Peek at Desktop”).

### `sources/desktop/kwin/po/ta/kcm_kwinxwayland.po`
- **Purpose:** Tamil localization for XWayland security/compatibility policy UI (keystroke/mouse listening and input-control permissions).
- **Important symbols/config:** Tiered security descriptions in `ui/main.qml` with explicit risk warnings.
- **Dependencies:** XWayland policy UI and allowed-app management page.
- **Integration role:** Communicates security tradeoffs for legacy X11 apps under Wayland.
- **Risks:** Most strings are untranslated (`msgstr ""`), including warning text; severe usability/security risk because users may not understand consequences.
- **Study notes:** Highest priority translation target due to security-impact messaging.

### `sources/desktop/kwin/po/ta/kcm_virtualkeyboard.po`
- **Purpose:** Tamil localization for virtual keyboard selection/show policy.
- **Important symbols/config:** Backend options (`None`, disable virtual keyboard) and UI policy modes in `ui/main.qml`.
- **Dependencies:** KCM virtual keyboard selector + input modality settings.
- **Integration role:** Controls when on-screen keyboard appears.
- **Risks:** File is stale (`PO-Revision-Date: 2022-01-30` vs POT 2026); new policy strings are untranslated/fuzzy.
- **Study notes:** Refresh from current POT and review modality wording (“Touch/Tablet/Mouse”) for precise behavior.

### `sources/desktop/kwin/po/ta/kcmkwincommon.po`
- **Purpose:** Shared Tamil localization for common KWin KCM components (effects categories and scripted config loader errors).
- **Important symbols/config:** Effect category labels in `effectsmodel.cpp`; package/metadata error messages in `genericscriptedconfig.cpp`.
- **Dependencies:** Reused by multiple KWin settings modules.
- **Integration role:** Provides common vocabulary and shared error text across modules.
- **Risks:** At least one untranslated runtime error (`Error loading widget from %1: %2`), causing mixed-language diagnostics.
- **Study notes:** Keep category terms stable to avoid cross-module terminology drift.

### `sources/desktop/kwin/po/ta/kcmkwinscreenedges.po`
- **Purpose:** Tamil localization for screen-edge/corner and touch-edge action settings.
- **Important symbols/config:** Action enumerations in `main.cpp`/`touch.cpp`, timing/barrier/snap behavior in `main.ui` and `touch.ui`.
- **Dependencies:** Edge trigger engine + touch gesture handling.
- **Integration role:** Localizes interaction model for hot corners/edges and swipe actions.
- **Risks:** Some pointer-terminology updates are marked fuzzy; inconsistent “cursor/pointer” wording may remain.
- **Study notes:** Verify consistency with newer UX language (“pointer”, “Peek at Desktop”) and with multi-screen barrier descriptions.

### `sources/desktop/kwin/po/ta/kcmkwm.po`
- **Purpose:** Tamil localization for core window behavior KCM (focus policy, titlebar/window mouse actions, movement/snap zones, advanced behavior, PiP options).
- **Important symbols/config:** Large UI surface across `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`, plus policy descriptions from `windows.cpp`.
- **Dependencies:** Core KWin window-management config stack; many enum-like action labels reused in combos.
- **Integration role:** Central localization for how users configure focus, raising, snapping, and mouse modifiers.
- **Risks:** Very large legacy file with multiple fuzzy and some untranslated/new strings (notably newer Picture-in-Picture labels); higher chance of semantic drift and outdated wording.
- **Study notes:** Prioritize QA on policy/tooltips and newly added PiP/focus strings; this module has high behavioral impact if misunderstood.

