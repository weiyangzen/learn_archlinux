# Research: sources/desktop/plasma-desktop/po/sa/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012256-ebb42636be63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [kcmkclock.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/kcmkclock.po)
- **Purpose:** Sanskrit localization for Plasma Date/Time KCM (clock, timezone, NTP/time-setting errors).
- **Important symbols/config:** `Plural-Forms: nplurals=2; plural=(n>2);`; UI/C++ refs in `dateandtime.ui`, `dtime.cpp`, `main.cpp`; many historical `#~` obsolete strings.
- **Dependencies:** KDE i18n pipeline (`kde-format`), Qt UI/QML/C++ source message extraction.
- **Integration role:** Drives visible strings in system date/time settings and failure dialogs.
- **Risks:** Some phrasing quality issues and mixed transliteration; obsolete NTP-era strings may indicate upstream behavior drift.
- **Study notes:** Review admin/root permission warning and technical terms consistency (`NTP`, timezone, “set”) against current UX tone.

### [kcmmouse.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/kcmmouse.po)
- **Purpose:** Sanskrit localization for mouse/pointer KCM (device selection, speed, acceleration, scrolling, extra buttons).
- **Important symbols/config:** References backend and UI (`kcm.cpp`, `kwin_wl_backend.cpp`, `ui/*.qml`); several entries marked `#, fuzzy`; some untranslated `msgstr ""`.
- **Dependencies:** Wayland backend/device introspection, QML controls, KDE translation contexts (`@option`, `@label`, `@info`).
- **Integration role:** User-facing copy for pointer-device runtime states and advanced mapping dialogs.
- **Risks:** Fuzzy/untranslated strings can cause English fallback; wording for safety/tooltips must stay precise (latency, middle-button behavior).
- **Study notes:** Prioritize clearing fuzzy flags and filling empty strings for new accessibility/context labels.

### [kcmqtquicksettings.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/kcmqtquicksettings.po)
- **Purpose:** Localization for QtQuick rendering settings KCM.
- **Important symbols/config:** Backend and render-loop options (`Automatic`, `OpenGL`, `Software`, `Vulkan`, `Threaded`, `Force`).
- **Dependencies:** QtQuick scene graph/runtime settings UI (`kcmqtquicksettingswidget.ui`).
- **Integration role:** Communicates high-risk rendering toggles to users.
- **Risks:** Technical terminology translations may be awkward/misleading; warning text is critical and must remain unambiguous.
- **Study notes:** Validate transliterations for graphics terms and keep cautionary tone strong.

### [knetattach.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/knetattach.po)
- **Purpose:** Localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB attach flow).
- **Important symbols/config:** Wizard page labels and protocol-specific instructions; action labels `Save && C&onnect`, `C&onnect`.
- **Dependencies:** KIO/network mount wizard UI (`knetattach.cpp/.ui`, `main.cpp` metadata).
- **Integration role:** Guides users through remote folder connection creation.
- **Risks:** Mixed untranslated UI fragments (`Save & Connect`, protocol acronyms) and possible mnemonic mismatch.
- **Study notes:** Check accelerator keys and ensure protocol names are consistently handled.

### [org.kde.plasma.emojier.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/org.kde.plasma.emojier.po)
- **Purpose:** Localization for Emoji Selector app and category UI.
- **Important symbols/config:** Skin-tone menu variants, history actions, category names, copy actions; many fuzzy/empty strings.
- **Dependencies:** QML views (`CategoryPage.qml`, `Emojier.qml`) plus C++ category source.
- **Integration role:** Accessibility labels and interactive text in emoji picker workflow.
- **Risks:** Missing translations for tone labels/variant dialogs reduce usability; untranslated badge/placeholder states can feel inconsistent.
- **Study notes:** Fill all empty skin-tone and variant strings first; verify concise phrasing for status messages.

