# Research: sources/desktop/kwin/po/sr@latin/kcm_kwin_virtualdesktops.po

Source group: `group-011173-dbb19f954d02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [kcm_kwin_scripts.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/sr@latin/kcm_kwin_scripts.po)
- **Purpose:** Serbian Latin localization for the KWin Scripts KCM (import/uninstall/install UI and “Get New” flow).
- **Important symbols/config:** PO header has `Language: sr@latin`, `Plural-Forms: nplurals=4`, KDE-specific markers (`X-Accelerator-Marker: &`, `X-Text-Markup: kde4`); source anchors include `module.cpp` and `ui/main.qml`.
- **Dependencies:** GNU gettext PO pipeline + KDE i18n extraction (`kde-format`, `msgctxt`, `%1` placeholders).
- **Integration role:** Supplies runtime UI strings for script management dialogs/buttons/tooltips in System Settings/KWin module.
- **Risks:** Very old `PO-Revision-Date` (2017) vs recent POT date (2025); several `fuzzy` and empty `msgstr` entries suggest partial/stale translation; placeholder and ellipsis consistency (`…`) must stay exact.
- **Study notes:** Prioritize unresolved/fuzzy strings around install/uninstall and new button labels; verify `%1` message formatting and context-specific wording.

## [kcm_kwin_virtualdesktops.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/sr@latin/kcm_kwin_virtualdesktops.po)
- **Purpose:** Serbian Latin localization for Virtual Desktops KCM (rows, add/rename/remove desktop, compositor save/load errors, switch animation/OSD options).
- **Important symbols/config:** Pluralized desktop naming (`Desktop %1` with `msgid_plural`), multiple `@action/@info` contexts, compositor-related error strings from `desktopsmodel.cpp`.
- **Dependencies:** gettext plural rules for Serbian; QML UI text in `ui/main.qml`; compositor-facing model messages.
- **Integration role:** Localizes both configuration controls and failure/warning messages when syncing desktop layout with compositor.
- **Risks:** PO revision is 2014 while POT is 2026; many new strings remain untranslated/`fuzzy`; plural handling for numbered desktop labels must be validated carefully.
- **Study notes:** Check warnings about external changes overwrite flow, and consistency of “virtual desktop(s)” terminology across singular/plural contexts.

## [kcm_kwindecoration.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/sr@latin/kcm_kwindecoration.po)
- **Purpose:** Serbian Latin localization for window decoration settings, titlebar button editor, border sizes, and CLI tool messaging (`kwin-applywindowdecoration`).
- **Important symbols/config:** Broad string surface across `buttonsmodel.cpp`, `kcm.cpp`, `kwin-applywindowdecoration.cpp`, `ui/*.qml`, `utils.cpp`; many newly added security/privacy button labels (“Hide from screenshots…”).
- **Dependencies:** KDE KCM/QML UI, decoration theme resolver/apply CLI path, gettext context handling.
- **Integration role:** Covers both GUI configuration and command-line user feedback for applying/listing decoration themes.
- **Risks:** Outdated translation base (2015 vs POT 2026); many untranslated/fuzzy entries; potential terminology drift (e.g., “Window menu” changed from older “Get New Decorations…” mapping); one string appears semantically inconsistent (“pointer theme” in window-decoration tool output), worth source-side audit.
- **Study notes:** Re-verify border-size vocabulary set from `utils.cpp`, and ensure long CLI diagnostic texts remain clear and technically accurate in Serbian Latin.

## [kcm_kwinrules.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/sr@latin/kcm_kwinrules.po)
- **Purpose:** Serbian Latin localization for KWin Window Rules editor (matching criteria, rule actions, property policies, import/export).
- **Important symbols/config:** Dense model-driven strings from `rulesmodel.cpp`/`optionsmodel.cpp`; rich tooltips with policy semantics (`Apply initially`, `Force`, `Do not affect`, etc.); many property categories (size/position, arrangement, appearance, access).
- **Dependencies:** gettext with heavy `msgctxt`, plurals, and KUIT markup (`kde-kuit-format`); QML editors (`RulesEditor.qml`, `ValueEditor.qml`, `OptionsComboBox.qml`).
- **Integration role:** Critical localization layer for advanced rule authoring workflow, including detection dialogs and explanations of behavioral consequences.
- **Risks:** High complexity + many new untranslated strings increase misconfiguration risk for end users; policy wording must be precise because it directly affects window behavior; placeholders and boolean/value editors are sensitive to mistranslation.
- **Study notes:** Focus review on long explanatory tooltips (focus stealing, geometry, shortcuts), then on enum/value labels to keep UI-model semantics aligned.

## [kcm_kwintabbox.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/sr@latin/kcm_kwintabbox.po)
- **Purpose:** Serbian Latin localization for task/window switcher (Alt+Tab) configuration, visualization, filtering, and shortcut naming.
- **Important symbols/config:** Includes preview tool CLI/help strings (`layoutpreview.cpp`), main module tabs/actions (`main.cpp`), and large `main.ui` option matrix (content/filter/sort/delay/screen targeting).
- **Dependencies:** gettext + Qt UI forms; ties into KWin tabbox effects and shortcut registration (`shortcutsettings.cpp`).
- **Integration role:** Controls user-facing text for both behavior settings and discoverability of switcher shortcuts/styles.
- **Risks:** PO revision 2016 vs POT 2026; multiple untranslated recent strings (e.g., delay/show screen/new style naming); terminology changes (“Peek at Desktop”) may be inconsistently propagated.
- **Study notes:** Validate new screen-selection and delay labels, and ensure “alternative” shortcut set names stay distinguishable from primary switching actions.

## [kcmkwinscreenedges.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/sr@latin/kcmkwinscreenedges.po)
- **Purpose:** Serbian Latin localization for screen-edge and touch-edge trigger actions, including activation timing and multi-screen barriers.
- **Important symbols/config:** Action list in `main.cpp`/`touch.cpp` (overview/grid/present windows/window switching), and config controls in `main.ui`/`touch.ui` (activation delay, cooldown, corner/edge barrier, tiling triggers).
- **Dependencies:** gettext + Qt Designer UI; integration with KWin effects/actions bound to edge gestures.
- **Integration role:** Presents actionable labels/tooltips for edge-trigger behavior, important for discoverability and accidental-trigger prevention.
- **Risks:** Some newer strings untranslated; old translation date (2018) vs POT 2026; wording precision matters for timing/barrier settings that users tune numerically.
- **Study notes:** Review consistency between pointer-based and swipe-based descriptions, and keep units (`ms`, `px`, `%`) exact and unambiguous.

## [kcmkwm.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/sr@latin/kcmkwm.po)
- **Purpose:** Serbian Latin localization for the main KWin Window Behavior module (focus, titlebar/window actions, movement, advanced, picture-in-picture).
- **Important symbols/config:** Very large UI surface across `actions.ui`, `mouse.ui`, `focus.ui`, `advanced.ui`, `moving.ui`, `pip.ui`, plus explanatory text from `windows.cpp`.
- **Dependencies:** gettext + Qt UI forms + KDE KCM settings keys (`kcfg_*` labels/tooltips).
- **Integration role:** Core localization for high-impact interaction policies (focus models, click/raise behavior, snap zones, placement, desktop activation policy).
- **Risks:** Old PO revision (2017) vs POT 2026 means broad staleness; many `fuzzy` conversions from older phrasing to newer wording; mistranslation here can cause users to pick unintended behavior (especially focus policies).
- **Study notes:** Prioritize policy-description correctness (`Focus under mouse` warnings, focus stealing levels, placement semantics), then normalize action verb style across click/wheel/titlebar contexts.

