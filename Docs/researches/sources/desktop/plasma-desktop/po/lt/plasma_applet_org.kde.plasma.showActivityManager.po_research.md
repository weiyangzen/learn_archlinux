# Research: sources/desktop/plasma-desktop/po/lt/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012145-6723bd11e006`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/lt/kcm_touchpad.po`
- **Purpose:** Lithuanian localization for the Touchpad KCM (settings module), covering backend errors and full touchpad UI options.
- **Important symbols/config:** `msgctxt`-heavy UI strings; backend error paths from `backends/kwin_wayland/*`, `backends/x11/*`, `kcm.cpp`, and `ui/main.qml`; many obsolete `#~` legacy strings.
- **Dependencies:** KDE i18n/gettext pipeline, KCM touchpad C++ backend selection (Wayland/X11), QML UI.
- **Integration role:** Supplies translated labels/tooltips/status/errors shown in System Settings touchpad page.
- **Risks:** Translation drift vs fast-moving UI; obsolete block is large (maintenance noise); wording consistency for “middle-click/right-click/tap-and-drag” is critical for usability.
- **Study notes:** Compare active vs obsolete strings to track feature evolution (synaptics-era options removed, modern libinput-style options active).

## `sources/desktop/plasma-desktop/po/lt/kcm_touchscreen.po`
- **Purpose:** Lithuanian translations for Touchscreen KCM.
- **Important symbols/config:** Device enable state, target display mapping, “Automatic”, and “No touchscreens found” placeholders.
- **Dependencies:** `kcmtouchscreen.cpp` model formatting and `ui/main.qml`.
- **Integration role:** Localizes minimal touchscreen assignment UI.
- **Risks:** Very small file but high clarity impact; translator metadata says “Automatically generated,” so quality review may be needed.
- **Study notes:** Focus testing on `%1 - (%2,%3 %4×%5)` formatted display labels.

## `sources/desktop/plasma-desktop/po/lt/kcm_workspace.po`
- **Purpose:** Localization for Workspace behavior KCM (clicking, scrolling, tablet mode, OSD/tooltips).
- **Important symbols/config:** `workspaceoptions_*.kcfg` entries (`singleClick`, `smoothScroll`, `tabletMode`, `primarySelection`, etc.) plus QML-facing strings.
- **Dependencies:** KDE globals/KWin/Plasma settings backends and QML UI.
- **Integration role:** Bridges config keys to user-facing Lithuanian labels and explanatory text.
- **Risks:** Semantics-sensitive toggles (“single click opens”, “middle-click paste”) can cause behavior misunderstandings if mistranslated.
- **Study notes:** Validate wording consistency across KCM UI and backing `.kcfg` labels.

## `sources/desktop/plasma-desktop/po/lt/kcmkclock.po`
- **Purpose:** Lithuanian strings for Date & Time KCM.
- **Important symbols/config:** NTP/timezone failure messages (`main.cpp`), UI labels from `dateandtime.ui`, explanatory text from `dtime.cpp`.
- **Dependencies:** Date/time backend, privilege-sensitive operations, Qt UI.
- **Integration role:** Localizes core time configuration UX and error paths.
- **Risks:** `PO-Revision-Date` (2024) lags `POT-Creation-Date` (2026), increasing chance of missing/new strings.
- **Study notes:** Prioritize checking untranslated/newly-added upstream messages.

## `sources/desktop/plasma-desktop/po/lt/kcmmouse.po`
- **Purpose:** Lithuanian localization for Mouse/pointing-device KCM.
- **Important symbols/config:** Backend selection/load/save/disconnect errors (`kcm.cpp`), extra button bindings (`ui/bindings.qml`), motion/scrolling/toggle options (`ui/main.qml`).
- **Dependencies:** Wayland backend (`backends/kwin_wl/*`), QML UI, keyboard-binding logic.
- **Integration role:** User-visible translation for device controls and extra-button mapping workflow.
- **Risks:** Terminology overlap with touchpad module can diverge; many obsolete strings indicate long-term option churn.
- **Study notes:** Cross-check shared phrases with `kcm_touchpad.po` for consistency.

