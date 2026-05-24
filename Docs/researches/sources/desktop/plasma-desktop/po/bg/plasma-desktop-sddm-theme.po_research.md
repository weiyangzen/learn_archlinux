# Research: sources/desktop/plasma-desktop/po/bg/plasma-desktop-sddm-theme.po

Source group: `group-011952-0f3ac33bdc5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/bg/kaccess.po`
- **Purpose:** Bulgarian localization for the `kaccess` accessibility helper daemon (AccessX state changes, confirmations, and notifications).
- **Important symbols/config:** Modifier-key state messages (Shift/Ctrl/Alt/Win/Meta/Super/Hyper/AltGraph), lock-key notifications, AccessX feature names (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`), multi-placeholder dialogs (`%1`…`%4`).
- **Dependencies:** `kaccess.cpp`, `main.cpp`, KDE i18n (`kde-format`), shortcut category and notification UI.
- **Integration role:** Supplies runtime spoken/visual status text and confirmation dialog wording when gestures/apps toggle accessibility features.
- **Risks:** Many similar strings with placeholders; easy to introduce mismatch/ambiguity in activation vs deactivation prompts.
- **Study notes:** Verify placeholder ordering and quote style consistency for all “activate/deactivate” variants.

### `sources/desktop/plasma-desktop/po/bg/kcm_access.po`
- **Purpose:** Localization for the Accessibility KCM (QML tabs + backend error strings).
- **Important symbols/config:** Large `.kcfg` surface for keyboard gestures, bell, filters, sticky/mouse keys, screen reader, zoom/magnifier, shake pointer, invert/color-blindness plugins.
- **Dependencies:** `kcmaccess.cpp`, many `ui/*.qml`, KWin effects, Orca integration (`gsettings`, `orca --setup`).
- **Integration role:** End-user text for configuring accessibility behavior across input, visual effects, and notifications.
- **Risks:** One untranslated entry (`"Sharpen screen content while zoomed in"` has empty `msgstr`); many pluralized units (`ms`, `min`) and accessibility contexts.
- **Study notes:** Prioritize untranslated/fuzzy checks and confirm technical terms stay consistent across tabs.

### `sources/desktop/plasma-desktop/po/bg/kcm_activities.po`
- **Purpose:** Localization for Activities settings/editor.
- **Important symbols/config:** Activity create/edit/delete flow, per-activity permissions (tracking, auto screen-off, auto sleep/shutdown), switch shortcut.
- **Dependencies:** `activityconfig.cpp`, `ui/ActivityEditor.qml`, `ui/main.qml`.
- **Integration role:** Provides strings for activity lifecycle and behavior toggles in System Settings.
- **Risks:** `%1` activity-name insertion appears in destructive prompts; must remain clear and unambiguous.
- **Study notes:** Check consistency between “Create New Activity” and edit dialog wording.

### `sources/desktop/plasma-desktop/po/bg/kcm_baloofile.po`
- **Purpose:** Localization for File Search/Baloo indexing KCM.
- **Important symbols/config:** Index scope modes (none/names-only/names+contents), hidden files toggle, include/exclude locations, pause/resume/delete-index actions.
- **Dependencies:** `ui/main.qml`, Baloo indexer state/progress reporting.
- **Integration role:** User-facing controls and warnings for enabling/disabling indexing and managing index storage.
- **Risks:** High-impact warning text about deleting index data; mistranslation could mislead on data-loss/time cost.
- **Study notes:** Validate status/progress strings (`%1, %2% complete`) and storage-space placeholder `%1`.

### `sources/desktop/plasma-desktop/po/bg/kcm_desktoppaths.po`
- **Purpose:** Localization for standard user-folder path configuration.
- **Important symbols/config:** Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates and new `Projects folder` labels/tooltips.
- **Dependencies:** `ui/main.qml`, `ui/UrlRequester.qml`.
- **Integration role:** Text labels and accessibility descriptions for selecting default content locations.
- **Risks:** `Projects folder` entries are marked fuzzy and currently inherit unrelated old translations (“Pictures/documents”), likely incorrect.
- **Study notes:** Fix fuzzy entries first; this is a visible settings regression risk.

### `sources/desktop/plasma-desktop/po/bg/kcm_device_automounter.po`
- **Purpose:** Localization for removable-device automount policy KCM.
- **Important symbols/config:** Global and per-device automount (`On Login`, `On Attach`), remembered vs unknown devices, “Forget Device”.
- **Dependencies:** `DeviceAutomounterKCM.ui`, `DeviceModel.cpp`.
- **Integration role:** Explains automount semantics and exposes per-device policy states.
- **Risks:** Long explanatory strings can easily invert meaning (“checked/unchecked” logic); accuracy is critical.
- **Study notes:** Re-verify wording around “never mounted before” and remembered-device behavior.

### `sources/desktop/plasma-desktop/po/bg/kcm_gamecontroller.po`
- **Purpose:** Localization for game controller settings/testing KCM.
- **Important symbols/config:** Device class/type taxonomy (XBox, DualShock, Joy-Con, etc.), button/axis labels, pointer-and-keyboard emulation toggle.
- **Dependencies:** `device.cpp`, model classes, `ui/main.qml`.
- **Integration role:** Device inspection and interaction text for controller mapping/diagnostics.
- **Risks:** Hardware naming and technical terms must stay exact; mistranslation harms device identification.
- **Study notes:** Check capitalization/brand consistency and button naming conventions.

### `sources/desktop/plasma-desktop/po/bg/kcm_kded.po`
- **Purpose:** Localization for KDE background services (`kded6`) manager KCM.
- **Important symbols/config:** Start/stop errors, startup autoload toggles, running/not-running filters, grouped service lists.
- **Dependencies:** `kcmkded.cpp`, `ui/main.qml`, kded service manager.
- **Integration role:** Text around service lifecycle operations and restart side effects.
- **Risks:** Error string typo in source context (“saved changed”) exists; translators may mirror awkward wording.
- **Study notes:** Ensure action labels (`Start/Stop %1`) and global status messages are consistent.

### `sources/desktop/plasma-desktop/po/bg/kcm_keyboard.po`
- **Purpose:** Localization for keyboard model/layout/switching KCM (including preview app).
- **Important symbols/config:** Layout switching shortcuts, NumLock startup policy, repeat delay/rate, spare layouts, XKB options.
- **Dependencies:** `bindings.cpp`, `keyboardmodel.cpp`, `ui/*.qml`, `xkboptionsmodel.cpp`, `tastenbrett/main.cpp`.
- **Integration role:** Core UI text for keyboard behavior and multilingual layout workflows.
- **Risks:** Many shortcut-related phrases with close meaning; ambiguity can break user expectation.
- **Study notes:** Verify “legacy shortcuts” explanation and singular/plural shortcut counts.

### `sources/desktop/plasma-desktop/po/bg/kcm_keys.po`
- **Purpose:** Localization for global shortcuts KCM (applications/commands/system services/common actions).
- **Important symbols/config:** Conflict resolution prompts, import/export scheme flow (`*.kksrc`), add/edit command dialogs, default vs custom shortcuts.
- **Dependencies:** `kcm_keys.cpp`, `globalaccelmodel.cpp`, `ui/main.qml`, `ui/ShortcutActionDelegate.qml`.
- **Integration role:** Manages editing, conflict handling, and persistence of global key bindings.
- **Risks:** Multi-placeholder conflict dialogs are sensitive; wrong actor/action mapping is confusing.
- **Study notes:** Validate shortcut capture/edit wording and export/import accessibility labels.

### `sources/desktop/plasma-desktop/po/bg/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior/settings KCM.
- **Important symbols/config:** Position (`Top/Center`), history modes (`Disabled/Suggestions/Auto-complete`), clear history scope by activity, plugin configuration entry.
- **Dependencies:** `ui/main.qml`, activity-aware history backend.
- **Integration role:** Provides lightweight runtime behavior controls for KRunner UI and history.
- **Risks:** Activity-scoped deletion text must be precise to avoid accidental over-clear.
- **Study notes:** Confirm consistency with related Plasma Search plugin configuration wording.

### `sources/desktop/plasma-desktop/po/bg/kcm_landingpage.po`
- **Purpose:** Localization for settings landing page (theme/behavior quick controls).
- **Important symbols/config:** `kcfg` entries for color scheme, single-click, auto look-and-feel switching, animation speed.
- **Dependencies:** `landingpage_kdeglobalssettings.kcfg`, `ui/LookAndFeelBox.qml`, `ui/main.qml`.
- **Integration role:** Entry-point UX text for common appearance/behavior switches.
- **Risks:** Day/night automatic theme tooltip contains two placeholders; ordering must remain correct.
- **Study notes:** Cross-check click-behavior terms against `kcm_workspace` to avoid divergence.

### `sources/desktop/plasma-desktop/po/bg/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma Search plugin manager and KRunner plugin installer.
- **Important symbols/config:** Favorite/available plugins, install/uninstall confirmation and security risk messaging, PackageKit/script paths.
- **Dependencies:** `plasmasearch/ui/main.qml`, `plugininstaller/*` C++ classes.
- **Integration role:** Combines plugin prioritization UI with trusted-install flow and warnings.
- **Risks:** Security warnings are critical; softened wording could reduce user caution.
- **Study notes:** Validate command/script-related strings and failure diagnostics for actionable clarity.

### `sources/desktop/plasma-desktop/po/bg/kcm_recentFiles.po`
- **Purpose:** Localization for recent-files/activity-history retention settings.
- **Important symbols/config:** Retention horizon (`Forever` or months), forget intervals (hour/day/all), app allow/block lists.
- **Dependencies:** `kactivitymanagerd_plugins_settings.kcfg`, `kcm_recentFiles.cpp`, `ui/RecentFiles.ui`.
- **Integration role:** Privacy/history controls for activity tracking.
- **Risks:** Time-range options must be exact; wrong translation changes privacy expectations.
- **Study notes:** Check plural handling for “month/months” and “For %N months” composition.

### `sources/desktop/plasma-desktop/po/bg/kcm_smserver.po`
- **Purpose:** Localization for session management and logout behavior KCM.
- **Important symbols/config:** Logout confirmation, session-restore modes, ignored apps list syntax, firmware/UEFI reboot request.
- **Dependencies:** `smserversettings.kcfg`, `ui/main.qml`.
- **Integration role:** Controls startup session restore policy and firmware-entry workflow.
- **Risks:** Firmware vs UEFI wording is platform-sensitive; mismatch can confuse reboot intent.
- **Study notes:** Confirm ignored-apps hint syntax (`comma`/`colon`) remains clear.

### `sources/desktop/plasma-desktop/po/bg/kcm_solid_actions.po`
- **Purpose:** Localization for custom Solid device action editor (legacy QWidget KCM).
- **Important symbols/config:** Predicate types (property match/conjunction/disjunction/interface match), command expansions (`%f`, `%d`, `%i`), action CRUD.
- **Dependencies:** `ActionEditor.*`, `PredicateItem.cpp`, `SolidActions.*`, UI `.ui` forms.
- **Integration role:** Enables rule-based hardware actions via desktop-file style commands.
- **Risks:** Predicate semantics are technical; mistranslation can invert logic conditions.
- **Study notes:** Re-check `%f/%d/%i` token descriptions and “contains vs equals” wording.

### `sources/desktop/plasma-desktop/po/bg/kcm_splashscreen.po`
- **Purpose:** Localization for splash screen theme selector KCM.
- **Important symbols/config:** “None” engine/theme choice, preview/remove actions, protection against deleting active/system themes.
- **Dependencies:** `kcm.cpp`, `splashscreensettings.kcfg`, `ui/main.qml`.
- **Integration role:** Theme management text around startup splash behavior.
- **Risks:** Deletion constraints must be explicit to avoid user confusion.
- **Study notes:** Ensure tooltip distinctions (active vs system-installed theme) remain clear.

### `sources/desktop/plasma-desktop/po/bg/kcm_tablet.po`
- **Purpose:** Localization for drawing tablet configuration/testing KCM.
- **Important symbols/config:** Mapping modes, orientation, pen/pad button actions, calibration workflow, pressure curve and range, tester event log.
- **Dependencies:** `kcmtablet.cpp`, `inputsequence.cpp`, extensive `ui/*.qml`.
- **Integration role:** End-to-end tablet setup for display mapping, stylus behavior, pad bindings.
- **Risks:** Dense technical UI; translation errors in action types (“Defer to application”, key/mouse/pen events) can misconfigure input.
- **Study notes:** Verify placeholders in event logs and calibration timeout messaging.

### `sources/desktop/plasma-desktop/po/bg/kcm_touchpad.po`
- **Purpose:** Localization for touchpad settings KCM (X11 and Wayland backends).
- **Important symbols/config:** Enable/disable, disable-while-typing/mouse-connected, acceleration, scroll mode/direction, click/tap/gesture behavior.
- **Dependencies:** backend C++ (`kwin_wayland`, `x11`), `kcm.cpp`, `ui/main.qml`.
- **Integration role:** Runtime pointer behavior tuning with backend error surfacing.
- **Risks:** Multiple mutually exclusive click/scroll modes; wording must avoid ambiguity.
- **Study notes:** Validate contextual help text with latency/gesture side-effect descriptions.

### `sources/desktop/plasma-desktop/po/bg/kcm_touchscreen.po`
- **Purpose:** Localization for touchscreen-to-display mapping KCM.
- **Important symbols/config:** Automatic target display option, device enable toggle, display mapping list labels.
- **Dependencies:** `kcmtouchscreen.cpp`, `ui/main.qml`.
- **Integration role:** Minimal UI for selecting target output and device state.
- **Risks:** Limited string set, but device/display terminology must stay exact.
- **Study notes:** Check placeholder formatting in model geometry string `%1 - (%2,%3 %4×%5)`.

### `sources/desktop/plasma-desktop/po/bg/kcm_workspace.po`
- **Purpose:** Localization for general workspace behavior (Plasma UI, scrolling, clicking, DnD, tablet mode).
- **Important symbols/config:** Tooltips/OSD toggles, scrollbar click behavior, smooth scrolling, single vs double click, middle-click paste, drag-drop default, tablet mode policy.
- **Dependencies:** `ui/main.qml`, `workspaceoptions_*settings.kcfg`.
- **Integration role:** Cross-cutting defaults used by multiple apps/widgets.
- **Risks:** Contains fuzzy-marked entries around radio options; potential wording drift for tablet-mode states.
- **Study notes:** Align terms with `kcm_landingpage` and input KCMs to keep behavior language consistent.

### `sources/desktop/plasma-desktop/po/bg/kcmkclock.po`
- **Purpose:** Localization for Date & Time KCM (legacy UI).
- **Important symbols/config:** Automatic date/time toggle, timezone tab, permission/error messages (`Unable to set timezone/time`).
- **Dependencies:** `dateandtime.ui`, `dtime.cpp`, `main.cpp`.
- **Integration role:** System clock and timezone setup text, including privileged-operation guidance.
- **Risks:** Older translation revision (2024) vs newer POT; potential stale strings.
- **Study notes:** Revisit legacy NTP/time-server messaging if source changes continue.

### `sources/desktop/plasma-desktop/po/bg/kcmmouse.po`
- **Purpose:** Localization for mouse settings KCM, including extra-button bindings.
- **Important symbols/config:** Enable device, button swap/simultaneous middle-click, pointer accel/speed, scroll speed/direction, hold-middle-to-scroll, extra button keybinding capture flow.
- **Dependencies:** `kcm.cpp`, backend code, `ui/main.qml`, `ui/bindings.qml`.
- **Integration role:** Standard pointer-device tuning and advanced mouse-button mapping.
- **Risks:** Similar to touchpad: mode wording can be misread; tooltips describe side effects and must remain precise.
- **Study notes:** Ensure binding dialog prompts clearly distinguish “press mouse button” vs “enter key combination.”

### `sources/desktop/plasma-desktop/po/bg/kcmqtquicksettings.po`
- **Purpose:** Localization for low-level QtQuick rendering settings KCM.
- **Important symbols/config:** Scene graph backend (`Automatic/OpenGL/Software/Vulkan`), render loop (`Automatic/Basic/Threaded`), force GL core profile.
- **Dependencies:** `kcmqtquicksettingswidget.ui`.
- **Integration role:** Expert-only rendering overrides affecting Plasma stability/performance.
- **Risks:** Safety warning text is critical; mistranslation can understate breakage risk.
- **Study notes:** Keep backend names unaltered and technically recognizable.

### `sources/desktop/plasma-desktop/po/bg/knetattach.po`
- **Purpose:** Localization for “Network Folder Wizard” (WebDAV/SSH/FTP/SMB).
- **Important symbols/config:** Protocol-specific setup guidance, server/user/port/folder fields, encryption toggle, save-and-connect actions.
- **Dependencies:** `knetattach.cpp`, `knetattach.ui`, `main.cpp`.
- **Integration role:** Guided creation of remote-folder entries and connection attempts.
- **Risks:** Translation is old (2022) relative to POT; potential drift in modern UI wording.
- **Study notes:** Verify brand/protocol naming consistency and error actionability (“Unable to connect to server”).

### `sources/desktop/plasma-desktop/po/bg/org.kde.plasma.emojier.po`
- **Purpose:** Localization for Emoji Selector app and UI categories.
- **Important symbols/config:** Search, recent/history clear, skin tone variants, copy character/description actions, category labels.
- **Dependencies:** `app/emojier.cpp`, `app/ui/*.qml`, `emojicategory.cpp`.
- **Integration role:** User-facing emoji browsing/copying with variant selection flow.
- **Risks:** Untranslated `"Search"` and fuzzy skin-tone button text now expects `%1` (`"Skin tone: %1"`), risking missing dynamic value.
- **Study notes:** Fix untranslated/fuzzy items and verify emoji+label combinations render correctly.

### `sources/desktop/plasma-desktop/po/bg/plasma-desktop-sddm-theme.po`
- **Purpose:** Localization for Plasma SDDM login theme.
- **Important symbols/config:** Username/password placeholders, login action, power actions (sleep/restart/shutdown/hibernate), session/layout chooser labels, Caps Lock and login-failed status.
- **Dependencies:** SDDM theme QML (`Main.qml`, `Login.qml`, `KeyboardButton.qml`, `SessionButton.qml`).
- **Integration role:** Text shown on lock/login greeter path; high visibility.
- **Risks:** Authentication/power labels are safety-critical; ambiguity can cause wrong action at login screen.
- **Study notes:** Confirm concise wording and accessibility labels for icon-only controls.

