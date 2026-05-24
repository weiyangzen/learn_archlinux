# Research: sources/desktop/plasma-desktop/po/af/plasma_applet_org.kde.desktopcontainment.po

Source group: `group-011939-92dfc453f2bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/af/kaccess.po`
- **Purpose:** Afrikaans localization for `kaccess` (keyboard accessibility runtime prompts/notifications and action labels).
- **Important symbols/config:** Modifier-state messages (Shift/Ctrl/Alt/Win/Meta/Super/Hyper/AltGraph), lock-key state notices, AccessX feature names (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`), confirmation dialogs with `%1..%4` placeholders, shortcut category naming.
- **Dependencies:** Strings map to `kaccess.cpp` and `main.cpp`; uses `kde-format`, `msgctxt`, and plural/header metadata.
- **Integration role:** User-facing text for live state changes and safety confirmations when accessibility gestures/settings are triggered.
- **Risks:** Many `#, fuzzy` entries, several empty `msgstr`, and very old `PO-Revision-Date` vs recent POT; can cause partial English UI and inconsistent terminology.
- **Study notes:** Verify placeholder ordering and quote punctuation in multi-argument activation/deactivation prompts; review terminology consistency (`Shift` translated as different terms in places).

## FILE: `sources/desktop/plasma-desktop/po/af/kcm_access.po`
- **Purpose:** Afrikaans localization for the Accessibility KCM (System Settings module + QML pages + config schema labels).
- **Important symbols/config:** Extensive `kcfg` keys (keyboard gestures, bell, screen reader, invert/zoom/magnifier, shake cursor, mouse keys, colorblindness correction), many QML UI labels/tooltips, shortcut-related strings.
- **Dependencies:** `kcmaccess.cpp`, multiple `*.kcfg`, and many `ui/*.qml`; ties into KWin effects and Orca control (`gsettings`, `orca --setup`).
- **Integration role:** Main text surface for configuring accessibility behavior across keyboard, mouse, visual effects, notifications, and assistive tools.
- **Risks:** Very high untranslated/fuzzy density; accessibility instructions losing precision is high-impact. Some strings are platform-conditional (Wayland/X11), so mistranslation can mislead capability expectations.
- **Study notes:** Prioritize translating screen-reader, shortcuts, and warning/help text first; audit plural units (`ms`, `min`) and accessibility-specific context markers (`@option:check`, `@info:tooltip`).

## FILE: `sources/desktop/plasma-desktop/po/af/kcm_desktoppaths.po`
- **Purpose:** Afrikaans localization for desktop user-folder path settings (Desktop, Documents, Downloads, etc.).
- **Important symbols/config:** Folder field labels and descriptive tooltips in `ui/main.qml`; action string in `ui/UrlRequester.qml`.
- **Dependencies:** QML-only strings in this excerpt.
- **Integration role:** Guides user on default filesystem locations used by desktop/session components.
- **Risks:** Mostly fuzzy or empty new strings; old obsolete block shows major historical scope change, so legacy wording may no longer fit current UI semantics.
- **Study notes:** Validate consistency of “folder/path/location” vocabulary and ensure tooltip phrasing clearly distinguishes open/save defaults vs shared/public behavior.

## FILE: `sources/desktop/plasma-desktop/po/af/kcm_kded.po`
- **Purpose:** Afrikaans localization for background services manager (kded6) KCM.
- **Important symbols/config:** Start/stop error messages (`%1` variants), status filters (`All Services`, `Running`, `Not Running`), startup toggles, inline warnings about manager availability and auto-restart effects.
- **Dependencies:** `kcmkded.cpp` runtime error paths and `ui/main.qml` controls/messages.
- **Integration role:** Text for service lifecycle management and diagnostics in Plasma settings.
- **Risks:** Fuzzy translations in critical failure paths; one source msgid appears awkward (“saved changed”), so translators may mirror unclear wording.
- **Study notes:** Confirm action label polarity (`Start`/`Stop`) and accessibility descriptions for toggles to avoid inversion mistakes.

## FILE: `sources/desktop/plasma-desktop/po/af/kcm_keyboard.po`
- **Purpose:** Afrikaans localization for keyboard KCM, layout switching, and keyboard preview tooling.
- **Important symbols/config:** Global actions (`Switch to Next`, `Last-Used`, `Switch to %1`), model formatting (`%1 | %2`), repeat delay/rate units, layout management UI, switching policy, legacy shortcuts, spare layout behavior messaging.
- **Dependencies:** `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, `tastenbrett/main.cpp`, and multiple QML pages.
- **Integration role:** User-facing layer for keyboard hardware model, repeat behavior, multi-layout workflow, and shortcut configuration.
- **Risks:** Many empty/fuzzy entries, including core controls; possible confusion in accessibility labels and policy descriptions if partially untranslated.
- **Study notes:** Check all `%1` dynamic labels (especially accessibility text), and ensure XKB-related terms (“layout”, “variant”, “shortcut”) are translated consistently across desktop/phone QML variants.

## FILE: `sources/desktop/plasma-desktop/po/af/kcm_smserver.po`
- **Purpose:** Afrikaans localization for session management KCM (logout confirmation, session restore policy, firmware restart options).
- **Important symbols/config:** `smserversettings.kcfg` entries (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`), QML options for restore modes and ignored applications syntax guidance.
- **Dependencies:** `smserversettings.kcfg` and `ui/main.qml`; integrates with session restore and firmware-entry requests.
- **Integration role:** Controls end-of-session behavior and app restoration semantics, with explicit user guidance text.
- **Risks:** Fuzzy core options and newer firmware-related strings untranslated; misunderstanding here can affect logout/restart expectations.
- **Study notes:** Validate technical wording around “session restore” vs generic “session,” and preserve exact examples/syntax for excluded app identifiers.