### [plasma-desktop-sddm-theme.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/plasma-desktop-sddm-theme.po)
- **Purpose:** Localization for Plasma SDDM login theme.
- **Important symbols/config:** Login placeholders, power/session actions, keyboard/session chooser labels.
- **Dependencies:** SDDM QML files (`Login.qml`, `Main.qml`, `KeyboardButton.qml`, `SessionButton.qml`).
- **Integration role:** First-boot/login experience language surface.
- **Risks:** Many fuzzy entries; authentication/power actions must be exact to avoid user error.
- **Study notes:** Prioritize action verbs (`Log in`, `Restart`, `Shut Down`) and security-relevant feedback (`Login Failed`, Caps Lock).

### [plasma_applet_org.kde.desktopcontainment.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/plasma_applet_org.kde.desktopcontainment.po)
- **Purpose:** Localization for Folder View/Desktop containment configuration and context actions.
- **Important symbols/config:** Extensive config groups (Location/Icons/Filter), folder model actions, sort/arrange menus, trash/link actions.
- **Dependencies:** QML config pages and C++ folder plugins (`foldermodel.cpp`, `viewpropertiesmenu.cpp`).
- **Integration role:** Core desktop icon management, file filtering, sorting, preview behavior.
- **Risks:** Large file with many fuzzy/untranslated strings (`In Columns`, `Link Target Not Found`, etc.); inconsistent terms can fragment UX.
- **Study notes:** Triage untranslated high-frequency menu items and notification messages first.

### [plasma_applet_org.kde.panel.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/plasma_applet_org.kde.panel.po)
- **Purpose:** Localization for panel applet edit overlay.
- **Important symbols/config:** Widget context actions (`Remove`, `Configure…`, `Show Alternatives…`), spacer settings.
- **Dependencies:** Panel QML (`ConfigOverlay.qml`, `main.qml`).
- **Integration role:** In-panel editing and widget management affordances.
- **Risks:** Mostly fuzzy entries; accessibility strings must remain short and clear.
- **Study notes:** Confirm consistency with same verbs used in shell-wide config dialogs.

### [plasma_applet_org.kde.plasma.keyboardlayout.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/plasma_applet_org.kde.plasma.keyboardlayout.po)
- **Purpose:** Localization for keyboard layout applet config.
- **Important symbols/config:** Display style options, fallback “No flag available”, “Configure…” handoff to keyboard KCM.
- **Dependencies:** QML config pages.
- **Integration role:** Small but frequent panel applet configuration UI.
- **Risks:** Fuzzy labels can degrade clarity around display-style options.
- **Study notes:** Ensure minimal, short translations suitable for cramped panel dialogs.

### [plasma_applet_org.kde.plasma.kicker.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/plasma_applet_org.kde.plasma.kicker.po)
- **Purpose:** Localization for Kicker application menu.
- **Important symbols/config:** Favorites/activity actions, app label display modes, category toggles, search behavior, dark mode preference, “New!” badges.
- **Dependencies:** JS helpers (`code/tools.js`) and multiple QML views (`ConfigGeneral`, `DashboardRepresentation`, delegates).
- **Integration role:** Primary app-launcher text and settings semantics.
- **Risks:** Several new strings empty (`Appearance:`, dark-mode texts, badge descriptions); impacts accessibility and discoverability.
- **Study notes:** Focus on untranslated modern features (new app highlighting, dark-mode tooltip copy).

### [plasma_applet_org.kde.plasma.kickoff.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/plasma_applet_org.kde.plasma.kickoff.po)
- **Purpose:** Localization for Kickoff launcher.
- **Important symbols/config:** Icon/text label controls, sidebar behavior, grid/list toggles, search plugin config, power/session button grouping, “New!” badges.
- **Dependencies:** JS + rich QML components (`ConfigGeneral`, `Header`, `Footer`, delegates, pages).
- **Integration role:** Alternative main launcher UX with many configurable behaviors.
- **Risks:** Fuzzy and stylistic inconsistencies; some strings include punctuation/spacing artifacts.
- **Study notes:** Harmonize with `kicker.po` terminology where features overlap.

