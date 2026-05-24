# Research: sources/desktop/plasma-desktop/po/en_GB/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012018-414137637e03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/en_GB/kcm_touchpad.po`
- **Purpose:** en_GB localization for the Touchpad KCM (device detection/errors, pointer behavior, tapping/scrolling/click emulation UI).
- **Important symbols/config:** Backend error strings (`kwin_wayland`, `x11/xlibbackend`), QML option labels/tooltips in `ui/main.qml`, and many obsolete (`#~`) legacy strings showing historical feature surface.
- **Dependencies:** KCM backend selection (`kcm.cpp`), libinput/KWin/X11 paths, QML UI, KDE i18n context markers (`msgctxt`, plural forms).
- **Integration role:** Supplies runtime text for touchpad settings and backend failure paths; context-rich strings indicate strong accessibility/i18n discipline.
- **Risks/study notes:** Multiple `#, fuzzy` and some empty `msgstr` entries indicate translation drift; terminology shift from “touchpad” to “pointer device” should be checked for consistency across related KCMs.

## `sources/desktop/plasma-desktop/po/en_GB/kcm_touchscreen.po`
- **Purpose:** en_GB strings for Touchscreen KCM, mainly device selection and target-display mapping.
- **Important symbols/config:** `kcmtouchscreen.cpp` format string `%1 - (%2,%3 %4×%5)`, QML placeholders and labels (`No touchscreens found`, `Enabled`, `Target display`).
- **Dependencies:** Touchscreen KCM C++ model data + QML form; KDE format placeholders must remain exact.
- **Integration role:** Bridges hardware/display mapping UI and localization, especially for multi-monitor coordinate presentation.
- **Risks/study notes:** Contains fuzzy entries; small file but high UX impact because wrong wording can confuse display-target assignment.

## `sources/desktop/plasma-desktop/po/en_GB/kcm_workspace.po`
- **Purpose:** Localization for general workspace behavior KCM (Plasma tooltips/OSD, scrolling, clicking, drag-and-drop, tablet mode).
- **Important symbols/config:** Strings tied to `workspaceoptions_*.kcfg` keys (`singleClick`, `smoothScroll`, `tabletMode`, `primarySelection`, `osdEnabled`).
- **Dependencies:** QML UI + KConfigXT-backed settings in KDE globals/KWin/Plasma config groups.
- **Integration role:** User-facing text for cross-component behavior toggles affecting Plasma, KWin, and app interaction semantics.
- **Risks/study notes:** Several new strings untranslated (`msgstr ""`); rename from “Touch Mode” to “Tablet Mode” suggests recent conceptual migration that should be audited for consistency.

## `sources/desktop/plasma-desktop/po/en_GB/kcmkclock.po`
- **Purpose:** en_GB translation for Date & Time KCM (time/date/timezone and failure messaging).
- **Important symbols/config:** UI `.ui` labels, explanatory help text in `dtime.cpp`, privileged operation errors in `main.cpp` (`Unable to set timezone`, etc.).
- **Dependencies:** Qt Widgets UI, system time/NTP/timezone backends, privilege/auth flows.
- **Integration role:** Provides user guidance and error clarity for system-level time changes.
- **Risks/study notes:** Active strings are stable; many obsolete legacy NTP/manual-timezone strings indicate significant historical backend/UI refactor.

## `sources/desktop/plasma-desktop/po/en_GB/kcmmouse.po`
- **Purpose:** Localization for Mouse/Pointer KCM (device enablement, handedness, acceleration, scrolling, extra-button bindings).
- **Important symbols/config:** Backend errors (`kwin_wl_backend.cpp`, `kcm.cpp`), extra-button binding workflow in `ui/bindings.qml`, behavior controls in `ui/main.qml`.
- **Dependencies:** Pointer backend abstraction + QML front-end + input stack via KWin/libinput.
- **Integration role:** Human-readable layer for device configuration and per-device advanced binding flows.
- **Risks/study notes:** Contains fuzzy/new untranslated strings; many shared phrases with touchpad KCM imply a need for terminology harmonization across modules.

