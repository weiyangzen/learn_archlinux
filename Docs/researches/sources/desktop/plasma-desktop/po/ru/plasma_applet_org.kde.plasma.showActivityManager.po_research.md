# Research: sources/desktop/plasma-desktop/po/ru/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012234-912e71689e6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/ru/kcm_splashscreen.po`
- **Purpose:** Russian localization for Splash Screen KCM (theme selection, preview, removal).
- **Important symbols/configuration:** `Plural-Forms` (ru, 4 forms), strings tied to `kcm.cpp`, `splashscreensettings.kcfg` (`engine`, `theme`), and `ui/main.qml`.
- **Dependencies:** KDE i18n/gettext pipeline, KCM backend (`kcm.cpp`), QML UI, KConfigXT keys.
- **Integration role:** Provides runtime UI text for splash theme management in System Settings.
- **Risks:** Trailing tab in one translation (`"Для использования в будущем\t"`); obsolete strings suggest churn and possible drift.
- **Study notes:** Compare with current POT for removed/renamed actions (`Uninstall` vs current tooltip-based remove flow).

### `sources/desktop/plasma-desktop/po/ru/kcm_tablet.po`
- **Purpose:** Russian localization for drawing tablet KCM (display mapping, stylus/pad actions, calibration, tester).
- **Important symbols/configuration:** Extensive `msgctxt` coverage for action semantics; orientation/mapping modes; calibration/tester event strings.
- **Dependencies:** `kcmtablet.cpp`, `inputsequence.cpp`, multiple QML tabs/dialogs, Wayland/libinput tablet capabilities.
- **Integration role:** User-facing text for advanced tablet configuration and diagnostics.
- **Risks:** POT date (2026-05-03) newer than PO revision (2026-02-15) implies possible untranslated new strings; a few wording issues/typos in Russian strings.
- **Study notes:** Prioritize placeholder integrity (`%1`, `%2`) and action-context correctness (dial vs button vs pen button).

### `sources/desktop/plasma-desktop/po/ru/kcm_touchpad.po`
- **Purpose:** Russian localization for touchpad KCM (device state, gestures, clicking, scrolling, acceleration).
- **Important symbols/configuration:** Backend error messages (`kwin_wayland`, `x11/xlib`), large `ui/main.qml` option surface, many contextual tooltips.
- **Dependencies:** Backend selection logic in `kcm.cpp`, X11 and Wayland input backends, QML settings UI.
- **Integration role:** Bridges backend capabilities/errors to user controls in System Settings.
- **Risks:** POT newer than PO revision; some wording inconsistencies (touchpad vs touchscreen wording in one entry); many obsolete legacy strings increase maintenance burden.
- **Study notes:** Validate behavioral text matches actual backend support (e.g., middle-click emulation variants).

### `sources/desktop/plasma-desktop/po/ru/kcm_touchscreen.po`
- **Purpose:** Russian localization for touchscreen KCM (enable/disable and target display mapping).
- **Important symbols/configuration:** Minimal string set; `Automatic` target display and device selector labels.
- **Dependencies:** `kcmtouchscreen.cpp`, `ui/main.qml`.
- **Integration role:** Provides concise UI text for touchscreen-device mapping module.
- **Risks:** Small file but easy to miss updates when device model formatting changes (`%1 - (%2,%3 %4×%5)`).
- **Study notes:** Check consistency with tablet mapping terminology to reduce user confusion.

### `sources/desktop/plasma-desktop/po/ru/kcm_workspace.po`
- **Purpose:** Russian localization for global workspace behavior KCM (click behavior, scrolling, drag-drop, tablet mode, Plasma hints/OSD).
- **Important symbols/configuration:** Strings map to multiple `.kcfg` domains (`kdeglobals`, `kwinsettings`, `plasmasettings`) and `ui/main.qml`.
- **Dependencies:** KConfigXT keys for KDE/Wayland/Plasma settings, QML UI, restart-required flow for middle-click paste.
- **Integration role:** Central UX settings text shared across Plasma shell behavior.
- **Risks:** Several `fuzzy` entries indicate context changes (`@option`→`@radio`, wording updates) and potential mistranslations.
- **Study notes:** Audit fuzzy entries first; these options are high-visibility and behavior-sensitive.