## FILE: `sources/desktop/plasma-desktop/po/af/kcmkclock.po`
- **Purpose:** Afrikaans localization for Date & Time KCM.
- **Important symbols/config:** UI tab labels (`Date and Time`, `Time Zone`), auto date/time checkbox, explanatory help text, error strings for NTP/time/timezone set failures.
- **Dependencies:** `dateandtime.ui`, `dtime.cpp`, `main.cpp`.
- **Integration role:** User messaging for privileged system clock/timezone changes and NTP control.
- **Risks:** Several fuzzy/new strings and old translation baseline; inaccurate wording in permission-sensitive workflows can mislead users.
- **Study notes:** Ensure distinction between time setting, timezone setting, and NTP toggling is explicit in translated error messages.

## FILE: `sources/desktop/plasma-desktop/po/af/kcmmouse.po`
- **Purpose:** Afrikaans localization for mouse/pointer KCM, including extra-button bindings.
- **Important symbols/config:** Backend/load/save/device-disconnect errors, device selection/general controls, button swap/middle emulation, pointer/scroll speed, acceleration toggle, drag-to-scroll behavior, extra button binding dialog flow.
- **Dependencies:** `kcm.cpp`, `backends/kwin_wl/kwin_wl_backend.cpp`, `ui/main.qml`, `ui/bindings.qml`.
- **Integration role:** Runtime device configuration UX across different pointer backends.
- **Risks:** Critical failure states are untranslated; behavior-impact notes (latency increase, app-interference warning) must be precise to avoid regressions in user expectations.
- **Study notes:** Focus review on warning/tooltips and action prompts used during binding capture; they carry most operational risk.

## FILE: `sources/desktop/plasma-desktop/po/af/knetattach.po`
- **Purpose:** Afrikaans localization for network-folder connection wizard.
- **Important symbols/config:** Protocol-specific instructions (WebDAV, SSH, FTP, SMB), connect/save actions, parameter labels (server/user/port/protocol/folder/encoding), encryption and desktop icon options.
- **Dependencies:** `knetattach.cpp`, `knetattach.ui`, `main.cpp`.
- **Integration role:** Onboarding text for creating and connecting remote folder shortcuts.
- **Risks:** Older wording and legacy naming may be inconsistent with current UX; connection failure message is generic and may be insufficient diagnostically.
- **Study notes:** Verify protocol terminology consistency and keyboard accelerator markers (`&`) for wizard usability.

## FILE: `sources/desktop/plasma-desktop/po/af/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Afrikaans localization for Plasma desktop containment/folder view applet configuration and context actions.
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), filter modes/patterns/types, icon arrangement/sorting/size/view options, preview toggles/plugins, desktop typing behavior, custom location/title settings, folder model actions (`Open`, `Move to Trash`, `Restore`, `Properties`, refresh), notifications (link target missing, desktop overload warning).
- **Dependencies:** QML config/UI files under `package/contents/ui`, plus C++ folder plugin sources (`foldermodel.cpp`, `viewpropertiesmenu.cpp`, `directorypicker.cpp`).
- **Integration role:** Large share of desktop icon/folder interaction text, including right-click menus and settings dialogs.
- **Risks:** Significant untranslated surface area across high-frequency interactions; any placeholder/context mismatch affects core desktop usability.
- **Study notes:** Prioritize context-menu verbs and sorting/view labels first (highest interaction frequency), then warnings/notifications and advanced config text.

