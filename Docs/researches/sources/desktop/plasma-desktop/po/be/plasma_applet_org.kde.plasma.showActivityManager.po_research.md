# Research: sources/desktop/plasma-desktop/po/be/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-011949-b44814de7948`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/be/kcm_touchpad.po`
- **Purpose:** Belarusian localization for the Touchpad KCM (settings module), including backend error handling and full QML UI text.
- **Important symbols/configuration:** PO header metadata (`Language: be`, Belarusian `Plural-Forms`), many `msgctxt` accessibility contexts, backend error strings tied to `kcm.cpp`, `xlibbackend.cpp`, and Wayland backend.
- **Dependencies:** Touchpad KCM C++/QML sources (`kcm.cpp`, `ui/main.qml`), gettext/i18n tooling, Crowdin/Lokalize translation workflow.
- **Integration role:** Supplies user-visible labels/tooltips/status text for touchpad settings in Plasma System Settings.
- **Risks:** Several `#, fuzzy` entries and some empty `msgstr` (e.g., “Not able to select appropriate backend”, some newer option tooltips) can cause mixed-language UI.
- **Study notes:** File preserves many obsolete (`#~`) legacy strings, useful for historical feature drift (old synaptics-era options vs current libinput-style UI).

## `sources/desktop/plasma-desktop/po/be/kcm_touchscreen.po`
- **Purpose:** Belarusian translations for touchscreen KCM.
- **Important symbols/configuration:** Minimal set: device list, enable toggle, target display mapping, plus “Automatic” and display geometry formatting.
- **Dependencies:** `kcmtouchscreen.cpp`, `ui/main.qml`, KDE i18n context-aware strings.
- **Integration role:** Localizes touchscreen device-to-display assignment and availability states.
- **Risks:** Contains `fuzzy` markers; untranslated/fuzzy strings can reduce UX clarity in setup flows.
- **Study notes:** Small file footprint suggests this KCM has a narrow UI surface compared with touchpad/mouse modules.

## `sources/desktop/plasma-desktop/po/be/kcm_workspace.po`
- **Purpose:** Localization for workspace behavior KCM (clicking, scrolling, tablet mode, Plasma tooltip/OSD behavior).
- **Important symbols/configuration:** References `.kcfg` keys (`singleClick`, `dndBehavior`, `smoothScroll`, `tabletMode`, `primarySelection`, OSD/tooltip toggles).
- **Dependencies:** QML UI + KConfigXT schema files (`workspaceoptions_*settings.kcfg`), KWin/Plasma settings backends.
- **Integration role:** Bridges UI wording to global workspace behavior toggles exposed in System Settings.
- **Risks:** Multiple untranslated `msgstr ""` and fuzzy entries (new “Plasma” group and drag/drop texts), causing partial English UI.
- **Study notes:** Strong signal that this module aggregates settings across subsystems (KDE globals, KWin Wayland, Plasma shell).

## `sources/desktop/plasma-desktop/po/be/kcmkclock.po`
- **Purpose:** Belarusian localization for Date & Time KCM.
- **Important symbols/configuration:** NTP/timezone failure strings, root-privilege explanatory text, `dateandtime.ui` labels.
- **Dependencies:** `dtime.cpp`, `main.cpp`, `.ui` forms, privileged system time services.
- **Integration role:** User-facing translations for clock/timezone management and permission/error messaging.
- **Risks:** Some strings are legacy/obsolete; outdated terminology can persist if old entries are reused manually.
- **Study notes:** Current active scope is lean (set time, NTP, timezone errors); large `#~` section documents older NTP utility workflows.