### [plasma_applet_org.kde.plasma.kimpanel.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/plasma_applet_org.kde.plasma.kimpanel.po)
- **Purpose:** Localization for Input Method panel applet.
- **Important symbols/config:** Orientation, custom font selection, icon sizing, IM context menu commands.
- **Dependencies:** QML config/menu views.
- **Integration role:** Frontend for IM framework controls in panel.
- **Risks:** Fuzzy entries and awkward direct borrowings (`Reload Config`) may reduce polish.
- **Study notes:** Standardize imperative verbs for menu actions and confirm typography terminology.

### [plasma_applet_org.kde.plasma.pager.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/plasma_applet_org.kde.plasma.pager.po)
- **Purpose:** Localization for virtual desktop/activity pager.
- **Important symbols/config:** Layout mode, text display mode, current-desktop selection behavior, tooltip plurals, context actions.
- **Dependencies:** Pager QML config/runtime files.
- **Integration role:** Navigation and management of desktops/activities.
- **Risks:** Fuzzy states across key controls; plural accuracy is important for tooltip comprehension.
- **Study notes:** Validate dual-meaning labels (activity vs desktop) for grammatical correctness.

### [plasma_applet_org.kde.plasma.showActivityManager.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/plasma_applet_org.kde.plasma.showActivityManager.po)
- **Purpose:** Localization for Show Activity Manager applet.
- **Important symbols/config:** Icon/title display options and tooltip guidance.
- **Dependencies:** Small QML config + main view.
- **Integration role:** Quick access affordance to activities.
- **Risks:** Mostly fuzzy but low volume; tooltip clarity is key.
- **Study notes:** Keep concise wording to fit panel tooltip constraints.

### [plasma_applet_org.kde.plasma.showdesktop.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/plasma_applet_org.kde.plasma.showdesktop.po)
- **Purpose:** Localization for Show Desktop / Minimize All / Peek behavior.
- **Important symbols/config:** Toggle action pairs (`Restore Windows` vs `Minimize All Windows`, `Peek` vs `Stop Peeking`), explanatory subtitles.
- **Dependencies:** QML controllers for minimize/peek modes.
- **Integration role:** Core desktop visibility controls in panel.
- **Risks:** One fuzzy accessibility label; action opposites must remain clearly differentiated.
- **Study notes:** Recheck terminology for “peek” to preserve temporary/non-destructive nuance.

### [plasma_applet_org.kde.plasma.taskmanager.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/plasma_applet_org.kde.plasma.taskmanager.po)
- **Purpose:** Localization for Task Manager widget and its behavior/config/context menus.
- **Important symbols/config:** Extensive settings (grouping, sorting, filters, scrolling behavior, media controls, volume, pinning, window actions), backend “recent places/files” actions.
- **Dependencies:** C++ backend + many QML modules (`ConfigAppearance`, `ConfigBehavior`, `ContextMenu`, `Task`, `ToolTipInstance`).
- **Integration role:** High-traffic panel component affecting window management and media control.
- **Risks:** Very large surface with fuzzy and untranslated additions (`No Titlebar and Frame`, `Hide from Screencast`, scrolling behavior variants); accessibility impact is high.
- **Study notes:** Prioritize new interaction settings and sensitive window-management verbs; keep sentence-fragment continuity for configurable clauses.

### [plasma_applet_org.kde.plasma.trash.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/plasma_applet_org.kde.plasma.trash.po)
- **Purpose:** Localization for Trash widget status/menu.
- **Important symbols/config:** Dynamic states (`Emptying…`, item count plural, `Empty`, `Open`, settings entry).
- **Dependencies:** Simple QML widget.
- **Integration role:** File lifecycle feedback and actions from panel/desktop.
- **Risks:** Small file but status wording must be precise; one fuzzy state.
- **Study notes:** Verify count plural behavior with Sanskrit plural rule used in header.

