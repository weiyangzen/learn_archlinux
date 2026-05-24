# Research: sources/desktop/plasma-desktop/po/br/plasma_applet_org.kde.desktopcontainment.po

Source group: `group-011956-1408f9585045`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/br/kaccess.po`
- **Purpose:** Breton localization for `kaccess` (Plasma accessibility helper), especially runtime notifications and confirmation dialogs for AccessX keyboard features.
- **Important symbols/config:** Strings map to `kaccess.cpp`/`main.cpp` for modifier-state announcements (Shift/Ctrl/Alt/Meta/Super/Hyper/AltGr), lock keys, gesture-triggered activation/deactivation, and screen-reader toggle action.
- **Dependencies (inferred from refs):** KDE i18n system, AccessX keyboard accessibility stack, notification/dialog UI, shortcut category metadata.
- **Integration role:** Provides user-visible text when accessibility features are toggled by gestures/apps, and in accessibility shortcut/action surfaces.
- **Risks:** Many empty `msgstr` and `#, fuzzy` entries; very old `PO-Revision-Date` vs recent POT date; Breton users likely see partial English fallback.
- **Study notes:** Priority review targets are high-frequency runtime messages (gesture confirmations and feature on/off notices) to reduce mixed-language UX.

## `sources/desktop/plasma-desktop/po/br/kcm_access.po`
- **Purpose:** Breton localization for the Accessibility KCM UI (System Settings module).
- **Important symbols/config:** Large coverage of `.kcfg` keys and QML pages: activation shortcuts, bell (audible/visual), sticky/slow/bounce keys, mouse navigation, screen reader, zoom/magnifier, invert, shake pointer, color blindness correction.
- **Dependencies (inferred):** KCM backend (`kcmaccess.cpp`), KWin effects toggles, Orca integration (`orca --setup`, gsettings), notifications KCM, shortcut config UI.
- **Integration role:** Text layer for configuring accessibility behavior and effect plugins across keyboard, pointer, visual, and assistive-reader domains.
- **Risks:** Significant untranslated/fuzzy volume; accessibility text clarity is high-impact, so incomplete localization directly affects usability for the target audience.
- **Study notes:** Validate consistency of terms for “Enable”, timing units (`ms`, `min`), and assistive concepts across all tabs to avoid cognitive friction.

## `sources/desktop/plasma-desktop/po/br/kcm_desktoppaths.po`
- **Purpose:** Breton localization for Desktop Paths KCM (XDG user directory locations).
- **Important symbols/config:** QML labels/tooltips for Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects, plus location picker action.
- **Dependencies (inferred):** KCM QML frontend and path requester component (`ui/UrlRequester.qml`), likely XDG user-dir settings backend.
- **Integration role:** Controls default filesystem locations used by desktop/file dialogs and related workflows.
- **Risks:** Multiple fuzzy/empty translations; terminology drift from old “path” wording to newer “folder” wording may create inconsistency.
- **Study notes:** Obsolete block shows major historical scope changes (legacy Konqueror-related text); current active scope is narrowly folder-location management.

## `sources/desktop/plasma-desktop/po/br/kcm_kded.po`
- **Purpose:** Breton localization for KDED background services manager KCM.
- **Important symbols/config:** Service start/stop failure strings, runtime status filters (“All/Running/Not Running”), startup autoload toggles, inline notices about `kded6` state/restart effects.
- **Dependencies (inferred):** `kcmkded.cpp` backend and `kded6` service manager communication.
- **Integration role:** User-facing control plane for enabling/disabling and manually starting/stopping KDE background services.
- **Risks:** Old translation state with fuzzy entries; operational/error messaging accuracy matters for troubleshooting.
- **Study notes:** Check wording around automatic restart side effects and “load-on-demand” semantics; these are key to correct operator expectations.