## `sources/desktop/plasma-desktop/po/be/kcmmouse.po`
- **Purpose:** Belarusian localization for Mouse/Pointer KCM, including extra-button bindings.
- **Important symbols/configuration:** Backend errors, device hotplug/disconnect statuses, extra button binding dialogs, pointer speed/scroll/acceleration options.
- **Dependencies:** `kcm.cpp`, Wayland backend (`kwin_wl_backend.cpp`), QML (`ui/main.qml`, `ui/bindings.qml`).
- **Integration role:** Localizes pointer-device configuration and advanced button remapping UX.
- **Risks:** Untranslated `msgstr` on critical error (“Not able to select appropriate backend”) and fuzzy entries can fragment language consistency.
- **Study notes:** Similar structure to touchpad KCM indicates shared architecture/patterns for pointer-device modules.

## `sources/desktop/plasma-desktop/po/be/kcmqtquicksettings.po`
- **Purpose:** Localization for low-level Plasma QtQuick rendering settings KCM.
- **Important symbols/configuration:** Scene graph backend (`Automatic`, `OpenGL`, `Software`, `Vulkan`), render loop (`Basic`, `Threaded`), force GL core profile warning text.
- **Dependencies:** `.ui` form bindings to KConfig keys (`kcfg_SceneGraphBackend`, `kcfg_RenderLoop`, `kcfg_ForceGlCoreProfile`).
- **Integration role:** Exposes advanced rendering switches for Plasma shell behavior/debugging.
- **Risks:** Safety warning text is important; weak translation quality here can lead to risky user changes.
- **Study notes:** This module is intentionally “expert mode”; translation tone should remain explicit and cautionary.

## `sources/desktop/plasma-desktop/po/be/knetattach.po`
- **Purpose:** Localization for KDE “Network Folder Wizard” (attach remote locations).
- **Important symbols/configuration:** Protocol-specific setup instructions (WebDAV, SSH/FISH, FTP, SMB), connect/save actions, folder parameters.
- **Dependencies:** `knetattach.cpp`, `knetattach.ui`, KIO remote protocols.
- **Integration role:** Provides localized onboarding for creating persistent remote-folder entries.
- **Risks:** Protocol wording precision matters (server/port/path); mistranslation can cause failed connection setup.
- **Study notes:** Classic wizard-style UI; strings reveal legacy but still central KIO network mounting flow.

## `sources/desktop/plasma-desktop/po/be/org.kde.plasma.emojier.po`
- **Purpose:** Localization for Plasma Emoji Selector applet/app.
- **Important symbols/configuration:** Search, history clearing, skin tone variants, copy actions, category labels, “Recent/All” pages.
- **Dependencies:** `app/ui/*.qml`, `emojicategory.cpp`, clipboard integration.
- **Integration role:** Localizes emoji browsing, filtering, and insertion workflow used by users across apps.
- **Risks:** Several new strings are untranslated/fuzzy (skin tone labels, variant selection), degrading completeness for newer features.
- **Study notes:** Accessibility/semantic contexts (`@action`, `@label`, `@title`) are strong; good candidate for QA on new emoji UX.

## `sources/desktop/plasma-desktop/po/be/plasma-desktop-sddm-theme.po`
- **Purpose:** Localization for Plasma SDDM login theme UI.
- **Important symbols/configuration:** Login placeholders, power/session actions (`Sleep`, `Restart`, `Shut Down`, `Hibernate`), keyboard/session selectors, error states.
- **Dependencies:** SDDM theme QML (`Main.qml`, `Login.qml`, etc.), display manager runtime.
- **Integration role:** User-visible language during authentication and session start.
- **Risks:** Missing translation for “Hibernate” and many fuzzy tags can expose English on login screen (high visibility).
- **Study notes:** Security-adjacent UI; consistency and clarity of authentication/power wording is important.

## `sources/desktop/plasma-desktop/po/be/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop containment/folder view applet (desktop icons, sorting, filtering, location).
- **Important symbols/configuration:** Extensive config panels (`ConfigFilter`, `ConfigIcons`, `ConfigLocation`), folder model context actions, sorting/alignment/icon size, previews.
- **Dependencies:** QML package files and C++ folder plugins (`foldermodel.cpp`, `viewpropertiesmenu.cpp`, `directorypicker.cpp`).
- **Integration role:** Core desktop surface behavior/text for icon view and context menus.
- **Risks:** Numerous untranslated/fuzzy new strings (e.g., “In Columns/Rows”, link-target warnings) can mix locales in key desktop menus.
- **Study notes:** Very broad integration point; any translation regression is immediately visible in daily desktop file operations.

