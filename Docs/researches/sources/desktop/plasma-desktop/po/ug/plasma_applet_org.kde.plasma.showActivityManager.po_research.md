# Research: sources/desktop/plasma-desktop/po/ug/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012355-a8512226a1b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/ug/kaccess.po`
- **Purpose:** Uyghur localization for the `kaccess` accessibility daemon UI/messages (AccessX gestures, modifier/lock key state notifications, activation/deactivation confirmations).
- **Important symbols/config:** Dense `%1..%4` placeholder-driven confirmation strings; feature names (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`); shortcut category and screen-reader toggle text.
- **Dependencies/integration:** Mapped to `kaccess.cpp` and `main.cpp`; feeds runtime notifications/dialogs in Plasma accessibility flow.
- **Risks/study notes:** High placeholder sensitivity in multi-feature prompts; many obsolete strings (`#~`) indicate historic UI drift but not active runtime impact.

### `sources/desktop/plasma-desktop/po/ug/kcm_access.po`
- **Purpose:** Uyghur translation for Accessibility KCM (keyboard aids, bell, screen reader, zoom/magnifier, invert, color-blindness correction, shake pointer).
- **Important symbols/config:** KConfig keys from multiple `.kcfg` files (e.g., `StickyKeys`, `AccessXTimeoutDelay`, `ColorblindnessCorrection`, `Zoom`); many QML labels/tooltips.
- **Dependencies/integration:** Integrates with KWin effects, Orca (`gsettings`, `orca --setup`), and accessibility settings UI (`ui/*.qml`).
- **Risks/study notes:** At least one active untranslated entry (`"Sharpen screen content while zoomed in"` has empty `msgstr`); verify new Wayland-only zoom gesture messaging remains consistent across locales.

### `sources/desktop/plasma-desktop/po/ug/kcm_desktoppaths.po`
- **Purpose:** Localization for Desktop Paths KCM (XDG user dirs like Desktop/Documents/Downloads/etc.).
- **Important symbols/config:** Path labels/tooltips for folder semantics; includes newer “Projects folder” strings.
- **Dependencies/integration:** Used by `ui/main.qml` and URL requester components for user-directory configuration.
- **Risks/study notes:** Active `#, fuzzy` on “Projects folder” and its tooltip suggests likely outdated/incorrect Uyghur text reuse.

### `sources/desktop/plasma-desktop/po/ug/kcm_device_automounter.po`
- **Purpose:** Translation for device automount KCM (per-device automount policies, remembered/unknown device behavior).
- **Important symbols/config:** UI concepts: `Automount on Login`, `On Attach`, “Forget Device”, unknown-device policy.
- **Dependencies/integration:** Bound to `DeviceAutomounterKCM.ui` and `DeviceModel.cpp`; interacts with Solid device metadata and automount policy engine.
- **Risks/study notes:** One active fuzzy long help text in `whatsThis`; subtle policy text is easy to mistranslate and can invert user expectation.

### `sources/desktop/plasma-desktop/po/ug/kcm_kded.po`
- **Purpose:** Localization for background services manager (kded6) KCM.
- **Important symbols/config:** Start/stop failure messages, state filters (`All Services`, `Running`, `Not Running`), startup/load-on-demand sections.
- **Dependencies/integration:** `kcmkded.cpp` + `ui/main.qml`; communicates with `kded6` service manager and reflects restart/apply effects.
- **Risks/study notes:** Error strings include `%1`; correctness matters for diagnosability. Wording around auto-restart side effects should stay precise.

### `sources/desktop/plasma-desktop/po/ug/kcm_keyboard.po`
- **Purpose:** Translation for keyboard KCM (layouts, model, repeat settings, switching behavior, shortcuts, preview).
- **Important symbols/config:** Layout switcher actions in `bindings.cpp`; switching scope options (window/app/desktop/global); repeat delay/rate units.
- **Dependencies/integration:** QML UI (`main.qml`, `Switching.qml`, dialogs), XKB options model, preview tool (`tastenbrett`).
- **Risks/study notes:** Active untranslated `msgstr` for `"%1 | %2"` vendor/model format; verify placeholder-safe rendering in model list.

### `sources/desktop/plasma-desktop/po/ug/kcm_smserver.po`
- **Purpose:** Localization for session management KCM (logout confirmation, restore mode, ignored apps, firmware/UEFI reboot option).
- **Important symbols/config:** `smserversettings.kcfg` entries (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`); firmware restart messages.
- **Dependencies/integration:** `ui/main.qml`; session restore behavior and firmware setup request integration.
- **Risks/study notes:** Active fuzzy strings around “UEFI firmware settings”; terminology consistency is important because both generic firmware and UEFI variants coexist.

### `sources/desktop/plasma-desktop/po/ug/kcm_solid_actions.po`
- **Purpose:** Translation for Solid Actions editor (device-condition-based custom actions).
- **Important symbols/config:** Predicate/parameter types (`Property Match`, conjunction/disjunction, interface match), command expansions `%f/%d/%i`.
- **Dependencies/integration:** `ActionEditor.*`, `PredicateItem.cpp`, `SolidActions.cpp`; tied to Solid device interfaces and generated desktop actions.
- **Risks/study notes:** Mis-translation of boolean/predicate semantics can mislead rule construction; command placeholder docs are safety-critical.

### `sources/desktop/plasma-desktop/po/ug/kcmkclock.po`
- **Purpose:** Uyghur localization for Date & Time KCM.
- **Important symbols/config:** Auto date/time toggle, timezone tab, privileged-operation error messages (`Unable to set current time/timezone`, NTP change failure).
- **Dependencies/integration:** `dateandtime.ui`, `dtime.cpp`, `main.cpp`; depends on system time services and privilege escalation path.
- **Risks/study notes:** Admin/root explanation text is long and policy-sensitive; keep permission semantics accurate.

### `sources/desktop/plasma-desktop/po/ug/kcmmouse.po`
- **Purpose:** Translation for mouse/pointer KCM (device selection, speed/acceleration/scrolling, extra buttons bindings).
- **Important symbols/config:** Backend/load/save error diagnostics; options like left-handed swap, middle-click emulation, invert scroll.
- **Dependencies/integration:** `kcm.cpp`, Wayland backend (`kwin_wl_backend.cpp`), QML pages for bindings and main settings.
- **Risks/study notes:** Operational error strings are user-facing for recovery; ensure device-state transitions (disconnect/connect) are clear.

### `sources/desktop/plasma-desktop/po/ug/knetattach.po`
- **Purpose:** Localization for “Network Folder Wizard” (`knetattach`) for WebDAV/SSH/FTP/SMB mounts.
- **Important symbols/config:** Wizard step labels, connection parameters (name/user/server/port/protocol/folder/encoding), save/connect actions.
- **Dependencies/integration:** `knetattach.cpp`, `knetattach.ui`; integrates with KIO network URL handling and bookmark/icon creation.
- **Risks/study notes:** Protocol-specific instruction text is similar but distinct; mistranslation can cause wrong credential/path input.

### `sources/desktop/plasma-desktop/po/ug/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Translation for desktop containment/folder view widget configuration and context actions.
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), sorting/arrangement modes, preview toggles, desktop context actions.
- **Dependencies/integration:** QML config + folder plugin (`foldermodel.cpp`, `viewpropertiesmenu.cpp`), desktop/file interaction layer.
- **Risks/study notes:** Active untranslated/fuzzy entries in new typing behavior area (`"Typing on the desktop:"`, `"Selects items"`); verify recent UX additions are fully localized.

### `sources/desktop/plasma-desktop/po/ug/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Translation for Kickoff/Kicker application launcher applet.
- **Important symbols/config:** Favorites actions, category visibility, search behavior, dark-mode preference, “newly installed app” badges.
- **Dependencies/integration:** `code/tools.js`, `ConfigGeneral.qml`, representation/delegate QML files.
- **Risks/study notes:** Multiple active gaps/fuzzy entries (e.g., “Reset to default icon”, “Highlight newly-installed applications”, “Recent/Often used places”, `New!` badges). This likely yields mixed-language UI in current Plasma.

### `sources/desktop/plasma-desktop/po/ug/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for input method panel applet settings and context menu.
- **Important symbols/config:** IM list orientation, custom font selection, panel icon sizing strategy.
- **Dependencies/integration:** QML config/context/menu; integrates with input method framework front-end controls.
- **Risks/study notes:** Mostly complete; verify accessibility wording for font summary and empty menu placeholder.

### `sources/desktop/plasma-desktop/po/ug/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Translation for virtual desktop/activity pager widget.
- **Important symbols/config:** Layout orientation, text display mode, navigation wrapping, current desktop/activity selection behavior.
- **Dependencies/integration:** Pager QML + window/activity model interactions; context actions for adding/removing virtual desktops.
- **Risks/study notes:** Plural/tooltips for window counts rely on `%1`; ensure compact text remains understandable in dense pager tooltips.

### `sources/desktop/plasma-desktop/po/ug/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for small applet that opens Activity Manager and shows current activity metadata.
- **Important symbols/config:** Icon choice (current vs generic), optional current activity title display.
- **Dependencies/integration:** Simple QML config + launcher action into Activity Manager.
- **Risks/study notes:** Low complexity, low regression surface.

### `sources/desktop/plasma-desktop/po/ug/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Translation for “Show Desktop / Minimize All” applet (including peek mode).
- **Important symbols/config:** Toggle actions (`Minimize All Windows`, `Restore Windows`, peek start/stop) and explanatory tooltips.
- **Dependencies/integration:** `main.qml`, `MinimizeAllController.qml`, `PeekController.qml`; integrates with window management actions.
- **Risks/study notes:** Terminology around “peek” vs “minimize all” should remain distinct to prevent user confusion.

### `sources/desktop/plasma-desktop/po/ug/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Translation for Task Manager applet (appearance, grouping/sorting/filters, context menu window actions, media controls).
- **Important symbols/config:** Large option surface in `ConfigAppearance.qml`/`ConfigBehavior.qml`; many window action verbs and activity/desktop routing strings.
- **Dependencies/integration:** Backend for recents/places, window model, media-session integration, tooltip overlays/badges.
- **Risks/study notes:** High-risk file due to breadth and many conditional sentence fragments; translation consistency is key for grammatically assembled UI.

### `sources/desktop/plasma-desktop/po/ug/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash applet status and actions.
- **Important symbols/config:** State labels (`Emptying…`, item counts, `Empty`) and menu actions (`Open`, `Trash Settings…`).
- **Dependencies/integration:** `main.qml`; hooks into trash KIO operations/state.
- **Risks/study notes:** Compact and stable; plural display depends on `%1` and singular special-case string.

### `sources/desktop/plasma-desktop/po/ug/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Translation for window list applet (active app display, hover-open behavior, filtering, sorting).
- **Important symbols/config:** Filtering by desktop/activity/screen/minimized; open-on-hover delay; new sort modes.
- **Dependencies/integration:** QML config + main window-list presentation.
- **Risks/study notes:** Several active untranslated strings in sort section (`Sort:`, and sort mode options), likely causing partial English UI.

### `sources/desktop/plasma-desktop/po/ug/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for KRunner keywords/actions that open Plasma/KWin interactive consoles.
- **Important symbols/config:** Runner keywords (`desktop console`, `wm console`, `:q:` forms) and action descriptions.
- **Dependencies/integration:** `plasma-desktop-runner.cpp`; integrates with KRunner command matching.
- **Risks/study notes:** Keywords are command triggers; translation choices can impact discoverability and should avoid breaking expected invocation patterns.