### `sources/desktop/plasma-desktop/po/ru/kcmkclock.po`
- **Purpose:** Russian localization for Date & Time KCM.
- **Important symbols/configuration:** Mix of old `.ui`/C++ strings (`dateandtime.ui`, `dtime.cpp`, `main.cpp`) including permission/NTP/timezone errors.
- **Dependencies:** System time/NTP backend actions, privileged operations, Qt Widgets UI.
- **Integration role:** User-visible messaging around time sync and timezone changes.
- **Risks:** PO revision is very old (2023) vs POT (2026), so likely stale/missing newer strings; legacy translator metadata remains.
- **Study notes:** High priority for sync pass against current POT; privilege/error texts must be precise.

### `sources/desktop/plasma-desktop/po/ru/kcmmouse.po`
- **Purpose:** Russian localization for mouse/trackball KCM (device enablement, buttons, speed, acceleration, scroll behavior, extra button bindings).
- **Important symbols/configuration:** Backend-critical errors, binding workflow strings (`ui/bindings.qml`), main device options in `ui/main.qml`.
- **Dependencies:** Wayland backend (`kwin_wl_backend.cpp`), KCM orchestration (`kcm.cpp`), QML UI.
- **Integration role:** Supplies user text for pointer-device configuration and extra-button keybinding UX.
- **Risks:** Minor translation quality issues (missing parenthesis, punctuation); potential drift due deprecated historical strings.
- **Study notes:** Verify string parity with touchpad KCM where options overlap for consistency.

### `sources/desktop/plasma-desktop/po/ru/kcmqtquicksettings.po`
- **Purpose:** Russian localization for advanced Plasma QtQuick rendering settings.
- **Important symbols/configuration:** Backend choices (`Automatic`, `OpenGL`, `Software`, `Vulkan`), render loop modes, forced GL core profile.
- **Dependencies:** QtQuick scenegraph/render-loop config keys in widget UI.
- **Integration role:** Exposes low-level rendering toggles with warning text.
- **Risks:** Mis-translation here can cause unsafe user decisions; needs exact wording for risky settings.
- **Study notes:** Confirm terminology matches Qt upstream docs (`OpenGL Core Profile`, render loop semantics).

### `sources/desktop/plasma-desktop/po/ru/knetattach.po`
- **Purpose:** Russian localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB attachment).
- **Important symbols/configuration:** Wizard step labels, protocol-specific instructions, connect/save actions.
- **Dependencies:** `knetattach.cpp`, `knetattach.ui`, KIO network protocols.
- **Integration role:** Guides users through creating remote-folder entries.
- **Risks:** PO is heavily outdated (revision 2012 vs POT 2025); likely incomplete for modern UI changes.
- **Study notes:** Full rebase recommended; verify protocol naming and encryption wording against current behavior.

### `sources/desktop/plasma-desktop/po/ru/org.kde.plasma.emojier.po`
- **Purpose:** Russian localization for Emoji Selector app.
- **Important symbols/configuration:** Category names, search/history actions, skin-tone variants, copy actions, passive notification.
- **Dependencies:** `app/emojier.cpp`, QML category/pages, emoji metadata categories.
- **Integration role:** Text for emoji discovery, filtering, variant selection, clipboard actions.
- **Risks:** `fuzzy` entries present; one translated skin-tone label drops `%1` placeholder (`"Skin tone: %1"`), which is a functional formatting risk.
- **Study notes:** Placeholder audit is critical; check badge/accessibility strings for newly-installed-like markers and consistency.

### `sources/desktop/plasma-desktop/po/ru/plasma-desktop-sddm-theme.po`
- **Purpose:** Russian localization for Plasma SDDM login theme.
- **Important symbols/configuration:** Login placeholders/buttons, power/session actions, caps-lock/login-failed status, keyboard/session selectors.
- **Dependencies:** SDDM QML theme files (`Main.qml`, `Login.qml`, etc.).
- **Integration role:** User-facing strings on lock/login screen theme.
- **Risks:** Authentication-critical UI; wording clarity directly affects login flow and accessibility.
- **Study notes:** Validate capitalization and duplicate action labels (`Log in` vs `Log In`) consistency with theme style.

### `sources/desktop/plasma-desktop/po/ru/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Russian localization for desktop containment/folder view applet and its config UI.
- **Important symbols/configuration:** Three config pages (Location/Icons/Filter), folder model context-menu actions, sorting/arrangement/view options, preview plugin dialog.
- **Dependencies:** QML config and runtime UI, folder plugin C++ (`foldermodel.cpp`, `viewpropertiesmenu.cpp`), KIO file actions.
- **Integration role:** Core desktop icon/folder behavior and context menus.
- **Risks:** Large surface area; mismatches can create UX ambiguity in destructive actions (trash/remove/restore) and sorting semantics.
- **Study notes:** Check parity between configuration labels and runtime menu labels (same concepts appear in both).