## `sources/desktop/plasma-desktop/po/be/plasma_applet_org.kde.panel.po`
- **Purpose:** Localization for panel editing overlay and widget controls.
- **Important symbols/configuration:** Widget actions (`Remove`, `Configure`, `Show Alternatives`), spacer sizing and flexibility, panel config entrypoint.
- **Dependencies:** `ConfigOverlay.qml`, `main.qml`, panel edit mode.
- **Integration role:** Provides localized panel-customization UX.
- **Risks:** Mostly fuzzy-tagged strings; edits in this file affect discoverability of customization features.
- **Study notes:** Small but high-frequency UI in personalization workflows.

## `sources/desktop/plasma-desktop/po/be/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard layout applet configuration.
- **Important symbols/configuration:** Display style choice, “No flag available,” layouts config button.
- **Dependencies:** QML config pages, keyboard KCM linkage.
- **Integration role:** Text for tray/panel keyboard indicator preferences.
- **Risks:** Fuzzy entries can affect clarity of display-mode options.
- **Study notes:** Small scope; tight coupling to external keyboard settings module.

## `sources/desktop/plasma-desktop/po/be/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for the classic Kicker application launcher.
- **Important symbols/configuration:** Favorites management, activity scoping, app-list display modes, category toggles, search options, new-app highlighting, dark-mode preference.
- **Dependencies:** QML configs/views (`ConfigGeneral.qml`, `DashboardRepresentation.qml`, etc.), JS tools (`code/tools.js`).
- **Integration role:** Localizes launcher behavior and customization text.
- **Risks:** Some new strings unfilled (`Reset to default icon`, dark mode, “New!” semantics) can create partial-English launcher settings.
- **Study notes:** Kicker and Kickoff share conceptual options but differ in layout/model; compare for consistency.

## `sources/desktop/plasma-desktop/po/be/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for Kickoff application launcher.
- **Important symbols/configuration:** Icon/label customization, app display format, compact mode, hover category switching, sidebar position, favorites/other-apps layout, power/session buttons.
- **Dependencies:** `ConfigGeneral.qml`, representation QMLs, `code/tools.js`, search plugin configuration.
- **Integration role:** Main start-menu localization layer for many Plasma users.
- **Risks:** Fuzzy tags on key settings and new-app badges; potential inconsistency with Kicker wording.
- **Study notes:** Rich accessibility strings (`@info:whatsthis`, tooltips) make this file important for UX polish.

## `sources/desktop/plasma-desktop/po/be/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for input method panel applet (IME integration UI).
- **Important symbols/configuration:** IM list orientation, custom font toggle/chooser, panel icon sizing modes, context menu actions (configure/reload/exit IM).
- **Dependencies:** QML (`ConfigAppearance.qml`, `ContextMenu.qml`), external IM framework integration.
- **Integration role:** User controls for visual/operational IM panel behavior in Plasma.
- **Risks:** Fuzzy entries on controls can confuse multilingual IM-heavy workflows.
- **Study notes:** Includes accessibility and typography-related strings; ensure terminology consistency with other font dialogs.

## `sources/desktop/plasma-desktop/po/be/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager applet.
- **Important symbols/configuration:** Window outline toggles, layout orientation, text display modes, behavior when selecting current desktop/activity, context menu actions.
- **Dependencies:** Pager QML, activity manager and virtual desktop services.
- **Integration role:** Text for switching and managing desktops/activities from panel widget.
- **Risks:** Fuzzy strings around labels/options could impair understanding of navigation behavior.
- **Study notes:** Plural forms used for tooltip window counts; good area to validate Belarusian plural correctness.