## `sources/desktop/plasma-desktop/po/lt/kcmqtquicksettings.po`
- **Purpose:** Localization for advanced QtQuick rendering settings KCM.
- **Important symbols/config:** Backend choices (`Automatic`, `Open GL`, `Software`, `Vulkan`), render loop modes, force core profile warning.
- **Dependencies:** QtQuick scene graph/runtime settings UI.
- **Integration role:** Translates high-risk advanced settings warning and controls.
- **Risks:** Wrong wording could understate breakage risk; `PO-Revision-Date` predates 2025 POT.
- **Study notes:** Keep technical terms consistent with Qt upstream docs and other KDE modules.

## `sources/desktop/plasma-desktop/po/lt/knetattach.po`
- **Purpose:** Lithuanian translation for Network Folder Wizard (WebDAV/SSH/FTP/SMB attach).
- **Important symbols/config:** Protocol-specific onboarding text, “Save & Connect”, server/path/port/user labels, connection failure message.
- **Dependencies:** `knetattach.cpp`, `knetattach.ui`, KIO network protocols.
- **Integration role:** Guides users through remote-folder creation and connection.
- **Risks:** Security-sensitive wording (`Use encryption`) must be precise; old revision date (2019) vs newer POT.
- **Study notes:** Audit for stale protocol terminology and untranslated additions.

## `sources/desktop/plasma-desktop/po/lt/org.kde.plasma.emojier.po`
- **Purpose:** Localization for Emoji Selector applet/app.
- **Important symbols/config:** Category labels, search/history controls, skin-tone/variant chooser, clipboard feedback.
- **Dependencies:** QML pages (`CategoryPage.qml`, `Emojier.qml`) and category C++ mapping (`emojicategory.cpp`).
- **Integration role:** Full UI language layer for emoji browsing/picking.
- **Risks:** Mixed emoji + text labels must remain compact/accessibility-friendly.
- **Study notes:** Verify consistency between visible labels and accessibility contexts.

## `sources/desktop/plasma-desktop/po/lt/plasma-desktop-sddm-theme.po`
- **Purpose:** Lithuanian strings for Plasma SDDM login theme.
- **Important symbols/config:** Login fields/actions, power actions (`Sleep/Restart/Shut Down/Hibernate`), caps-lock warning, virtual keyboard/session/layout selectors.
- **Dependencies:** SDDM theme QML (`Main.qml`, `Login.qml`, etc.).
- **Integration role:** Localization for pre-session authentication UI.
- **Risks:** Critical login-flow clarity; mistranslation directly affects boot/login usability.
- **Study notes:** Validate consistency with lock screen terminology in shell PO.

## `sources/desktop/plasma-desktop/po/lt/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop containment/folder-view configuration and context actions.
- **Important symbols/config:** Config pages (`Location/Icons/Filter`), sort/arrangement modes, preview behavior, folder model actions (`Refresh`, `Empty Trash`, `Properties`), warnings.
- **Dependencies:** QML config UI and folder plugin C++ (`foldermodel.cpp`, `viewpropertiesmenu.cpp`).
- **Integration role:** Localizes desktop icon/folder behavior and right-click menus.
- **Risks:** Large surface area; inconsistent sort/alignment terms can confuse users.
- **Study notes:** Track parity between config dialog terms and runtime context menu terms.

## `sources/desktop/plasma-desktop/po/lt/plasma_applet_org.kde.panel.po`
- **Purpose:** Lithuanian strings for panel applet-level config overlay.
- **Important symbols/config:** Widget actions (`Remove`, `Configure`, `Show Alternatives`), spacer width/flexible sizing, panel config entry point.
- **Dependencies:** Panel QML (`ConfigOverlay.qml`, `main.qml`).
- **Integration role:** Provides localized controls during panel edit mode.
- **Risks:** Small file but central in edit workflow; wording should align with shell-wide panel strings.
- **Study notes:** Compare with `plasma_shell_org.kde.plasma.desktop.po` and toolbox PO for duplicate actions.

## `sources/desktop/plasma-desktop/po/lt/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard layout applet configuration.
- **Important symbols/config:** Display style, no-flag fallback, layouts section with KCM shortcut button.
- **Dependencies:** QML config (`configGeneral.qml`) and keyboard KCM integration.
- **Integration role:** Labels options for panel keyboard layout indicator behavior.
- **Risks:** Auto-generated metadata suggests possible low manual QA.
- **Study notes:** Confirm short placeholder text works in constrained panel UI.

