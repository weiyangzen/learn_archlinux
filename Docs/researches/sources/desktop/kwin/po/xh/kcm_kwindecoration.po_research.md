# Research: sources/desktop/kwin/po/xh/kcm_kwindecoration.po

Source group: `group-011224-370b770a39a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/xh/kcm_kwindecoration.po`
- **Purpose:** Xhosa localization catalog for KWin’s window-decoration KCM and related tooling (theme selection, titlebar buttons, border sizes, “Get New…” flow).
- **Important symbols/config:** Standard PO header (`Language: xh`, `Plural-Forms: nplurals=2; plural=n != 1;`), many `#, fuzzy` markers, context-bound entries (`msgctxt`) for UI labels/tooltips, and source anchors into `declarative-plugin/*`, `ui/*.qml`, `utils.cpp`, `kwin-applywindowdecoration.cpp`.
- **Dependencies:** KDE i18n/gettext pipeline, KWin decoration KCM QML UI, and `kwin-applywindowdecoration` CLI message strings.
- **Integration role:** Provides translated strings shown in System Settings > Window Decorations and related runtime/status messages when applying decoration themes.
- **Risks:** Very old translation revision date (2002) vs new POT (2026), many empty `msgstr` entries, and fuzzy translations likely causing English fallback or inaccurate labels.
- **Study notes:** Prioritize high-impact UI/actions first (Close/Minimize/Maximize/menu/help/screenshot-hiding); verify wording consistency with current titlebar behavior and security/privacy-related strings.

### `sources/desktop/kwin/po/xh/kcmkwm.po`
- **Purpose:** Xhosa localization for KWin “Window Behavior” control module (focus, titlebar/window mouse actions, movement/snap zones, advanced placement, picture-in-picture behavior).
- **Important symbols/config:** Dense mapping to `kcfg_*` options (e.g., `kcfg_CommandWindow*`, `kcfg_FocusStealingPreventionLevel`, `kcfg_Placement`, snap-zone settings); extensive `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui` coverage.
- **Dependencies:** Qt Designer `.ui` forms, KConfigXT-backed option keys, KWin behavior docs/tooltips embedded in UI strings.
- **Integration role:** Defines localized labels/tooltips for behavior policies users configure in System Settings; directly affects discoverability and correctness of window-management settings.
- **Risks:** Heavy fuzzy/partial translation plus stale 2002 revision can invert meaning on subtle behaviors (activate/raise/lower/focus policies), creating configuration mistakes.
- **Study notes:** Build a terminology pass for action verbs (`Activate`, `Raise`, `Lower`, `Move`, `Resize`) and focus-policy descriptions; keep consistency with shortcut/action names in core `kwin.po`.

### `sources/desktop/kwin/po/xh/kwin.po`
- **Purpose:** Main Xhosa translation catalog for KWin runtime: compositor/backend messages, debug console, user actions, virtual desktops, rules system, effects/plugins, and helper dialogs.
- **Important symbols/config:** Broad source coverage (`backends/*`, `debug_console*`, `helpers/*`, `plugins/*`, `rulesettings.kcfg`, `useractions.cpp`, `virtualdesktops.cpp`), many contextual strings (`msgctxt`) for shortcuts/actions, and rule-schema labels tied to KConfig entries.
- **Dependencies:** Core KWin subsystems (Wayland/X11/output management/input), Qt UI/QML assets, plugin KCMs, and KRunner/window-switcher integrations.
- **Integration role:** Supplies end-user and diagnostic text across nearly all KWin surfaces, including critical warnings/errors, action names, and keyboard shortcut labels.
- **Risks:** High untranslated volume and fuzzy legacy strings; stale translation metadata (2002) against 2026 templates; potential inconsistency across related actions (menu labels, shortcuts, window ops) harming UX and support/debugging clarity.
- **Study notes:** Triage by severity: error/permission/crash dialogs first, then core window actions/shortcuts, then plugin configuration pages; align terminology with `kcmkwm.po` and `kcm_kwindecoration.po` to avoid cross-module drift.