## `sources/desktop/plasma-desktop/po/en_GB/kcmqtquicksettings.po`
- **Purpose:** en_GB strings for low-level Plasma QtQuick rendering settings.
- **Important symbols/config:** `kcfg_SceneGraphBackend`, `kcfg_RenderLoop`, `kcfg_ForceGlCoreProfile`; warning text explicitly flags breakage risk.
- **Dependencies:** Qt Scene Graph backend/runtime, Plasma’s KConfig bindings, Qt Widgets-based settings UI.
- **Integration role:** Exposes expert-only rendering fallback/tuning controls for Plasma shell rendering path.
- **Risks/study notes:** PO revision is old relative to template date; potential untranslated additions and stale wording around backend names/casing.

## `sources/desktop/plasma-desktop/po/en_GB/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB attachment flow).
- **Important symbols/config:** Protocol-specific instruction strings in `knetattach.cpp`, wizard fields in `.ui` (`Server`, `Port`, `Folder`, `Use encryption`), action labels (`Save & Connect`).
- **Dependencies:** Qt Wizard UI, kioslaves/network protocols, connection validation path.
- **Integration role:** Textual guidance for creating persistent remote folder entries.
- **Risks/study notes:** Very old PO revision; likely lagging modern UX terminology and newly added strings.

## `sources/desktop/plasma-desktop/po/en_GB/org.kde.plasma.emojier.po`
- **Purpose:** en_GB localization for Emoji Selector applet/app.
- **Important symbols/config:** Search/history actions, skin-tone variant labels/menu, category names in `emojicategory.cpp`, clipboard feedback.
- **Dependencies:** QML UI, emoji data/categories, clipboard integration.
- **Integration role:** Enables discoverability and accessibility of emoji browsing/selection workflows.
- **Risks/study notes:** Old revision and multiple empty/fuzzy entries; skin-tone/variant strings are sensitive to clarity and should be prioritized.

## `sources/desktop/plasma-desktop/po/en_GB/plasma-desktop-sddm-theme.po`
- **Purpose:** Strings for Plasma SDDM login theme (username/password, power/session buttons, status).
- **Important symbols/config:** `Login.qml`, `Main.qml`, `KeyboardButton.qml`, `SessionButton.qml` labels and accessibility contexts.
- **Dependencies:** SDDM QML theme runtime, power/session capability exposure, keyboard layout/session selection.
- **Integration role:** Login-screen UX text including core auth actions and accessibility labels.
- **Risks/study notes:** Several fuzzy entries; login context is high-visibility and should avoid ambiguity (“Log in” vs “Log In” consistency).

## `sources/desktop/plasma-desktop/po/en_GB/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop containment/folder view applet config and context menus.
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), folder model actions (`Refresh`, `Empty Trash`, `Show Target`), view property menus (sort/arrange/icon size).
- **Dependencies:** QML config UIs, folder plugin C++ (`foldermodel.cpp`, `viewpropertiesmenu.cpp`), KIO file operations.
- **Integration role:** Core text layer for desktop-as-folder behavior and icon management.
- **Risks/study notes:** Large file with many fuzzy/new strings; high chance of inconsistent phrasing across config dialog and runtime context menu paths.

## `sources/desktop/plasma-desktop/po/en_GB/plasma_applet_org.kde.panel.po`
- **Purpose:** en_GB strings for panel applet edit overlay interactions.
- **Important symbols/config:** Widget menu actions (`Remove`, `Configure`, `Show Alternatives`), spacer controls (`Spacer width`, `Flexible size`), “Add Widgets…” entry.
- **Dependencies:** Panel QML edit-mode overlay and widget management actions.
- **Integration role:** Minimal but critical strings for in-place panel customization.
- **Risks/study notes:** Mostly small surface; fuzzy markers suggest small accessibility/context metadata updates not fully reconciled.