## `sources/desktop/plasma-desktop/po/be/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for the “Show Activity Manager” applet/button.
- **Important symbols/configuration:** Appearance choices (current activity icon vs generic), title display toggle, tooltip guidance.
- **Dependencies:** Applet QML + activity subsystem.
- **Integration role:** Small launcher/control surface for activity management.
- **Risks:** Mostly fuzzy-tagged strings; can reduce polish in panel activity controls.
- **Study notes:** Narrow feature surface, but terminology should align with pager/activity KCM text.

## `sources/desktop/plasma-desktop/po/be/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for “Show Desktop” applet (minimize all / peek).
- **Important symbols/configuration:** Two controller modes (`MinimizeAllController`, `PeekController`) with action/tooltip pairs.
- **Dependencies:** Applet QML and window manager behavior hooks.
- **Integration role:** Localizes desktop reveal/restore interactions from panel.
- **Risks:** Fuzzy accessible-name string may affect assistive-tech output.
- **Study notes:** Good example of action + explanatory subtitle pattern in Plasma applets.

## `sources/desktop/plasma-desktop/po/be/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Localization for task manager applet, including tooltip controls, grouping/sorting behavior, media controls, window actions, recents handling.
- **Important symbols/configuration:** Large behavior matrix in `ConfigBehavior.qml` and `ConfigAppearance.qml`; context menu actions for desktops/activities/window states; audio mute/volume controls.
- **Dependencies:** C++ backend (`backend.cpp`) + extensive QML UI; KWin, activities, virtual desktops, media player integration.
- **Integration role:** Core daily interaction layer for running apps/windows in Plasma panel.
- **Risks:** Large file with many new/fuzzy strings (e.g., scrolling behavior, new KWin actions like hide from screencast); translation gaps here are highly visible and can affect usability.
- **Study notes:** High-priority localization QA target due to breadth, complexity, and frequent user interaction.

## `sources/desktop/plasma-desktop/po/be/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash applet status/actions.
- **Important symbols/configuration:** State strings (`Emptying…`, item counts), actions (`Open`, `Empty`, settings).
- **Dependencies:** Applet QML and trash backend state.
- **Integration role:** Small but common panel/desktop utility text.
- **Risks:** Plural translations should be verified (one plural form appears stylistically inconsistent in snippet); status capitalization consistency matters.
- **Study notes:** Includes active-progress state (“Emptying…”) newly separated from static empty state.

## `sources/desktop/plasma-desktop/po/be/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for window list applet configuration and empty states.
- **Important symbols/configuration:** Active-app display mode, open-on-hover delay, window filtering toggles, sorting modes.
- **Dependencies:** QML config pages and window model.
- **Integration role:** Supports alternate task-switching widget behavior/text.
- **Risks:** Many empty `msgstr` entries in snippet (not translated yet), likely causing substantial fallback to English.
- **Study notes:** Contains fine-grained sort/filter semantics; requires careful terminology parity with Task Manager settings.

## `sources/desktop/plasma-desktop/po/be/plasma_runner_kwin.po`
- **Purpose:** Localization for KRunner plugin exposing KWin debug console command.
- **Important symbols/configuration:** Command label and description in `kwin-runner.cpp`.
- **Dependencies:** KRunner plugin API + KWin debug console availability.
- **Integration role:** Adds discoverable command text in runner search results.
- **Risks:** Minimal file, low translation risk; must keep technical names (“KWin”) intact.
- **Study notes:** Single-purpose runner entry, useful as baseline for plugin localization structure.

## `sources/desktop/plasma-desktop/po/be/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for KRunner plugin commands to open Plasma/KWin interactive consoles.
- **Important symbols/configuration:** Runner keywords (`desktop console`, `wm console`, variants with `:q:`), action descriptions.
- **Dependencies:** `plasma-desktop-runner.cpp`, KRunner parser/matcher.
- **Integration role:** Exposes developer/debugging console launch flows through KRunner.
- **Risks:** Keywords remain English by design; translators must avoid breaking trigger syntax while localizing descriptions.
- **Study notes:** Clear split between keyword tokens and human-readable explanations; important for command discoverability vs compatibility.