### `sources/desktop/plasma-desktop/po/ru/plasma_applet_org.kde.panel.po`
- **Purpose:** Russian localization for Panel containment editing UI.
- **Important symbols/configuration:** Widget overlay actions (remove/configure/alternatives), spacer width/flex mode, add widgets action.
- **Dependencies:** Panel `main.qml` and `ConfigOverlay.qml`.
- **Integration role:** Text shown during panel edit mode.
- **Risks:** Small file but high-frequency UI path; action wording should stay terse and unambiguous.
- **Study notes:** Ensure consistency with desktop containment’s widget action vocabulary.

### `sources/desktop/plasma-desktop/po/ru/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Russian localization for keyboard layout applet configuration.
- **Important symbols/configuration:** Display style options, “No flag available”, and shortcut to keyboard KCM.
- **Dependencies:** Applet QML config pages and keyboard KCM integration.
- **Integration role:** Controls how layout indicator is displayed in panel.
- **Risks:** Compact UI means truncation/length sensitivity; historical fuzzy remnants suggest context churn.
- **Study notes:** Recheck short strings for panel-space constraints.

### `sources/desktop/plasma-desktop/po/ru/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Russian localization for Kicker app launcher applet.
- **Important symbols/configuration:** Favorites/activity actions in `tools.js`, launcher behavior/search/category toggles, “new app” badges, menu/edit actions.
- **Dependencies:** QML representations (dashboard/menu/list/grid), JS tools, KRunner/search integrations.
- **Integration role:** Alternate application launcher UX in Plasma.
- **Risks:** Multiple `fuzzy` lines and new badge strings increase risk of stale or semantically wrong labels.
- **Study notes:** Validate accessibility descriptions for badges and category actions.

### `sources/desktop/plasma-desktop/po/ru/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Russian localization for Kickoff application launcher.
- **Important symbols/configuration:** Icon/label customization, list/grid modes, sidebar behavior, power/session buttons, “newly-installed” markers, places/history sections.
- **Dependencies:** Kickoff QML components, `tools.js`, search plugin config integration.
- **Integration role:** Default launcher’s full user-facing text.
- **Risks:** Contains fuzzy entries around newly-installed wording; subtle phrasing errors can confuse layout/style toggles.
- **Study notes:** Compare terminology with Kicker to keep cross-launcher consistency.

### `sources/desktop/plasma-desktop/po/ru/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Russian localization for input method panel applet.
- **Important symbols/configuration:** Appearance config (orientation, custom font, icon sizing), context menu actions (configure/reload/exit IM).
- **Dependencies:** QML applet UI and IM framework integration (e.g., fcitx/ibus bridge behaviors).
- **Integration role:** Exposes IME panel controls and status UI text in Plasma panel.
- **Risks:** Menu/action clarity is important; one string appears grammatically off (“Закрыть способа ввода”).
- **Study notes:** Validate font and orientation terms against panel layout behavior.

### `sources/desktop/plasma-desktop/po/ru/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Russian localization for virtual desktop/activity pager applet.
- **Important symbols/configuration:** Layout/text display modes, wrap navigation, “select current desktop/activity” behavior, window-count tooltips with plurals.
- **Dependencies:** Pager QML config/runtime and virtual desktop/activity services.
- **Integration role:** User text for desktop switching widget and related context actions.
- **Risks:** Complex pluralized tooltip strings must remain grammatically and numerically correct.
- **Study notes:** Re-test plural forms in runtime for `%1` window counts and minimized-window variants.

### `sources/desktop/plasma-desktop/po/ru/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Russian localization for “Show Activity Manager” applet.
- **Important symbols/configuration:** Appearance options (icon/title strategy), tooltip/help texts, configure activities action.
- **Dependencies:** Applet QML, Plasma Activities subsystem.
- **Integration role:** Entry point and indicator for activity manager in panel.
- **Risks:** Small string set but activity terminology must stay consistent with pager/kicker/kickoff.
- **Study notes:** Ensure “activity” terms are uniform (“комната”) across all related applets.

### `sources/desktop/plasma-desktop/po/ru/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Russian localization for “Show Desktop / Minimize All / Peek” applet.
- **Important symbols/configuration:** Two controller modes (`MinimizeAllController`, `PeekController`) with action + subtitle pairs.
- **Dependencies:** QML controllers and window-management actions.
- **Integration role:** Provides user-facing labels for desktop reveal/minimize toggles.
- **Risks:** Semantics between “restore minimized” vs “stop peeking” must stay distinct to avoid mode confusion.
- **Study notes:** Check tooltip-action pairing in both modes to prevent reversed or ambiguous wording.