## `sources/desktop/plasma-desktop/po/en_GB/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard layout indicator applet configuration.
- **Important symbols/config:** Display style choices (label/flag), missing-flag placeholder, shortcut to open keyboard KCM.
- **Dependencies:** QML config pages and keyboard layout subsystem.
- **Integration role:** Controls user-facing representation of active keyboard layout in panel.
- **Risks/study notes:** Old revision; untranslated modern accessibility/context metadata likely.

## `sources/desktop/plasma-desktop/po/en_GB/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Strings for classic Kicker launcher applet.
- **Important symbols/config:** Favorites actions, application display modes, category visibility toggles, search options, “newly-installed” badges, optional dark mode preference.
- **Dependencies:** QML menu representations, activity-aware tools JS, app metadata/recent-data providers.
- **Integration role:** Localization for an alternative launcher UX with configurable behavior and sorting.
- **Risks/study notes:** Old revision and multiple new strings; parity with Kickoff terminology should be reviewed to reduce user confusion.

## `sources/desktop/plasma-desktop/po/en_GB/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for Kickoff launcher (main default application menu).
- **Important symbols/config:** Icon/label customization, sidebar behavior, category presentation, power/session button modes, search plugin configuration, “new” app badges.
- **Dependencies:** QML components (`ConfigGeneral`, delegates, pages), menu model tooling in `code/tools.js`, KRunner/search integration.
- **Integration role:** Central launcher text and configuration semantics used daily by most users.
- **Risks/study notes:** Many fuzzy/new entries; accessibility strings are richer than older revisions and need careful verification.

## `sources/desktop/plasma-desktop/po/en_GB/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for Input Method panel applet configuration and context menu.
- **Important symbols/config:** IM list orientation, custom font selection, panel icon size modes, actions (`Configure Input Method`, `Reload Config`, `Exit Input Method`).
- **Dependencies:** QML UI + external input method framework integration.
- **Integration role:** User bridge between Plasma panel and IME control/status surface.
- **Risks/study notes:** Older revision; shared historical strings with emoji app remnants in obsolete section indicate past component overlap/refactor.

## `sources/desktop/plasma-desktop/po/en_GB/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager applet.
- **Important symbols/config:** Layout/text display options, behavior for selecting current desktop/activity, overflow/window-count tooltips, context actions for desktop/activity management.
- **Dependencies:** QML pager UI, virtual desktop and activities subsystems.
- **Integration role:** Defines concise control text for workspace navigation and management.
- **Risks/study notes:** Contains fuzzy entries but generally consistent; pluralized tooltip strings are important for correctness.

## `sources/desktop/plasma-desktop/po/en_GB/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Strings for activity-manager launcher applet.
- **Important symbols/config:** Icon/title display choices, tooltip/status text, action to open activity manager and configure activities.
- **Dependencies:** QML applet + activities backend.
- **Integration role:** Lightweight entry point into activities management with configurable panel representation.
- **Risks/study notes:** Small file but has fuzzy metadata updates; easy candidate for quick cleanup.

## `sources/desktop/plasma-desktop/po/en_GB/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for “Show Desktop” applet (minimize-all and peek modes).
- **Important symbols/config:** Dual-mode actions (`Restore Windows`, `Minimize All Windows`, `Peek at Desktop`) and corresponding tooltip subtitles.
- **Dependencies:** QML controllers (`MinimizeAllController`, `PeekController`) and window manager behavior.
- **Integration role:** Supplies action/state wording for taskbar desktop-peek interaction.
- **Risks/study notes:** Terminology around “minimize/minimise” is intentionally en_GB-adjusted; keep consistency with other window-management strings.

## `sources/desktop/plasma-desktop/po/en_GB/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Large localization surface for Task Manager widget (appearance, grouping, filters, context menu, media/audio controls).
- **Important symbols/config:** Backend “Recent Places/Downloads” actions, extensive behavior toggles (grouping, scrolling behavior, filters), deep window action menu entries, tooltip/media controls.
- **Dependencies:** QML task manager UI, task backend C++, KWin window actions, media session/audio integration, activities/desktops models.
- **Integration role:** Critical runtime text for one of Plasma’s most-used widgets, including advanced accessibility/tooltips.
- **Risks/study notes:** High complexity and many recent additions (`PO-Revision` relatively fresh but still fuzzy lines); ensure punctuation and smart-quote usage are uniform to avoid UI inconsistencies.

