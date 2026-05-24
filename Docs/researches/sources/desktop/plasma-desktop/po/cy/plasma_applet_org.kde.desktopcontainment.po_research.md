# Research: sources/desktop/plasma-desktop/po/cy/plasma_applet_org.kde.desktopcontainment.po

Source group: `group-011989-533f5817b753`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/cy/kaccess.po`
- **Purpose**: Welsh localization for the `kaccess` accessibility helper (AccessX gestures, modifier/lock-key notifications, activation/deactivation confirmations).
- **Important symbols/config**: Message keys tied to `kaccess.cpp` and `main.cpp` (e.g., Sticky/Slow/Bounce/Mouse keys status text, confirmation-dialog variants, shortcut category naming).
- **Dependencies**: Runtime text consumed by KDE i18n (`kde-format`) in `kaccess` binaries; placeholder args like `%1..%4` must match source ordering.
- **Integration role**: User-facing strings for keyboard-accessibility toggles and feedback prompts in Plasma accessibility flow.
- **Risks**: Many `msgstr` entries are empty; some `fuzzy` entries may be stale; mistranslation/missing translation in safety prompts can cause user confusion when enabling/disabling accessibility features.
- **Study notes**: Validate plural/context correctness, and audit all gesture-confirmation strings because they are behavior-critical.

## `sources/desktop/plasma-desktop/po/cy/kcm_access.po`
- **Purpose**: Welsh localization for Accessibility KCM UI (QML pages + KConfig labels) covering bell, keyboard filters, mouse navigation, zoom/magnifier, invert, shake pointer, screen reader, color-blindness correction.
- **Important symbols/config**: Extensive `msgctxt` usage for accessibility labels/tooltips; `.kcfg` labels map directly to settings keys (e.g., `StickyKeys`, `VisibleBell`, `Enabled` for screen reader).
- **Dependencies**: `kcmaccess.cpp`, multiple `*.kcfg`, and `ui/*.qml`; also references Orca integration error text (`gsettings`, `orca --setup`).
- **Integration role**: Localized control surface for nearly all accessibility features in System Settings.
- **Risks**: High untranslated volume; fuzzy legacy carryovers; unit suffixes (`ms`, `min`, `px`) and plural forms need strict consistency to avoid misleading controls.
- **Study notes**: Prioritize contexts with assistive-tech consequences (screen reader, sticky/slow keys, confirmation/notification actions).

## `sources/desktop/plasma-desktop/po/cy/kcm_desktoppaths.po`
- **Purpose**: Welsh localization for Desktop Paths KCM (standard user dirs like Desktop/Documents/Downloads/etc.).
- **Important symbols/config**: QML labels/tooltips in `ui/main.qml` and chooser action in `ui/UrlRequester.qml`.
- **Dependencies**: KCM for XDG-like folder path configuration; strings describe default semantics of each folder.
- **Integration role**: Guides users when remapping core directories used by file dialogs and desktop.
- **Risks**: Fuzzy entries and older legacy blocks (`#~`) indicate migration from older modules; ambiguous translations could misroute user data to wrong directories.
- **Study notes**: Verify terminology consistency for folder/path/location across all path categories.

## `sources/desktop/plasma-desktop/po/cy/kcm_kded.po`
- **Purpose**: Welsh localization for Background Services manager (kded6 service start/stop, autoload toggles, status filters).
- **Important symbols/config**: Error strings in `kcmkded.cpp` and grouped UI statuses/actions in `ui/main.qml`.
- **Dependencies**: kded6 runtime and service metadata; message placeholders `%1` carry service/error details.
- **Integration role**: User messaging for service lifecycle operations and restart side effects.
- **Risks**: Service-control errors must be clear; fuzzy translations on start/stop failures can hinder troubleshooting.
- **Study notes**: Check exactness of operational verbs (“start/stop/running/not running”) and warning text around auto-restart behavior.

## `sources/desktop/plasma-desktop/po/cy/kcm_keyboard.po`
- **Purpose**: Welsh localization for Keyboard KCM (layouts, switching policy, key repeat, model selection, shortcuts, preview).
- **Important symbols/config**: `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, and many `ui/*.qml` strings with policy/shortcut semantics.
- **Dependencies**: XKB model/layout data, shortcut system, layout preview tool (`tastenbrett`), and KCM QML views (desktop + phone).
- **Integration role**: Central localized UX for layout management and keyboard behavior configuration.
- **Risks**: Many untranslated/fuzzy entries; policy distinctions (“all windows/current app/current window”) are subtle and easy to mistranslate; `%1` shortcut-count plurals must be correct.
- **Study notes**: Review all switching-policy and legacy shortcut explanations for precision, since they drive user mental model.

## `sources/desktop/plasma-desktop/po/cy/kcm_smserver.po`
- **Purpose**: Welsh localization for Session Management KCM (logout confirmation, restore mode, ignored apps, firmware reboot options).
- **Important symbols/config**: `smserversettings.kcfg` labels and `ui/main.qml` status/action strings including UEFI/firmware setup flow.
- **Dependencies**: Plasma session manager behavior and firmware-restart capability.
- **Integration role**: Controls login restore strategy and shutdown UX text.
- **Risks**: Misleading wording around session restore modes can cause unexpected autostart/restore behavior; firmware-entry messages must be unambiguous.
- **Study notes**: Validate terminology for “session,” “logout,” “restart,” and “ignored applications” against current Plasma UX language.

## `sources/desktop/plasma-desktop/po/cy/kcmkclock.po`
- **Purpose**: Welsh localization for Date & Time KCM (manual time/date edits, timezone tab, automatic/NTP control).
- **Important symbols/config**: `dateandtime.ui`, `dtime.cpp`, `main.cpp` error paths (“Unable to change NTP settings”, set time/timezone failures).
- **Dependencies**: Privileged system time services and timezone backends.
- **Integration role**: User guidance/error reporting for system clock management.
- **Risks**: Critical operational errors currently untranslated; permission-related explanatory text needs clarity to reduce support burden.
- **Study notes**: Focus on admin-rights messaging and failure texts, since these are common failure points.

## `sources/desktop/plasma-desktop/po/cy/kcmmouse.po`
- **Purpose**: Welsh localization for Mouse/Pointer KCM (device enablement, button swap, acceleration, scrolling, extra button bindings).
- **Important symbols/config**: Backend and KCM errors (`kcm.cpp`, Wayland backend) plus QML controls in `ui/main.qml` and bindings dialog.
- **Dependencies**: Input backends (notably Wayland/KWin path), device hotplug handling, and shortcut binding logic.
- **Integration role**: Localized interface for per-device pointer behavior and advanced mappings.
- **Risks**: Hardware-state errors (“no pointer device”, disconnect) must be intelligible; untranslated strings degrade recoverability when device/backend issues happen.
- **Study notes**: Validate safety-impact tooltips (latency tradeoff, middle-button scrolling interference) for technical accuracy.

## `sources/desktop/plasma-desktop/po/cy/knetattach.po`
- **Purpose**: Welsh localization for Network Folder Wizard (`knetattach`) for WebDAV/SSH/FTP/SMB attachment.
- **Important symbols/config**: Protocol-specific instructions in `knetattach.cpp`; wizard labels from `knetattach.ui`; connect/save actions.
- **Dependencies**: KIO network protocols and wizard flow; server/user/port/folder fields.
- **Integration role**: Onboarding UI for creating persistent remote-folder links.
- **Risks**: Most key onboarding text is untranslated, reducing usability for Welsh users; protocol wording must stay explicit to avoid wrong connection setup.
- **Study notes**: Prioritize translating the step instructions and connection failure message first.

## `sources/desktop/plasma-desktop/po/cy/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose**: Welsh localization for Plasma desktop containment/folder-view applet configuration and context menus.
- **Important symbols/config**: QML config pages (`ConfigLocation`, `ConfigIcons`, `ConfigFilter`, overlays), folder model actions (`Move to Trash`, `Refresh`, `Properties`), sorting/view options in `viewpropertiesmenu.cpp`.
- **Dependencies**: Plasma containment package, folder model plugin, desktop context menu and file operation actions.
- **Integration role**: Defines most desktop folder-view labels, behaviors, and right-click action text.
- **Risks**: Large untranslated surface in high-frequency desktop interactions; mismatched terms (trash/delete/restore/link target) can cause destructive mistakes.
- **Study notes**: Audit action verbs and destructive operations first; then normalize view/sort/filter terminology across config UI and context menus.

