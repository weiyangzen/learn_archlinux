# Research: sources/desktop/plasma-desktop/po/xh/plasma_applet_org.kde.desktopcontainment.po

Source group: `group-012385-42cd389185f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/xh/kaccess.po`
- **Purpose:** Xhosa localization catalog for `kaccess` (Plasma accessibility helper/daemon UI and notifications), especially AccessX state-change prompts.
- **Important symbols/config:** Modifier/locking key state messages (`Shift`, `Control`, `AltGraph`, `Num Lock`, etc.), AccessX feature toggles (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`), confirmation-dialog decision text, and shortcut category labels (`Accessibility`).
- **Dependencies:** Strings are bound to `kaccess.cpp`/`main.cpp` via KDE i18n (`kde-format`, `msgctxt`), plus runtime integration with keyboard accessibility features and notifications.
- **Integration role:** Provides user-facing text for gesture-triggered accessibility changes and warning dialogs; impacts trust/safety UX when features auto-toggle.
- **Risks:** Many `msgstr` are empty; several `fuzzy` markers; very old translator metadata vs new POT date indicates likely incomplete and stale localization. Missing translations in warning/confirmation flows can degrade accessibility UX.
- **Study notes:** Verify placeholder-bearing strings (`%1..%4`) and punctuation consistency; audit accelerator markers (`&`) and context disambiguation to avoid mistranslation collisions.

## FILE: `sources/desktop/plasma-desktop/po/xh/kcm_access.po`
- **Purpose:** Xhosa localization for Accessibility KCM (System Settings module) including keyboard/mouse/accessibility effects and screen reader controls.
- **Important symbols/config:** Large set of `.kcfg` entries (e.g., `Use Gestures`, `StickyKeys`, `VisibleBell`, `Enabled` for screen reader/plugins), QML section labels/options across `ActivationShortcuts.qml`, `Bell.qml`, `KeyboardFilters.qml`, `ZoomMagnifier.qml`, etc.
- **Dependencies:** KCM frontend QML + generated KConfigXT settings files; integrates with KWin effects (invert/zoom/shake pointer), Orca (`gsettings`, `orca --setup`), notification KCM, and Wayland-specific zoom gesture behavior.
- **Integration role:** Localization surface for nearly all end-user accessibility configuration paths in Plasma.
- **Risks:** High untranslated volume and fuzzy legacy carryover; plural forms (`%1 min`, `%1 ms`, `%1 px`) must be correct; mixed old/new terminology may confuse users; accessibility text quality is critical.
- **Study notes:** Prioritize translation completeness for actionable controls and warnings first (screen reader install/launch, gesture confirmation, bell/keyboard filter semantics).

## FILE: `sources/desktop/plasma-desktop/po/xh/kcm_desktoppaths.po`
- **Purpose:** Xhosa localization for Desktop Paths KCM managing XDG user directories.
- **Important symbols/config:** Folder fields for `Desktop`, `Documents`, `Downloads`, `Videos`, `Pictures`, `Music`, `Public`, `Templates`, `Projects`; chooser action `Choose new location`.
- **Dependencies:** QML UI (`ui/main.qml`, `ui/UrlRequester.qml`) and likely backend writing user-dir path settings (not shown in snippet).
- **Integration role:** User-visible labels/help for default filesystem locations used across apps and desktop shell.
- **Risks:** Mostly fuzzy/empty translations; incorrect wording here can cause misconfiguration of core user directories.
- **Study notes:** Check consistency between “folder/path” terminology and ensure tooltip semantics are preserved (default-open/save behavior, network-share conditions).

## FILE: `sources/desktop/plasma-desktop/po/xh/kcm_kded.po`
- **Purpose:** Xhosa localization for Background Services (`kded6`) management KCM.
- **Important symbols/config:** Start/stop failure messages, restart-apply notices, service filters (`All Services`, `Running`, `Not Running`), startup auto-load toggles.
- **Dependencies:** `kcmkded.cpp` backend error paths and `ui/main.qml` controls; direct runtime dependency on KDE service manager `kded6`.
- **Integration role:** Exposes service lifecycle/status operations and safety messaging in System Settings.
- **Risks:** Error strings partially fuzzy/incomplete; typo in source string (“saved changed”) appears in translatable text and may propagate confusion; operational messages must be clear to avoid misdiagnosis.
- **Study notes:** Validate imperative button strings (`Start %1`/`Stop %1`) and inlinemessage clarity for failure recovery workflows.

## FILE: `sources/desktop/plasma-desktop/po/xh/kcm_keyboard.po`
- **Purpose:** Xhosa localization for Keyboard KCM, layout switching, key repeat, and XKB options.
- **Important symbols/config:** Global shortcuts (`Switch to Next Keyboard Layout`, `Switch to Last-Used`), model/layout dialogs, repeat timing/rate units, switching policy scope (`all windows`, `current window`), legacy shortcut guidance.
- **Dependencies:** `bindings.cpp`, `keyboardmodel.cpp`, preview app (`tastenbrett/main.cpp`), multiple QML forms (`main.qml`, `Switching.qml`, phone variant), XKB option model.
- **Integration role:** Provides all user-facing keyboard configuration language in Plasma settings and related shortcut actions.
- **Risks:** Many untranslated/fuzzy entries; high density of accessibility and unitized strings (`%1 ms`, `repeats/s`) increases risk of inconsistent UX. Old removed strings indicate historical churn and potential terminology drift.
- **Study notes:** Focus review on shortcut-related contexts (`@option:textbox`, legacy vs modern) and geometry/load failure message correctness.

## FILE: `sources/desktop/plasma-desktop/po/xh/kcm_smserver.po`
- **Purpose:** Xhosa localization for Session Management KCM (logout confirmation, session restore mode, firmware-entry-on-restart option).
- **Important symbols/config:** `smserversettings.kcfg` entries (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`), QML groups (`General`, `Session Restore`, `Firmware`), ignored app identifiers field.
- **Dependencies:** KConfigXT + QML UI; integration with session manager behavior and firmware restart request APIs.
- **Integration role:** Governs how Plasma restores apps/windows and presents shutdown/restart UX.
- **Risks:** Partial translation coverage in core decision text can cause wrong user expectations for restore semantics; technical identifier help text must remain precise.
- **Study notes:** Verify translated distinctions between “last logout”, “manually saved”, and “empty session”; preserve examples in ignored-apps hint.