## `sources/desktop/plasma-desktop/po/en_GB/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash/Wastebin widget state and menu actions.
- **Important symbols/config:** Status strings (`Emptying…`, plural item counts), actions (`Open`, `Empty`, settings entry).
- **Dependencies:** QML widget with KIO trash state backend.
- **Integration role:** Tiny but visible status surface in panel/desktop.
- **Risks/study notes:** British “Wastebin” localization is deliberate; check cross-widget consistency where “Trash” remains product name/title.

## `sources/desktop/plasma-desktop/po/en_GB/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List applet configuration and empty-state/runtime labels.
- **Important symbols/config:** Active-app display mode options, hover-open delay with plural ms formatting, window filtering/sorting options.
- **Dependencies:** QML config + window model filtering/sorting backends.
- **Integration role:** Controls semantics for alternate task-switch/list widget behavior.
- **Risks/study notes:** Many currently empty `msgstr` fields indicate incomplete en_GB coverage for newer options.

## `sources/desktop/plasma-desktop/po/en_GB/plasma_runner_kwin.po`
- **Purpose:** KRunner plugin text for opening KWin debug console.
- **Important symbols/config:** Single action + description pair in `kwin-runner.cpp`.
- **Dependencies:** KRunner plugin API, KWin debug tooling.
- **Integration role:** Exposes developer/debug command in launcher search.
- **Risks/study notes:** Minimal file; old revision likely fine unless command wording changed upstream.

## `sources/desktop/plasma-desktop/po/en_GB/plasma_runner_plasma-desktop.po`
- **Purpose:** KRunner keywords and descriptions for opening Plasma/KWin interactive consoles with optional script path.
- **Important symbols/config:** Keywords (`desktop console`, `wm console`, `:q:` variants) and action labels.
- **Dependencies:** KRunner plugin parser/matcher and console launch endpoints.
- **Integration role:** Enables power-user scripted debugging entry points from KRunner.
- **Risks/study notes:** Very old revision; keyword text should be checked carefully since keyword changes can break discoverability.

## `sources/desktop/plasma-desktop/po/en_GB/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Major localization file for Plasma shell desktop/panel configuration UI, widget explorer, lock screen, activity manager, and edit mode.
- **Important symbols/config:** Extensive QML config labels/actions (`PanelConfiguration`, `WidgetExplorer`, `AppletConfiguration`, lockscreen controls), accessibility descriptions, and contextual tooltips.
- **Dependencies:** Broad shell stack: Plasma shell QML, widget framework, activities, panel management, lockscreen, plugin metadata.
- **Integration role:** Central i18n resource across multiple shell subsystems; key to coherent UX and accessibility.
- **Risks/study notes:** Very large and evolving; many fuzzy/new strings and recent conceptual changes (e.g., panel floating/opacity modes, uninstall workflows) warrant focused regression review.

## `sources/desktop/plasma-desktop/po/en_GB/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Strings for panel toolbox button accessibility/description.
- **Important symbols/config:** `Configure Panel…` accessible name and description.
- **Dependencies:** Panel toolbox QML in edit affordance layer.
- **Integration role:** Small but important for screen-reader and discoverability of panel settings.
- **Risks/study notes:** Old revision; capitalization/UI acronym style (“UI” vs “ui”) may need normalization.

## `sources/desktop/plasma-desktop/po/en_GB/plasmaactivitymanager.po`
- **Purpose:** Localization for activity manager backend relative-time labels and activity switch actions.
- **Important symbols/config:** Time-bucket strings in `sortedactivitiesmodel.cpp` (months/days/hours/minutes) and switcher actions in `switcherbackend.cpp`.
- **Dependencies:** Activity history model and keyboard/activity switch backend.
- **Integration role:** Provides readable recency labels and action names for activity navigation UX.
- **Risks/study notes:** Small, old file; plural handling is crucial and appears explicitly covered via `msgid_plural` entries.

