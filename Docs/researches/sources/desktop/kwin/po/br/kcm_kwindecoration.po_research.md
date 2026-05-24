# Research: sources/desktop/kwin/po/br/kcm_kwindecoration.po

Source group: `group-010961-42f503d6a79c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/br/kcm_kwindecoration.po`

- **Purpose**: Breton localization catalog for KWin’s window decoration KCM (theme/border/titlebar button configuration) and the `kwin-applywindowdecoration` helper CLI text.
- **Important symbols/config**:
  - PO header shows `Project-Id-Version: kcmkwindecoration`, `Language: br`, plural rule `nplurals=2; plural=(n > 1);`.
  - Uses `msgctxt` for UI disambiguation and `kde-format`/`kde-kuit-format`.
  - Source coverage includes `declarative-plugin/buttonsmodel.cpp`, `ui/*.qml`, `utils.cpp`, and helper CLI messages.
  - Many entries are `#, fuzzy` or have empty `msgstr`.
- **Dependencies**: KDE i18n/gettext pipeline; consumed by KCM QML/C++ code and helper executable.
- **Integration role**: Supplies localized labels/tooltips for titlebar button editor, border size selector, “Get New…” flow, and decoration application feedback.
- **Risks**:
  - `PO-Revision-Date` is 2004 while POT is 2026: likely stale.
  - Incomplete translations can cause mixed English/Breton UI.
  - Fuzzy strings may carry outdated meaning after upstream UI changes.
- **Study notes**: Prioritize translating new security/privacy strings (“Hide from screenshots and screen recordings”) and ensure terminology consistency with other KWin PO files.

## `sources/desktop/kwin/po/br/kcm_kwinrules.po`

- **Purpose**: Breton localization for the KWin Rules KCM (per-window/per-app matching and behavior enforcement).
- **Important symbols/config**:
  - Header: `Project-Id-Version: kcmkwinrules`, POT date 2026-05-22, plural form for Breton.
  - High-density rule vocabulary in `rulesmodel.cpp` and action semantics in `optionsmodel.cpp` (`Apply initially`, `Force`, `Remember`, etc.).
  - UI strings cover import/export, property detection, editor placeholders, rule duplication/deletion.
  - Extensive `msgctxt` usage for tooltips and list semantics.
- **Dependencies**: KDE rule engine schema, KCM QML UI, and gettext catalogs.
- **Integration role**: Localizes the full rule authoring workflow, including matching strategy, placement/focus/compositing options, and safety warnings.
- **Risks**:
  - Many untranslated/fuzzy entries in critical explanatory tooltips can reduce user understanding.
  - Technical option names must remain consistent with `kwin.po` and rule `.kcfg` labels to avoid confusion.
  - Old obsolete entries (`#~`) increase maintenance noise.
- **Study notes**: Align terminology for “focus stealing prevention”, “ignore geometry”, and “skip taskbar/pager/switcher” across this file and core `kwin.po`.

## `sources/desktop/kwin/po/br/kcmkwm.po`

- **Purpose**: Breton localization for KWin window behavior settings module (focus policy, titlebar/window mouse actions, movement/snapping, advanced and PiP behavior).
- **Important symbols/config**:
  - Header indicates legacy module naming (`kcmkwm-1.1`) with modern POT date (2026-05-12).
  - Strings come mainly from Qt Designer forms: `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`, plus explanatory text from `windows.cpp`.
  - Key configuration concepts: focus policy variants, focus stealing levels, raise behavior, modifier key bindings, snap zones (`px`), and activation desktop policy.
- **Dependencies**: KConfigXT-backed UI controls, KCM runtime, gettext.
- **Integration role**: Provides localized UX for foundational window-management interaction settings used by daily desktop behavior.
- **Risks**:
  - Heavy fuzzy/untranslated presence in explanatory help text can make advanced settings hard to use correctly.
  - Accelerator markers (`&`) and click-action labels must stay coherent to prevent shortcut collisions or awkward UI.
  - Terminology drift versus newer KWin naming (legacy vs current module naming).
- **Study notes**: Validate clarity of focus-policy descriptions first; these are high-impact and easy to mistranslate semantically.

## `sources/desktop/kwin/po/br/kwin.po`

- **Purpose**: Main Breton localization catalog for KWin runtime, helpers, effects/plugins, debug console, user actions, Wayland/X11 backend messages, and rule schema labels.
- **Important symbols/config**:
  - Header: `Project-Id-Version: kwin`, POT date 2026-05-22.
  - Very broad source coverage: compositor/backends, ICC profile diagnostics, debug console event taxonomy, helper tools (`killer`, dialog helper), plugin KCM/config UIs, tabbox, virtual desktops, output management, user action names.
  - Includes `.kcfg` label strings for rules (`rulesettings.kcfg`, `rulebooksettingsbase.kcfg`), tying localization to persistent rule properties.
  - Many context-qualified action strings (`@action`, `@info`, `@item:inlistbox`).
- **Dependencies**: Core KWin runtime, KWayland/X11 paths, plugin system, KConfigXT, KRunner integration, gettext/KLocalizedString.
- **Integration role**: Central language layer for end-user window manager UX, diagnostics, notifications, shortcuts, and configuration semantics.
- **Risks**:
  - Large untranslated surface area can yield heavily mixed-language desktop behavior.
  - Safety-critical or troubleshooting messages (fullscreen/border warnings, not-responding dialogs, output config errors) need precise translation.
  - Terminology consistency across actions/shortcuts/rules is hard due to file size and legacy obsolete entries.
- **Study notes**: Triage by impact: user actions, crash/kill dialogs, output-management errors, and rule-property labels should be translated/validated before lower-priority effect config strings.