## `sources/desktop/plasma-desktop/po/lt/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Lithuanian localization for Kicker app menu widget.
- **Important symbols/config:** Favorites/activity actions (`code/tools.js`), rich `ConfigGeneral.qml` options (sorting, categories, search expansion, dark mode), “New!” badges.
- **Dependencies:** QML menu representations and JS helper actions.
- **Integration role:** Localizes launcher menu behavior and configuration.
- **Risks:** Heavy option matrix; slight ambiguity can change perceived behavior.
- **Study notes:** Cross-check with Kickoff for shared concepts but different UI paradigms.

## `sources/desktop/plasma-desktop/po/lt/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Lithuanian localization for Kickoff application launcher.
- **Important symbols/config:** Favorites/activity JS actions, icon/label customization, sidebar/favorites layout options, power/session button grouping, “No matches”.
- **Dependencies:** QML components (`ConfigGeneral.qml`, `Footer.qml`, `LeaveButtons.qml`, etc.) and JS tools.
- **Integration role:** Translation layer for one of Plasma’s primary launchers.
- **Risks:** Dense settings and accessibility text; must stay consistent with Kicker and global power/session terms.
- **Study notes:** Validate wording for sidebar position and grid/list toggles in both orientations.

## `sources/desktop/plasma-desktop/po/lt/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for input method panel applet.
- **Important symbols/config:** IM list orientation, custom font selection, panel icon sizing modes, context menu actions (`Reload Config`, `Exit Input Method`).
- **Dependencies:** QML UI and IM framework integration.
- **Integration role:** Localizes IM panel controls and menu actions.
- **Risks:** Font/size terminology must stay precise for multilingual users relying on IM.
- **Study notes:** Ensure consistency with general Plasma font/panel terminology.

## `sources/desktop/plasma-desktop/po/lt/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Lithuanian strings for virtual desktop/activity pager widget.
- **Important symbols/config:** Layout and text-display modes, navigation wrapping, behavior on selecting current desktop/activity, overflow tooltip plural strings.
- **Dependencies:** Pager QML and virtual desktop/activity backend.
- **Integration role:** Localizes desktop switcher presentation and context actions.
- **Risks:** Activity vs desktop terminology can be conflated.
- **Study notes:** Verify translated options correctly map depending on pager mode (activities vs desktops).

## `sources/desktop/plasma-desktop/po/lt/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for “Show Activity Manager” applet.
- **Important symbols/config:** Icon mode (current vs generic), title display, tooltip/action to open manager.
- **Dependencies:** Applet QML and activity manager integration.
- **Integration role:** Small bridge applet for activity management access.
- **Risks:** Minimal file; mostly consistency risk with other activity-related modules.
- **Study notes:** Align terminology with pager and shell activity-manager strings.

## `sources/desktop/plasma-desktop/po/lt/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for “Show Desktop / Minimize All / Peek” applet.
- **Important symbols/config:** Toggle actions and tooltip subtitles for restore/minimize/peek behaviors.
- **Dependencies:** `MinimizeAllController.qml`, `PeekController.qml`, applet main QML.
- **Integration role:** User-facing labels for desktop-exposure actions.
- **Risks:** Subtle distinction between “minimize all” and “peek” must stay clear.
- **Study notes:** Confirm consistent imperative verbs across tooltip and menu forms.

## `sources/desktop/plasma-desktop/po/lt/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Large Lithuanian localization for Task Manager applet (appearance, grouping, sorting, context menu, media controls, tooltips).
- **Important symbols/config:** Extensive config sections (`ConfigAppearance.qml`, `ConfigBehavior.qml`), dynamic context menu actions, activity/desktop move/pin actions, audio indicators, plural message badges.
- **Dependencies:** Task backend C++ (`backend.cpp`) + rich QML UI.
- **Integration role:** Core translation surface for daily window/task workflows.
- **Risks:** Very high complexity and many conditionally shown strings; inconsistency can cause real workflow friction.
- **Study notes:** Prioritize terminology harmonization with Window List, Pager, and KWin actions.

## `sources/desktop/plasma-desktop/po/lt/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash applet status and menu.
- **Important symbols/config:** Status triad (`Emptying`, item count plural, `Empty`), menu actions (`Open`, `Empty`, settings).
- **Dependencies:** Trash applet QML.
- **Integration role:** Small but frequently visible status widget localization.
- **Risks:** Plural handling correctness is essential.
- **Study notes:** Validate Lithuanian plural forms against runtime counts.