### [plasma_applet_org.kde.plasma.windowlist.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/plasma_applet_org.kde.plasma.windowlist.po)
- **Purpose:** Localization for Window List widget configuration and placeholders.
- **Important symbols/config:** Active-app display mode, hover-open delay (`ms`), window filtering, sort strategies.
- **Dependencies:** QML config and main view.
- **Integration role:** Alternate task-switching/listing UI.
- **Risks:** Many empty `msgstr` values for key settings and units; likely heavy fallback to English.
- **Study notes:** Fill unit/label strings first (`ms`, sorting names) to stabilize config usability.

### [plasma_runner_kwin.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/plasma_runner_kwin.po)
- **Purpose:** Localization for KRunner entry that opens KWin debug console.
- **Important symbols/config:** Action label + description only.
- **Dependencies:** KRunner plugin (`kwin-runner.cpp`).
- **Integration role:** Developer/debug utility discoverable from launcher.
- **Risks:** Low complexity; ensure “debug console” is recognizable to technical users.
- **Study notes:** Keep concise and technical, avoid over-translation of product names.

### [plasma_runner_plasma-desktop.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/plasma_runner_plasma-desktop.po)
- **Purpose:** Localization for Plasma desktop/KWin interactive console runner keywords and descriptions.
- **Important symbols/config:** Keywords (`desktop console`, `wm console`, `:q:` variants), action labels, explanatory strings.
- **Dependencies:** KRunner plugin (`plasma-desktop-runner.cpp`).
- **Integration role:** Power-user command surface for script-path console launching.
- **Risks:** Keyword translation can break discoverability if not aligned with expected commands.
- **Study notes:** Preserve keyword intent; avoid translating command triggers unless upstream supports localized aliases.

### [plasma_shell_org.kde.plasma.desktop.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/plasma_shell_org.kde.plasma.desktop.po)
- **Purpose:** Major localization file for Plasma shell desktop/panel configuration, widget explorer, lockscreen, activity manager, and error/config dialogs.
- **Important symbols/config:** Very broad QML surface across shell subsystems; includes accessibility labels, confirmation dialogs, layout/panel controls, lockscreen actions, widget lifecycle actions.
- **Dependencies:** Extensive shell QML modules and plugin metadata; tightly coupled with KDE UI semantics.
- **Integration role:** Central language layer for core shell UX.
- **Risks:** Large number of fuzzy/untranslated recent strings (e.g., floating panel modes, website/help/license sections, widget uninstall states); high user impact and accessibility risk.
- **Study notes:** Prioritize by exposure: lockscreen + panel config + widget explorer, then long-tail admin/help pages.

### [plasma_toolbox_org.kde.paneltoolbox.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/plasma_toolbox_org.kde.paneltoolbox.po)
- **Purpose:** Localization for panel toolbox entrypoint text.
- **Important symbols/config:** Accessible name/description for “Configure Panel…” action.
- **Dependencies:** Small QML toolbox component.
- **Integration role:** Shortcut into panel configuration UI.
- **Risks:** Minimal scope; fuzzy tags on accessibility text.
- **Study notes:** Ensure wording matches panel config terminology used elsewhere.

### [plasmaactivitymanager.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sa/plasmaactivitymanager.po)
- **Purpose:** Localization for activity recency/time-ago labels and activity switcher actions.
- **Important symbols/config:** Time-relative plural strings (months/days/hours/minutes), generic labels (“Used some time ago”), switcher commands.
- **Dependencies:** C++ activity models/backends (`sortedactivitiesmodel.cpp`, `switcherbackend.cpp`).
- **Integration role:** Human-readable activity history and navigation action names.
- **Risks:** Time-relative grammar and pluralization correctness are critical; generic fallback labels may feel vague.
- **Study notes:** Verify linguistic naturalness for singular/plural time phrases under Sanskrit plural rule and UI truncation constraints.

