# Research: sources/desktop/plasma-desktop/po/csb/plasma_applet_org.kde.desktopcontainment.po

Source group: `group-011988-f1301141d2bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/csb/kaccess.po`
- **Purpose:** Kashubian localization for `kaccess` (keyboard accessibility helper), covering modifier/locking key state announcements, AccessX gesture confirmations, and activation/deactivation prompts.
- **Important symbols/config:** Header has `Plural-Forms: nplurals=3` and very old `PO-Revision-Date` (2009) vs `POT-Creation-Date` (2026-05-09). Key contexts include shortcut category naming (`"Accessibility"`) and many `%1..%4` parameterized confirmation strings.
- **Dependencies/integration:** Binds to runtime strings in `kaccess.cpp` and `main.cpp`; consumed by KDE i18n in the accessibility daemon/UI.
- **Risks:** Multiple untranslated entries (`msgstr ""`), `#, fuzzy` markers, and at least one semantic inversion (`Meta key is now active/inactive` translations appear swapped), which can mislead users in accessibility-critical flows.
- **Study notes:** Prioritize auditing key-state announcements and all AccessX safety dialogs first; these have high UX/safety impact.

## `sources/desktop/plasma-desktop/po/csb/kcm_access.po`
- **Purpose:** Kashubian localization for the Accessibility KCM (`kcm_access`) including modern QML pages (bell, sticky/slow/bounce keys, mouse nav, screen reader, zoom, colorblindness, invert, shake pointer).
- **Important symbols/config:** Extensive `*.kcfg` labels define settings schema text (e.g., `StickyKeys`, `VisibleBell`, `ScreenReader`, zoom/magnifier toggles). Many new `msgctxt` annotations for accessibility text and usage tips.
- **Dependencies/integration:** Strings map to `kcmaccess.cpp`, multiple `kcmaccessibility*.kcfg`, and `ui/*.qml`; integrated into System Settings and KWin effect controls.
- **Risks:** Large untranslated surface (many empty `msgstr`), fuzzy legacy carryovers, and mismatch between legacy terms and new UI phrasing can produce mixed-language UX and unclear accessibility options.
- **Study notes:** Treat as high-churn modernization target; triage by user-facing tabs in `ui/main.qml` to restore end-to-end consistency.

## `sources/desktop/plasma-desktop/po/csb/kcm_kded.po`
- **Purpose:** Localization for Background Services KCM (`kcmkded`), including service start/stop actions and status/filter UI.
- **Important symbols/config:** Key failure messages (`Failed to start/stop service`), kded notify error string, and list filters (`All Services`, `Running`, `Not Running`).
- **Dependencies/integration:** Binds to `kcmkded.cpp` plus `ui/main.qml`; integrates with `kded6` service manager behavior.
- **Risks:** Core operational/error strings are fuzzy or untranslated, risking poor diagnostics when service control fails.
- **Study notes:** Validate all error paths first, then status/filter labels; these directly affect troubleshooting.

## `sources/desktop/plasma-desktop/po/csb/kcm_keyboard.po`
- **Purpose:** Localization for Keyboard KCM (layout switching, model selection, repeat behavior, per-window/app switching policy, shortcuts, preview tool).
- **Important symbols/config:** Action names in `bindings.cpp`, model formatting (`"%1 | %2"`), and major QML sections (`main.qml`, `Switching.qml`, `LayoutDialog.qml`, `KeyBindings.qml`).
- **Dependencies/integration:** Connected to keyboard stack UI plus XKB option modeling (`xkboptionsmodel.cpp`), and preview app (`tastenbrett/main.cpp`).
- **Risks:** Many modern strings untranslated (especially accessibility labels/tooltips), causing fragmented UI and potential confusion in shortcut/scope semantics.
- **Study notes:** Focus on switching-policy and shortcut text accuracy; these are behavior-defining and easy to mistranslate.

