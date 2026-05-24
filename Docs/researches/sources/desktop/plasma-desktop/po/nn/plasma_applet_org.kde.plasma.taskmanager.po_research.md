# Research: sources/desktop/plasma-desktop/po/nn/plasma_applet_org.kde.plasma.taskmanager.po

Source group: `group-012183-0ba7baf8c0e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/nn/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Norwegian Nynorsk localization for the “Show Desktop / Minimize All” Plasma applet UI.
- **Important symbols/configuration:** Header metadata (`Language: nn`, `Plural-Forms`, `X-Environment: kde`); strings tied to `main.qml`, `MinimizeAllController.qml`, `PeekController.qml`; one `#, fuzzy` entry for accessible label.
- **Dependencies:** KDE gettext pipeline; QML UI components referenced in source comments.
- **Integration role:** Supplies runtime labels/tooltips/accessibility text for minimize/restore and “peek at desktop” behaviors.
- **Risks:** Fuzzy entry may be excluded or stale; small context shifts (active indicator vs status wording) can degrade accessibility clarity.
- **Study notes:** Verify toggle-pair consistency (`Minimize`/`Restore`, `Peek`/`Stop Peeking`) and accessibility phrasing.

## `sources/desktop/plasma-desktop/po/nn/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Large NN translation catalog for Task Manager applet (panel tasks, previews, media controls, context menus, config pages).
- **Important symbols/configuration:** Strings span `backend.cpp` and many QML files (`ConfigAppearance`, `ConfigBehavior`, `ContextMenu`, `Task`, `ToolTipInstance`); pluralized entries; many `msgctxt` annotations for UI role; multiple `#, fuzzy` entries; several untranslated `msgstr ""` (notably newer audio/volume/scrolling/hide-from-screencast related strings).
- **Dependencies:** Task Manager backend + QML UI, KWin/compositor capabilities, activity/desktop concepts, media/session integration.
- **Integration role:** Localizes nearly all interactive text in task buttons, grouped task behavior, recents actions, and window/media context actions.
- **Risks:** High regression surface due size and feature churn; fuzzy/empty translations can fall back to English and create inconsistent UX; terminology consistency risk across similar actions.
- **Study notes:** Prioritize auditing new feature strings (audio indicator, scroll behavior, screencast hiding), then re-check context-sensitive menu actions with accelerators.

## `sources/desktop/plasma-desktop/po/nn/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** NN localization for Trash applet status and menu actions.
- **Important symbols/configuration:** Core states (`Emptying…`, item count plural, `Empty`), menu actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies:** `main.qml` widget UI and gettext plural handling.
- **Integration role:** User-facing status text for trash count/emptying and right-click menu.
- **Risks:** Low complexity; main risk is subtle distinction between status “Empty” and action “Empty”.
- **Study notes:** Confirm noun/verb differentiation stays clear in NN across compact panel contexts.

## `sources/desktop/plasma-desktop/po/nn/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** NN localization for Window List applet and its configuration UI.
- **Important symbols/configuration:** Config group (`General`), active-app display mode, open-on-hover delay (`ms` plural), filtering scope (desktop/activity/screen/minimized), sorting modes; several fuzzy and many empty translations.
- **Dependencies:** `config.qml`, `ConfigGeneral.qml`, `main.qml`; panel orientation logic implied by usage tips.
- **Integration role:** Localizes window-list behavior controls and empty-state/title text.
- **Risks:** Significant untranslated coverage (`msgstr ""`) means mixed-language UI; fuzzy entries may be stale after source wording updates.
- **Study notes:** Fill empty strings first (especially controls and sort modes), then validate panel-orientation/usagetip wording.

## `sources/desktop/plasma-desktop/po/nn/plasma_runner_keys.po`
- **Purpose:** NN localization for KRunner “keys” runner (shortcut search/lookup).
- **Important symbols/configuration:** Usage-tip query description and `%1 - %2` formatting pattern.
- **Dependencies:** `keysrunner.cpp`, KRunner runner framework, placeholder substitution.
- **Integration role:** Explains runner behavior and formats result labels combining action/app.
- **Risks:** Low; format placeholder order must remain correct.
- **Study notes:** Verify query token `:q:` semantics are understandable for localized help text.

