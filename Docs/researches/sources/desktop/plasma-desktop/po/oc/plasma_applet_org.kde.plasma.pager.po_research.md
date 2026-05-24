# Research: sources/desktop/plasma-desktop/po/oc/plasma_applet_org.kde.plasma.pager.po

Source group: `group-012184-504d2ec74e26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/oc/kaccess.po`
- **Purpose:** Occitan localization for the `kaccess` accessibility helper (AccessX state changes, modifier key feedback, activation/deactivation prompts).
- **Important symbols/config:** Strings tied to `kaccess.cpp` for Sticky/Slow/Bounce/Mouse keys, modifier/locking key status, and gesture confirmation flows; shortcut category/name (`Accessibility`, screen reader toggle).
- **Dependencies:** KDE i18n catalog consumed by `kaccess.cpp` and `main.cpp`; runtime behavior depends on AccessX and notification/dialog paths in the executable.
- **Integration role:** User-facing text for accessibility state transitions and safety confirmations in Plasma.
- **Risks:** Many `msgstr` entries are empty; some translated strings are in French rather than Occitan; old translation metadata (`PO-Revision-Date: 2008`) vs modern POT date implies drift.
- **Study notes:** Prioritize completion of empty strings for high-frequency key-state notifications and confirmation dialogs with `%1…%4` placeholders.

### FILE: `sources/desktop/plasma-desktop/po/oc/kcm_access.po`
- **Purpose:** Occitan localization for the Accessibility KCM (System Settings module).
- **Important symbols/config:** Extensive coverage of `.kcfg` options (keyboard gestures, bell, screen reader, colorblindness correction, zoom/magnifier, shake pointer, invert) plus QML page labels/tooltips/actions.
- **Dependencies:** `kcmaccess.cpp`, many `ui/*.qml` files, and multiple `kcmaccessibility*.kcfg` schemas.
- **Integration role:** Text layer for accessibility configuration UI and related actions (including Orca setup/launch messages and KWin effect toggles).
- **Risks:** Very high untranslated volume; fuzzy entries; plural forms often blank; old legacy translations may not match current feature semantics.
- **Study notes:** Review by feature slice (Activation Shortcuts, Bell, Keyboard Filters, etc.) and validate terminology consistency across KCM and runtime notifications.

### FILE: `sources/desktop/plasma-desktop/po/oc/kcm_desktoppaths.po`
- **Purpose:** Occitan localization for desktop/XDG user-directory path settings.
- **Important symbols/config:** Labels and help text for Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects folders; “Choose new location” action.
- **Dependencies:** `ui/main.qml` and `ui/UrlRequester.qml`.
- **Integration role:** UI text for configuring default file locations used across Plasma/apps.
- **Risks:** Several fuzzy strings appear auto-matched from unrelated verbs (“Move Up”), causing semantic mismatch; many new help texts are untranslated.
- **Study notes:** Normalize “folder/path” terminology and retranslate fuzzy carryovers first.

### FILE: `sources/desktop/plasma-desktop/po/oc/kcm_kded.po`
- **Purpose:** Occitan localization for KDED service manager KCM.
- **Important symbols/config:** Start/stop failure messages, kded6 restart/apply-change notices, service filtering (`All/Running/Not Running`), startup auto-load toggles.
- **Dependencies:** `kcmkded.cpp` and `ui/main.qml`; tied to background services manager (`kded6`).
- **Integration role:** User feedback and control text for managing Plasma background services.
- **Risks:** Operational/error strings mostly untranslated; fuzzy status/action strings may reduce clarity in failure states.
- **Study notes:** Ensure placeholder `%1` service-name strings are idiomatic and consistent across toggle, state, and action labels.