## `sources/desktop/plasma-desktop/po/lt/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Lithuanian strings for Window List applet configuration and empty state.
- **Important symbols/config:** Active app display mode, hover-open delay, filtering by desktop/activity/screen/minimized, sorting modes.
- **Dependencies:** Window-list QML and window model metadata.
- **Integration role:** Localizes alternative task-switching/list widget.
- **Risks:** Behavior labels (“open on hover” delay, filtering scope) must be precise.
- **Study notes:** Compare with Task Manager filter/sort wording for consistency.

## `sources/desktop/plasma-desktop/po/lt/plasma_runner_keys.po`
- **Purpose:** Localization for KRunner “keys/shortcuts” runner.
- **Important symbols/config:** Usage-tip query description and `%1 - %2` action-app label format.
- **Dependencies:** `keysrunner.cpp`, KRunner framework.
- **Integration role:** Exposes translated help and result formatting in command runner.
- **Risks:** Small file; format-string integrity is critical.
- **Study notes:** Confirm `:q:` placeholder meaning stays understandable in Lithuanian.

## `sources/desktop/plasma-desktop/po/lt/plasma_runner_kwin.po`
- **Purpose:** Localization for KRunner action opening KWin debug console.
- **Important symbols/config:** Short action label + explanatory description.
- **Dependencies:** `kwin-runner.cpp`, KRunner/KWin.
- **Integration role:** Adds localized entry for advanced debugging action.
- **Risks:** Old revision date; likely stable, but check for upstream message changes.
- **Study notes:** Keep “debug console” naming aligned with other runner entries.

## `sources/desktop/plasma-desktop/po/lt/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for runner keywords/actions opening Plasma/KWin interactive consoles (with optional script path).
- **Important symbols/config:** Keyword msgctxt entries (`desktop console`, `wm console`, variants with `:q:`), action descriptions.
- **Dependencies:** `plasma-desktop-runner.cpp`, KRunner.
- **Integration role:** Provides translated discoverability for developer-oriented runner commands.
- **Risks:** Keyword translation affects command discoverability/compatibility expectations.
- **Study notes:** Verify whether localized keywords are additive vs replacing English triggers in runtime behavior.

## `sources/desktop/plasma-desktop/po/lt/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Major shell-wide Lithuanian localization: activity manager, widget explorer, applet config dialogs, panel settings, lock screen, edit mode, accessibility descriptions.
- **Important symbols/config:** Very broad QML surface (`contents/configuration/*`, `contents/lockscreen/*`, explorer and panel configuration); includes critical action labels and warnings.
- **Dependencies:** Plasma shell QML stack, panel/desktops management, lockscreen/auth integrations, activities subsystem.
- **Integration role:** Central language layer for core desktop-shell UX and configuration.
- **Risks:** High impact and high churn area; inconsistencies here propagate everywhere.
- **Study notes:** Treat as canonical terminology source for panel/widget/activity/lockscreen wording across other PO files.

## `sources/desktop/plasma-desktop/po/lt/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Localization for panel toolbox entry action.
- **Important symbols/config:** Accessible name/description for “Configure Panel…”.
- **Dependencies:** Toolbox QML.
- **Integration role:** Provides localized accessibility text for opening panel configuration.
- **Risks:** Tiny file; accessibility wording should match shell/panel config labels exactly.
- **Study notes:** Keep in sync with `plasma_applet_org.kde.panel.po` and shell panel config strings.

## `sources/desktop/plasma-desktop/po/lt/plasmaactivitymanager.po`
- **Purpose:** Lithuanian localization for activity manager backend time-relative usage strings and activity switch actions.
- **Important symbols/config:** Relative-time plural messages (`Used %1 days/months/hours/minutes ago`), “Walk through activities” actions.
- **Dependencies:** `sortedactivitiesmodel.cpp`, `switcherbackend.cpp`.
- **Integration role:** Supplies recency labels in activity switcher/manager UI.
- **Risks:** Relative-time grammar/plurals are easy to get wrong; old PO revision date (2024) vs newer POT.
- **Study notes:** Verify plural-category correctness for Lithuanian across all time units.