## FILE: `sources/desktop/plasma-desktop/po/xh/kcmkclock.po`
- **Purpose:** Xhosa localization for Date & Time KCM (system time/date, timezone, NTP controls).
- **Important symbols/config:** UI tab titles (`Date and Time`, `Time Zone`), auto-time checkbox, error messages (`Unable to change NTP settings`, set time/timezone failures), explanatory admin-permission text.
- **Dependencies:** `dateandtime.ui`, `dtime.cpp`, `main.cpp`; backend likely requiring privileged operations and NTP service interaction.
- **Integration role:** User communication layer for privileged system clock/timezone configuration.
- **Risks:** Legacy prose translated, but many modern strings empty; errors must be localized clearly because they map to privileged/system-level failure states.
- **Study notes:** Check terminology consistency for timezone vs local time zone and ensure admin guidance remains understandable and not outdated.

## FILE: `sources/desktop/plasma-desktop/po/xh/kcmmouse.po`
- **Purpose:** Xhosa localization for Mouse/Pointer KCM, including device-specific settings and extra-button bindings.
- **Important symbols/config:** Backend/device failure messages, device enable/swap, pointer speed/acceleration, scroll speed/direction, middle-button scrolling emulation warnings, extra button binding workflow.
- **Dependencies:** Backend selection (`kwin_wl_backend.cpp` etc.), `kcm.cpp` lifecycle/error handling, QML pages (`main.qml`, `bindings.qml`), Wayland/KWin input stack.
- **Integration role:** Frontend localization for per-device pointer behavior and advanced input mapping.
- **Risks:** Diagnostic strings mostly untranslated; this reduces debuggability when backend/device errors occur. Safety/tooltips about latency/interference are important and currently untranslated.
- **Study notes:** Prioritize translation of failure/diagnostic text and behavioral warnings, then control labels.

## FILE: `sources/desktop/plasma-desktop/po/xh/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Xhosa localization for Plasma desktop containment/folder view applet (desktop icons view, sorting/filtering/location/config overlay, context menu actions).
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), icon arrangement/sort/view mode controls, file filters, custom location/title, preview plugins dialog, desktop folder context actions (`Refresh`, `Move to Trash`, `Properties`, `Show Target`), warning about too many desktop items.
- **Dependencies:** QML package UI (`package/contents/ui/...`), folder plugin backend (`plugins/folder/foldermodel.cpp`, `viewpropertiesmenu.cpp`, `directorypicker.cpp`), notifications and file operations stack.
- **Integration role:** Major localization surface for desktop icon containment behavior and file-manager-like interactions on the desktop.
- **Risks:** Very large mixed legacy/new catalog with many fuzzy/empty strings; context-heavy menu verbs are easy to mistranslate; incorrect translation could affect destructive-action clarity (`Empty Trash`, `Remove Trash Icon`, etc.).
- **Study notes:** Validate action verbs and object targets carefully, especially where same English word appears in different contexts (`Remove`, `Open`, `Type`, `Date`, `Name`).

