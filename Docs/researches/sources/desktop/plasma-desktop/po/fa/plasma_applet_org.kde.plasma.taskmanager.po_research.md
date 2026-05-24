# Research: sources/desktop/plasma-desktop/po/fa/plasma_applet_org.kde.plasma.taskmanager.po

Source group: `group-012050-391ee61bea18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/fa/kaccess.po`
- **Purpose:** Persian localization for `kaccess` (accessibility daemon/tool) prompts, notifications, and shortcuts.
- **Important symbols/config:** Dense `msgid` set from `kaccess.cpp`/`main.cpp`; `msgctxt` used for translator metadata and shortcut category; `Plural-Forms: nplurals=2; plural=(n > 1);`.
- **Dependencies:** Tied to AccessX features (Slow/Bounce/Sticky/Mouse keys), modifier/lock-key state messaging, and KDE notification/confirmation UI strings.
- **Integration role:** User-facing runtime text for accessibility state changes and confirmation dialogs.
- **Risks:** Multiple semantic mismatches (notably some “inactive” English strings translated as “active”), several `fuzzy` entries, and mixed terminology consistency.
- **Study notes:** Prioritize QA on lock-key active/inactive lines and fuzzy entries near shortcut category naming.

### `sources/desktop/plasma-desktop/po/fa/kcm_access.po`
- **Purpose:** Persian localization for Accessibility KCM (Keyboard, Bell, Zoom/Magnifier, Screen Reader, Colorblindness, etc.).
- **Important symbols/config:** Many `.kcfg` labels and QML UI strings; substantial `msgctxt` usage for accessibility semantics.
- **Dependencies:** KCM backend (`kcmaccess.cpp`), multiple QML pages, KWin effects, Orca integration.
- **Integration role:** Controls text across modern accessibility settings UI.
- **Risks:** Very stale (`PO-Revision-Date: 2007`) with many empty `msgstr`; heavy untranslated surface likely falls back to English.
- **Study notes:** High-priority modernization file; batch-filling empty strings and resolving fuzzy legacy terms will significantly improve coverage.

### `sources/desktop/plasma-desktop/po/fa/kcm_desktoppaths.po`
- **Purpose:** Persian localization for desktop user-folders/path settings KCM.
- **Important symbols/config:** Labels/tooltips for Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects folders.
- **Dependencies:** QML (`ui/main.qml`, `ui/UrlRequester.qml`) path chooser UI.
- **Integration role:** Text shown when configuring default user directories.
- **Risks:** Old revision date (2011), many fuzzy/empty modern strings; potential outdated wording (“movies” vs “videos” transitions).
- **Study notes:** Validate terminology consistency for folder names and ensure all new tooltip strings are translated.

### `sources/desktop/plasma-desktop/po/fa/kcm_device_automounter.po`
- **Purpose:** Persian localization for removable-device automount KCM.
- **Important symbols/config:** Strings for “on login/on attach,” known/attached/disconnected device groups, per-device overrides.
- **Dependencies:** `DeviceAutomounterKCM.ui`, `DeviceModel.cpp`; Solid device concepts (`UDI`).
- **Integration role:** Explains automount policy and per-device behavior in UI.
- **Risks:** Fuzzy critical policy text may invert user understanding (checked/unchecked logic for unknown devices).
- **Study notes:** Re-verify policy phrasing around “automatically mount unknown/removable media” to avoid behavioral misunderstanding.

### `sources/desktop/plasma-desktop/po/fa/kcm_kded.po`
- **Purpose:** Persian localization for background services manager KCM (`kded6` services).
- **Important symbols/config:** Start/stop error strings; service filters (“All/Running/Not Running”); startup toggle actions.
- **Dependencies:** `kcmkded.cpp` and QML service-management UI.
- **Integration role:** User feedback for controlling KDE background services.
- **Risks:** Old translation with new runtime/status lines mostly untranslated; weak error clarity in Persian path.
- **Study notes:** Focus on translating new inline status messages and service action descriptions first.

### `sources/desktop/plasma-desktop/po/fa/kcm_keyboard.po`
- **Purpose:** Persian localization for Keyboard KCM (layouts, switching, repeat, shortcuts, model, NumLock).
- **Important symbols/config:** Many modern QML labels and accessibility contexts; `bindings.cpp` keyboard-layout switch actions.
- **Dependencies:** Keyboard model/layout backend (`keyboardmodel.cpp`, `xkboptionsmodel.cpp`) + QML configuration pages.
- **Integration role:** Main locale text for keyboard behavior and layout switching UX.
- **Risks:** Very stale (`2008`) with large untranslated modern UI; potential mismatch with Wayland/X11-specific guidance.
- **Study notes:** High-impact file for everyday UX; prioritize layout/switching pages and repeat settings labels.