### FILE: `sources/desktop/plasma-desktop/po/oc/kcm_keyboard.po`
- **Purpose:** Occitan localization for keyboard KCM (model/layout/switching/repeat/options).
- **Important symbols/config:** Global layout-switch actions (`bindings.cpp`), model naming (`keyboardmodel.cpp`), preview app (`tastenbrett`), XKB option counts, desktop/phone QML UI text.
- **Dependencies:** `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, `tastenbrett/main.cpp`, `ui/main*.qml`, `ui/Switching.qml`, `ui/LayoutDialog.qml`, `ui/KeyBindings.qml`.
- **Integration role:** End-user language for core keyboard behavior and layout workflow in Plasma settings.
- **Risks:** Translator identity placeholders still empty; large untranslated UI surface; accessibility labels and value suffixes require careful completion.
- **Study notes:** Translate high-impact flows first: enable layouts, switching behavior scopes, repeat delay/rate, and shortcut labels.

### FILE: `sources/desktop/plasma-desktop/po/oc/kcm_smserver.po`
- **Purpose:** Occitan localization for session management KCM.
- **Important symbols/config:** `smserversettings.kcfg` keys (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`) and UI for session restore policy + firmware/UEFI reboot request.
- **Dependencies:** `smserversettings.kcfg`, `ui/main.qml`.
- **Integration role:** Controls logout confirmation, app restore behavior, ignored apps, and firmware-entry reboot option.
- **Risks:** Nearly all active strings untranslated; nuanced terms (“session restore”, “firmware setup”) can be mistranslated if literalized.
- **Study notes:** Keep distinction clear between automatic last-logout restore, manual saved session restore, and empty-session startup.

### FILE: `sources/desktop/plasma-desktop/po/oc/kcmkclock.po`
- **Purpose:** Occitan localization for date/time KCM.
- **Important symbols/config:** Date/time tab labels, auto NTP toggle, timezone tab, instructional text, privilege/error messages for setting time/NTP/timezone.
- **Dependencies:** `dateandtime.ui`, `dtime.cpp`, `main.cpp`.
- **Integration role:** User-visible strings for system clock/timezone configuration workflow.
- **Risks:** Mixed-language legacy translation (French in at least one active string), broad untranslated content, and admin-permission messaging currently missing.
- **Study notes:** Prioritize critical failure strings (“Unable to set…”) and root/admin warning block.

### FILE: `sources/desktop/plasma-desktop/po/oc/kcmmouse.po`
- **Purpose:** Occitan localization for mouse/pointer KCM.
- **Important symbols/config:** Backend/device errors, hotplug/disconnect notices, extra-button binding dialog, per-device options (left-handed swap, acceleration, scroll speed/direction, middle-button scrolling).
- **Dependencies:** `backends/kwin_wl/kwin_wl_backend.cpp`, `kcm.cpp`, `ui/main.qml`, `ui/bindings.qml`.
- **Integration role:** Text for pointer device management and advanced input behavior tuning.
- **Risks:** Error and recovery messages untranslated; technical tooltips about latency/interference need precision to avoid user misconfiguration.
- **Study notes:** Validate wording around device lifecycle events and behavior tradeoffs (50ms delay, app conflicts).

### FILE: `sources/desktop/plasma-desktop/po/oc/knetattach.po`
- **Purpose:** Occitan localization for KDE Network Folder Wizard.
- **Important symbols/config:** Protocol-specific setup instructions (WebDAV/SSH/FTP/SMB), connection failure text, wizard/button labels, form fields (`Name`, `User`, `Server`, `Port`, `Protocol`, `Folder`, encryption/icon options).
- **Dependencies:** `knetattach.cpp`, `knetattach.ui`, `main.cpp`.
- **Integration role:** Guided creation and saving of remote folder entries.
- **Risks:** Most workflow text untranslated; accelerator markers (`&`) and inline HTML (`<i>`, `<b>`) must be preserved correctly.
- **Study notes:** Translate per-protocol instruction blocks together to keep style and parameter expectations consistent.

### FILE: `sources/desktop/plasma-desktop/po/oc/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Occitan localization for Plasma Pager applet (virtual desktops/activities overview and navigation).
- **Important symbols/config:** Config page options (window outlines/icons, current-screen-only, wrap navigation, layout orientation, text display modes), context menu actions, pluralized window tooltips.
- **Dependencies:** `qml/config.qml`, `qml/configGeneral.qml`, `qml/main.qml`; tied to Activities and Virtual Desktops subsystems.
- **Integration role:** Language surface for pager configuration and runtime interactions in panel/desktop.
- **Risks:** Fuzzy legacy mappings (“Configure Pager” reused for unrelated actions), untranslated plural forms, possible activity vs virtual-desktop terminology confusion.
- **Study notes:** Audit all `msgctxt`-sensitive pairs where wording changes by mode (Activity vs Desktop) before bulk translation.