## `sources/desktop/plasma-desktop/po/csb/kcm_smserver.po`
- **Purpose:** Localization for Session Manager KCM (`kcmsmserver`): logout confirmation, session restore mode, ignored apps, firmware-entry-on-reboot controls.
- **Important symbols/config:** `smserversettings.kcfg` entries (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`) and modern firmware-related inline messages.
- **Dependencies/integration:** Used by `ui/main.qml` in System Settings; ties session restore and reboot-to-firmware request flows.
- **Risks:** New firmware/session explanatory text mostly untranslated; users may miss implications of reboot behavior and restore policy.
- **Study notes:** High priority on explanatory paragraphs and the ignored-apps syntax hint, since they encode non-obvious behavior.

## `sources/desktop/plasma-desktop/po/csb/kcmkclock.po`
- **Purpose:** Localization for Date & Time KCM (`kcmkclock`) including date/time editing, timezone selection, and NTP error handling.
- **Important symbols/config:** UI labels from `dateandtime.ui` and runtime failures from `main.cpp` (`Unable to change NTP settings`, set time/timezone failures).
- **Dependencies/integration:** Integrates with privileged system time services and timezone/NTP configuration backend.
- **Risks:** Newly introduced failure messages are untranslated; in admin workflows this weakens error clarity.
- **Study notes:** Verify all privilege-related and backend-failure strings; they are critical for support/debug scenarios.

## `sources/desktop/plasma-desktop/po/csb/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (`knetattach`) covering WebDAV/SSH/FTP/SMB remote folder setup.
- **Important symbols/config:** Protocol-specific instruction templates, connection failure message, and wizard field labels (`Name`, `User`, `Server`, `Port`, `Protocol`, `Folder`).
- **Dependencies/integration:** Maps to `knetattach.cpp`, `knetattach.ui`, and `main.cpp`; integrates with KDE remote URL mounting/bookmarking flow.
- **Risks:** Mostly translated legacy set, but some newer/adjusted labels (e.g., protocol label quality) may lag style/context updates.
- **Study notes:** Good candidate for quick completeness pass rather than deep rewrite.

## `sources/desktop/plasma-desktop/po/csb/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop containment/folder view applet configuration and desktop file interaction menus.
- **Important symbols/config:** Large QML surface (`ConfigLocation`, `ConfigIcons`, `ConfigFilter`, `FolderView*`) plus C++ action/menu strings (`foldermodel.cpp`, `viewpropertiesmenu.cpp`).
- **Dependencies/integration:** Central desktop-shell integration: icon layout, sorting, previews, trash actions, rename behavior, and desktop context actions.
- **Risks:** Very broad untranslated/fuzzy set across both config and runtime menus; inconsistent localization here impacts day-to-day desktop operations heavily.
- **Study notes:** Triage by high-frequency actions first (`Open`, `Move to Trash`, sort/view menus), then advanced config text.

## `sources/desktop/plasma-desktop/po/csb/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for Pager widget (virtual desktop/activity overview and switching behavior).
- **Important symbols/config:** Config options for text mode, layout orientation, wrap navigation, current-desktop click behavior; runtime tooltips and context menu actions.
- **Dependencies/integration:** Used by `qml/configGeneral.qml` and `qml/main.qml`; tied to virtual desktops and activities subsystems.
- **Risks:** Many newly contextualized strings untranslated; ambiguity between “activity” and “virtual desktop” can cause semantic errors if not carefully reviewed.
- **Study notes:** Keep terminology consistent across desktop/activity terms; this file has many paired variants.

## `sources/desktop/plasma-desktop/po/csb/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Localization for Task Manager widget, including appearance/behavior settings, context menu actions, media controls, grouping/sorting, and activity/desktop targeting.
- **Important symbols/config:** High-volume QML keys (`ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `Task.qml`, tooltip components) and backend recent-items actions.
- **Dependencies/integration:** Deep integration with window manager state, audio/media control, activities/desktops, and launcher pinning.
- **Risks:** Massive untranslated scope in highly interactive UI; missing strings in context menus/tooltips reduce usability and can obscure window-management actions.
- **Study notes:** Prioritize context menu verbs and behavior settings first; those are action-critical and most visible.

## `sources/desktop/plasma-desktop/po/csb/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash widget status and context menu actions.
- **Important symbols/config:** Status states (`Emptying…`, item count plural forms, `Empty`) and menu actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies/integration:** Small QML-only widget (`main.qml`) tied to trash backend state.
- **Risks:** Core strings mostly present, but newer action (`Trash Settings…`) is untranslated; minor mixed-language UX risk.
- **Study notes:** Low-complexity file; easy to complete and validate quickly.

## `sources/desktop/plasma-desktop/po/csb/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for Plasma/KWin console KRunner runner keywords and descriptions.
- **Important symbols/config:** Trigger keywords (`desktop console`, `wm console`, and `:q:` variants) and action labels for opening interactive consoles.
- **Dependencies/integration:** Maps to `plasma-desktop-runner.cpp`; integrates with KRunner command discovery.
- **Risks:** Keyword translation choices affect discoverability; fuzzy entries around `wm console` can break consistency between command synonyms and descriptions.
- **Study notes:** Treat keywords as functional tokens; review whether localized keywords should remain stable/alias-friendly for power users.