### `sources/desktop/plasma-desktop/po/fa/kcm_smserver.po`
- **Purpose:** Persian localization for session management KCM (logout confirmation, restore mode, firmware reboot option).
- **Important symbols/config:** `.kcfg` entries (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`) and modern QML explanatory text.
- **Dependencies:** Session manager settings and firmware-restart integration messaging.
- **Integration role:** Governs localized explanations of login/session-restore behavior.
- **Risks:** Old revision and many untranslated new strings (UEFI/firmware-specific text especially).
- **Study notes:** Translate and review nuanced session-restore explanations to avoid user confusion.

### `sources/desktop/plasma-desktop/po/fa/kcm_solid_actions.po`
- **Purpose:** Persian localization for Solid device action editor (rule-based actions on device events).
- **Important symbols/config:** Predicate/action editor terms (“Property Match,” conjunction/disjunction, interface match, command placeholders `%f/%d/%i`).
- **Dependencies:** `ActionEditor`, `PredicateItem`, `SolidActions` UI and parser.
- **Integration role:** Localized authoring/validation messages for custom device-triggered actions.
- **Risks:** Many empty translations in validation/error-heavy paths; weak localization can hinder advanced configuration.
- **Study notes:** Preserve technical precision for predicate logic terms and command placeholder documentation.

### `sources/desktop/plasma-desktop/po/fa/kcmkclock.po`
- **Purpose:** Persian localization for Date & Time KCM.
- **Important symbols/config:** Date/time auto-sync toggle, timezone tab, permission/error messages.
- **Dependencies:** `dtime.cpp`, `main.cpp`, `dateandtime.ui`; NTP/timezone backend operations.
- **Integration role:** User guidance and error feedback when changing system clock/timezone.
- **Risks:** Some new failure messages untranslated; outdated wording about root/System Settings context.
- **Study notes:** Ensure NTP and timezone failure strings are translated clearly for troubleshooting.

### `sources/desktop/plasma-desktop/po/fa/kcmmouse.po`
- **Purpose:** Persian localization for Mouse/Pointer KCM.
- **Important symbols/config:** Device selection, handedness swap, pointer/scroll speed, acceleration, extra-button bindings.
- **Dependencies:** Backend abstraction (`kcm.cpp`, Wayland backend) and QML (`main.qml`, `bindings.qml`).
- **Integration role:** Runtime text for pointer-device configuration and binding flows.
- **Risks:** Many modern strings untranslated; backend error messages in English reduce diagnosability.
- **Study notes:** Prioritize translating dynamic device/error messages and extra-button binding prompts.

### `sources/desktop/plasma-desktop/po/fa/knetattach.po`
- **Purpose:** Persian localization for Network Folder Wizard (`knetattach`).
- **Important symbols/config:** Wizard flow text for WebDAV/SSH/FTP/SMB setup and save/connect actions.
- **Dependencies:** `knetattach.cpp`, `.ui` wizard pages.
- **Integration role:** Onboarding text for creating remote folder shortcuts/connections.
- **Risks:** Older but comparatively complete; terminology consistency (FTP/SMB/WebFolder) may still need modernization.
- **Study notes:** Low-to-medium urgency versus other files; mainly style/consistency pass.

### `sources/desktop/plasma-desktop/po/fa/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Persian localization for Plasma desktop containment/folder view applet configuration and context actions.
- **Important symbols/config:** Config pages (Location/Icons/Filter), folder view sorting/arrangement, previews, desktop actions.
- **Dependencies:** QML config/UI files and folder plugin C++ (`foldermodel.cpp`, `viewpropertiesmenu.cpp`).
- **Integration role:** Core desktop icon/folder behavior text and context-menu commands.
- **Risks:** Very large and heavily stale; many new strings untranslated/fuzzy; high user visibility.
- **Study notes:** High-priority localization target; start with config pages and frequent context-menu actions.

### `sources/desktop/plasma-desktop/po/fa/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Persian localization for virtual desktop/activity Pager applet.
- **Important symbols/config:** Layout/text-display options, wrapping behavior, context-menu actions for desktop/activity management.
- **Dependencies:** Pager QML config and runtime UI.
- **Integration role:** Labels/tooltips for switching desktops/activities.
- **Risks:** Most modern strings untranslated; legacy Persian entries only partially applicable.
- **Study notes:** Translate config options and context-menu actions first to restore usability.

### `sources/desktop/plasma-desktop/po/fa/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Persian localization for Task Manager applet (appearance, grouping, sorting, context menu, tooltips, media controls).
- **Important symbols/config:** Extensive QML-driven options; dynamic text for windows/desktops/activities/audio states.
- **Dependencies:** Task manager backend + many QML components (`ConfigAppearance`, `ConfigBehavior`, `ContextMenu`, `ToolTipInstance`).
- **Integration role:** One of the most frequently seen Plasma UI surfaces.
- **Risks:** Extremely large untranslated set; accessibility/behavior descriptions missing in Persian; high UX impact.
- **Study notes:** Top priority after desktop containment/accessibility; cover configuration labels and common context actions first.

### `sources/desktop/plasma-desktop/po/fa/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Persian localization for Trash applet status and actions.
- **Important symbols/config:** Widget title/status (“Emptying…”, item count) and menu actions (“Open”, “Empty”, settings).
- **Dependencies:** Trash applet QML (`main.qml`).
- **Integration role:** Small but high-frequency widget text.
- **Risks:** Current entries mostly untranslated; visible English fallback in daily workflow.
- **Study notes:** Quick-win file; short string set can be completed rapidly.

