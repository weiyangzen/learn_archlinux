# Research: sources/desktop/kwin/po/wa/kcm_kwin_virtualdesktops.po

Source group: `group-011222-2093e130851a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [kcm_kwin_virtualdesktops.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/wa/kcm_kwin_virtualdesktops.po)
- **Purpose:** Walloon (`wa`) localization for KWin Virtual Desktops KCM UI and compositor error messaging.
- **Important symbols/config:** PO header (`Language: wa`, plural rule `nplurals=2; plural=n != 1;`), contextual strings (`msgctxt`), pluralized desktop label (`msgid_plural "Desktop %1"`), many empty `msgstr`, several `#, fuzzy`.
- **Dependencies:** gettext/PO pipeline, KDE i18n (`kde-format`), source keys from `desktopsmodel.cpp` and `ui/main.qml`.
- **Integration role:** Supplies translated labels/tooltips/errors in System Settings virtual desktop module; fallback to English where untranslated.
- **Risks:** Old translation revision date (2010) vs recent POT date (2026) suggests drift; fuzzy/untranslated entries can degrade UX consistency; `%1` placeholders must remain intact.
- **Study notes:** Prioritize new strings around compositor errors, rename/apply/cancel actions, row/navigation settings.

### [kcm_kwindecoration.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/wa/kcm_kwindecoration.po)
- **Purpose:** Walloon localization for window decoration KCM, titlebar button editor, and `kwin-applywindowdecoration` CLI text.
- **Important symbols/config:** Button/action vocabulary from `declarative-plugin/buttonsmodel.cpp`; border-size labels from `utils.cpp`; many new UI strings blank/fuzzy; includes command-line help and runtime status/error strings.
- **Dependencies:** KDE i18n + QML UI (`ui/*.qml`) + C++ backend (`kcm.cpp`, CLI tool).
- **Integration role:** Affects both GUI configuration and terminal output when applying/listing KWin decoration themes.
- **Risks:** Mislocalized action labels (e.g., close/minimize/keep above) can cause operational mistakes; untranslated CLI diagnostics reduce usability; very old revision (2011) indicates stale coverage.
- **Study notes:** Validate high-impact strings first: apply success/failure text, “Hide from screenshots…” control, border-size options.

### [kcm_kwinrules.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/wa/kcm_kwinrules.po)
- **Purpose:** Walloon localization for KWin window rules editor (matching criteria, rule properties, import/export flow).
- **Important symbols/config:** Dense property taxonomy in `rulesmodel.cpp` (matching, size/position, arrangement/access, appearance/fixes), option semantics in `optionsmodel.cpp` (“Apply initially”, “Force temporarily”, etc.), many tooltip-heavy explanatory strings.
- **Dependencies:** KCM C++ models + QML editor (`ui/RulesEditor.qml`, `ui/ValueEditor.qml`, file dialogs), KDE KUIT markup (`kde-kuit-format`) for rich help text.
- **Integration role:** Critical for correctly understanding rule behavior and precedence in advanced per-window policy management.
- **Risks:** Stale revision (2009) with many untranslated modern properties (adaptive sync, tearing, screenshot hiding, etc.); mistranslating policy terms can invert behavior; KUIT markup and `%1` placeholders must be preserved.
- **Study notes:** Treat as high-priority localization debt due to complexity and user-impact of incorrect rule interpretation.

### [kcm_kwintabbox.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/wa/kcm_kwintabbox.po)
- **Purpose:** Walloon localization for task/window switcher (Alt+Tab) configuration and preview tooling.
- **Important symbols/config:** Strings from `main.ui` cover filtering scope (desktops/activities/screens/minimization), sorting, shortcuts, visualization, delay/screen target; `layoutpreview.cpp` includes preview CLI options and sample app names.
- **Dependencies:** Qt Widgets UI (`main.ui`), preview executable logic, shortcut settings backend.
- **Integration role:** Drives discoverability and correctness of window-switching behavior customization.
- **Risks:** Numerous untranslated/fuzzy UI labels reduce clarity in complex option matrix; old revision (2010) likely misses current feature semantics like “Peek at Desktop” entry behavior.
- **Study notes:** Verify consistency between “Main/Alternative” switcher profiles and shortcut labels to avoid user confusion.

### [kcmkwinscreenedges.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/wa/kcmkwinscreenedges.po)
- **Purpose:** Walloon localization for active screen edge/corner actions and touch-edge gestures.
- **Important symbols/config:** Action catalog in `main.cpp`/`touch.cpp` (KRunner, Overview, Grid, Present Windows variants, toggled switchers); timing and barrier controls in `main.ui` (activation delay, cooldown, corner/edge barriers, tiling triggers).
- **Dependencies:** KWin effects/action registry + Qt UI for pointer/touch edge configuration.
- **Integration role:** Maps user-triggered edge/corner gestures to workspace actions; critical for multi-monitor ergonomics.
- **Risks:** Empty translations on action names and explanatory labels can obscure behavior and lead to accidental triggers; revision age (2009) indicates substantial lag.
- **Study notes:** Focus on newly added actions and multi-screen barrier wording, since those are behaviorally subtle.

### [kcmkwm.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/wa/kcmkwm.po)
- **Purpose:** Walloon localization for core KWin window behavior module (focus policy, mouse/titlebar actions, movement/snap zones, advanced placement, PiP).
- **Important symbols/config:** Large settings surface from multiple UI files (`actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`); descriptive policy text in `windows.cpp`; many action enums (“Activate and raise”, “Do nothing”, maximize button actions).
- **Dependencies:** KConfig-bound KCM pages, KWin focus/placement internals, rich help strings (HTML/KUIT).
- **Integration role:** Primary localization layer for system-wide window interaction semantics.
- **Risks:** Translation inaccuracies here are high impact (can change perceived meaning of focus-stealing, activation, snapping, modifier-click actions); mixed fuzzy/empty entries and old revision (2011) imply reliability issues.
- **Study notes:** Audit terminology consistency across tabs (“focus/activation/raise/lower”), and ensure policy descriptions align with current KWin behavior text.