## `sources/desktop/plasma-desktop/po/br/kcm_keyboard.po`
- **Purpose:** Breton localization for Keyboard KCM and keyboard preview utility.
- **Important symbols/config:** Layout switching actions (`bindings.cpp`), keyboard model naming (`keyboardmodel.cpp`), preview app warnings (`tastenbrett`), and extensive QML for layouts, repeat rate/delay, switching policy, shortcuts, spare layouts.
- **Dependencies (inferred):** XKB model/layout/options stack, global shortcuts, OSD notifications, mixed X11/Wayland behavior paths.
- **Integration role:** Central UI text for keyboard model/layout management and switching behavior across Plasma sessions/apps/windows.
- **Risks:** Heavy fuzzy/untranslated coverage in high-complexity settings; ambiguous translation can cause misconfiguration of input behavior.
- **Study notes:** Prioritize translating policy distinctions (“all windows” vs “current app/window”), legacy shortcut notes, and units (`ms`, `repeats/s`) for correctness.

## `sources/desktop/plasma-desktop/po/br/kcm_smserver.po`
- **Purpose:** Breton localization for Session Management KCM.
- **Important symbols/config:** `smserversettings.kcfg` keys (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`) and QML for restore policy, ignored apps, firmware/UEFI restart flag.
- **Dependencies (inferred):** Session manager backend, reboot-to-firmware request path, System Settings UI.
- **Integration role:** Governs login restore behavior, leave-confirmation UX, and advanced restart target options.
- **Risks:** Nuanced “session restore” wording is easy to mistranslate; many entries still fuzzy/empty.
- **Study notes:** Keep technical meaning explicit (restore on last logout vs manually saved set) and preserve examples for ignored app identifiers.

## `sources/desktop/plasma-desktop/po/br/kcmkclock.po`
- **Purpose:** Breton localization for Date & Time KCM.
- **Important symbols/config:** `dateandtime.ui` tab labels/options, explanatory help text, and backend failure messages for NTP/time/timezone operations.
- **Dependencies (inferred):** Time service control (NTP), timezone setter, privileged system time update path.
- **Integration role:** User text for system clock/timezone configuration and related permission/error reporting.
- **Risks:** Core settings with security/privilege implications; untranslated error paths reduce diagnosability.
- **Study notes:** Ensure consistent terminology for “time zone” and privilege-related guidance; help text is long and should remain precise.

## `sources/desktop/plasma-desktop/po/br/kcmmouse.po`
- **Purpose:** Breton localization for Mouse/Pointer KCM.
- **Important symbols/config:** Backend/device errors (`kcm.cpp`, `kwin_wl_backend.cpp`), extra-button key binding UI, per-device enablement, handedness swap, pointer/scroll speed, acceleration, invert scrolling, middle-button scroll emulation.
- **Dependencies (inferred):** Backend abstraction (Wayland KWin backend shown), device hotplug handling, input stack persistence.
- **Integration role:** Configures pointer behavior globally/per device with real-time device presence/error messaging.
- **Risks:** Critical operational messages mostly untranslated; poor localization can hide actionable recovery steps when backend/device errors occur.
- **Study notes:** High-value translation targets are troubleshooting strings and warnings about latency/interaction side effects.

## `sources/desktop/plasma-desktop/po/br/knetattach.po`
- **Purpose:** Breton localization for Network Folder Wizard (`knetattach`).
- **Important symbols/config:** Wizard guidance for WebDAV/SSH/FTP/SMB connections; required fields (name, server, port, protocol, folder, user, encoding); save/connect actions and encryption toggle.
- **Dependencies (inferred):** KDE network protocol handlers (KIO-style remote URLs), wizard UI, remote connection validation.
- **Integration role:** Creates/saves user-facing remote folder entries and initiates connection flows.
- **Risks:** Old translation baseline with multiple untranslated instructional strings; setup mistakes likely if field guidance is unclear.
- **Study notes:** Translate protocol-specific onboarding text first, since it determines successful first-run configuration.

## `sources/desktop/plasma-desktop/po/br/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Breton localization for Plasma desktop containment / folder view applet.
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), folder view behavior (sorting, arrangement, previews, rename, typing behavior), context menu actions (trash, open, paste, properties), and warnings (desktop clutter, broken links).
- **Dependencies (inferred):** Plasma containment QML package, folder model/plugin backend, preview plugin dialog, activity/places integration.
- **Integration role:** Defines the primary desktop-icons UX text and many day-to-day file interaction labels.
- **Risks:** Very broad surface area with many untranslated/fuzzy items; inconsistent localization can fragment core desktop experience.
- **Study notes:** Because this module is interaction-heavy, prioritize menu/action verbs and warning notifications for immediate usability gains.