## `sources/desktop/plasma-desktop/po/nn/plasma_runner_kwin.po`
- **Purpose:** NN localization for KRunner action opening KWin debug console.
- **Important symbols/configuration:** Two strings: action title and descriptive sentence in `kwin-runner.cpp`.
- **Dependencies:** KRunner + KWin debug console integration.
- **Integration role:** Enables discoverable localized command/action text for window-manager debugging.
- **Risks:** PO revision is very old (`2016`) vs newer POT date; wording may lag current UI terminology.
- **Study notes:** Revalidate terminology around “debug console” against current KWin wording.

## `sources/desktop/plasma-desktop/po/nn/plasma_runner_plasma-desktop.po`
- **Purpose:** NN localization for runners opening Plasma/KWin interactive consoles, including keyword commands.
- **Important symbols/configuration:** Keywords (`desktop console`, `wm console`, `... :q:`), action titles, and descriptions for script-path launching.
- **Dependencies:** `plasma-desktop-runner.cpp`, KRunner keyword matching, interactive console endpoints.
- **Integration role:** Localized discoverability for developer-oriented console commands from launcher.
- **Risks:** Old translation revision (`2015`) can drift from current command UX; mixed localized/non-localized keywords may impact discoverability.
- **Study notes:** Decide whether keywords should remain English for command compatibility while localizing descriptions.

## `sources/desktop/plasma-desktop/po/nn/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Broad NN localization for Plasma shell desktop package: activities UI, widget explorer, configuration dialogs, panel settings, lock screen, edit mode.
- **Important symbols/configuration:** Very wide QML surface under `contents/...`; heavy `msgctxt` use for accessibility/tooltips/actions; many fuzzy markers; some currently empty translations (for newer strings like margins separator, opacity support tooltip, media “No title/No media playing”, etc.).
- **Dependencies:** Plasma shell QML stack, activity manager, panel configuration subsystem, widget management, lockscreen components.
- **Integration role:** Core language layer for major shell UX flows and accessibility labels across desktop/panel/lockscreen.
- **Risks:** Highest impact file: missing/stale strings affect central UX; accessibility-specific contexts are easy to mistranslate; frequent upstream string churn likely.
- **Study notes:** Triage by user impact: lockscreen/panel settings/accessibility first, then widget explorer and activity management; review fuzzy entries in high-frequency dialogs.

## `sources/desktop/plasma-desktop/po/nn/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** NN localization for panel toolbox entry points.
- **Important symbols/configuration:** Accessible name/description for “Configure Panel…” and opening panel config UI in `contents/ui/main.qml`.
- **Dependencies:** Panel toolbox QML and accessibility metadata.
- **Integration role:** Localizes compact toolbox affordance, mainly for accessibility and assistive descriptions.
- **Risks:** Very small file but old PO revision (`2022`) vs newer POT; accessible descriptions may not reflect current UI wording.
- **Study notes:** Confirm accessibility phrasing (“ui” term and action clarity) matches current style guide.

## `sources/desktop/plasma-desktop/po/nn/plasmaactivitymanager.po`
- **Purpose:** NN localization for activity manager time-bucket labels and activity switcher actions.
- **Important symbols/configuration:** Relative-time pluralized strings in `sortedactivitiesmodel.cpp`; switcher commands in `switcherbackend.cpp`.
- **Dependencies:** Activity sorting model, plural rules, activity switcher backend.
- **Integration role:** Provides human-readable recency categories and action names in activity-related UIs.
- **Risks:** Old translation revision (`2016`) may have semantic drift; relative-time phrasing consistency across plural forms is easy to skew.
- **Study notes:** Re-check temporal phrasing consistency (“a day ago” vs plural forms) and command wording parity for forward/reverse activity walk.

