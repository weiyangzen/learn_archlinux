# Research: sources/desktop/plasma-workspace/po/da/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012750-f32546dc990e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### 1) `sources/desktop/plasma-workspace/po/da/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Danish localization for Digital Clock applet UI (clock, calendar, timezone, tooltip, clipboard time formats).
- **Important symbols/config:** Heavy use of `%1/%2` placeholders, plural forms (`msgid_plural`), context tags (`msgctxt`), and KUIT/HTML links (`formatDateTime` docs).
- **Dependencies/integration:** Bound to QML/C++ sources like `CalendarView.qml`, `config*.qml`, `plugin/timezonemodel.cpp`; loaded through KDE i18n runtime.
- **Risks:** Very large obsolete (`#~`) tail increases maintenance noise; some historic `fuzzy` remnants in obsolete entries can hide regressions during merges.
- **Study notes:** Good reference for timezone UX wording and pluralized “earlier/later” offset strings.

### 2) `sources/desktop/plasma-workspace/po/da/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Danish strings for icon applet file operations and properties.
- **Important symbols/config:** Error messages with `%1/%2`, basic actions (“Open Containing Folder”, “Properties”).
- **Dependencies/integration:** Maps to `iconapplet.cpp` and `qml/main.qml`.
- **Risks:** `PO-Revision-Date` is old (2017) vs newer template date; likely translation drift.
- **Study notes:** Small file; easy candidate for freshness audit.

### 3) `sources/desktop/plasma-workspace/po/da/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for lock/logout widget action list.
- **Important symbols/config:** Action labels/descriptions from `data.js`; includes power-state actions (sleep/hibernate/restart/shutdown).
- **Dependencies/integration:** Consumed by lock/logout plasmoid UI and action model.
- **Risks:** One current `fuzzy` obsolete context history; check consistency for “Sleep/Slumre” terminology across Plasma.
- **Study notes:** Useful to trace user-facing session/power wording baseline.

### 4) `sources/desktop/plasma-workspace/po/da/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Danish strings for virtual keyboard/input-method status applet.
- **Important symbols/config:** State labels (“unavailable/disabled/visible”), settings launcher text.
- **Dependencies/integration:** `qml/main.qml` only; straightforward status menu integration.
- **Risks:** Two active entries flagged `fuzzy` in source snippet, and untranslated nuance risk for new mode strings.
- **Study notes:** Focus review on “Show on non-mouse input” and “Show with all input devices”.

### 5) `sources/desktop/plasma-workspace/po/da/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Media controller applet localization (transport, shuffle/repeat, playback speed, tooltip hints).
- **Important symbols/config:** Dynamic `%1` formatting, playback-rate suffix `x`, multiline tooltips.
- **Dependencies/integration:** `ExpandedRepresentation.qml`, `main.qml`; tied to MPRIS-facing UI.
- **Risks:** Imperative phrasing quality issues (“midterklik for at afspil” grammar) can affect polish.
- **Study notes:** Good file for consistency checks between short button labels and tooltip verbs.

### 6) `sources/desktop/plasma-workspace/po/da/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Major localization surface for notifications/jobs UI and Do Not Disturb flows.
- **Important symbols/config:** Rich pluralization, time-relative compact strings, KUIT contexts, progress/throughput units.
- **Dependencies/integration:** Many QML components + C++ helpers (`filemenu.cpp`, `globalshortcuts.cpp`).
- **Risks:** At least one likely formatting error in plural string (`%2/s` in jobs line), one untranslated-ish terminology inconsistency (“bekendtgørelse” vs “notifikation” mixed).
- **Study notes:** High-impact file; prioritize placeholder/percent/unit validation and consistency pass.

### 7) `sources/desktop/plasma-workspace/po/da/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Strings for System Monitor applet and sensor detail config.
- **Important symbols/config:** `%1 Details`, action “Open System Monitor…”.
- **Dependencies/integration:** `package/contents/config/*.qml`, `ui/main.qml`.
- **Risks:** `PO-Revision-Date` older than template; minor drift possible.
- **Study notes:** Small and clean; low-risk maintenance target.

### 8) `sources/desktop/plasma-workspace/po/da/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Danish localization for System Tray behavior/configuration and expanded popup.
- **Important symbols/config:** Visibility policy labels, category headings, panel icon sizing/spacing/direction, warning KUIT text.
- **Dependencies/integration:** `qml/ConfigGeneral.qml`, `ExpandedRepresentation.qml`, `ExpanderArrow.qml`.
- **Risks:** One current entry appears untranslated (`msgstr ""` for Notifications-widget warning); typo risk (“udklipsholderhåndtør”).
- **Study notes:** Validate all warning/advisory paragraphs and ensure accessibility labels remain intact.

### 9) `sources/desktop/plasma-workspace/po/da/plasma_containmentactions_applauncher.po`
- **Purpose:** Localization for desktop containment action plugin launching app menus.
- **Important symbols/config:** One config checkbox and plugin configuration title.
- **Dependencies/integration:** `config.ui`, `launch.cpp`.
- **Risks:** Old revision (2021) vs newer POT.
- **Study notes:** Minimal file; easy to keep current.

### 10) `sources/desktop/plasma-workspace/po/da/plasma_containmentactions_contextmenu.po`
- **Purpose:** Strings for containment context menu actions (KRunner, terminal, lock, logout, display config).
- **Important symbols/config:** Tagged action group placeholders (`[Separator]`, `[Other Actions]`).
- **Dependencies/integration:** `menu.cpp` actions injected into desktop/panel context menus.
- **Risks:** Translation must preserve bracketed meta-label semantics.
- **Study notes:** Ensure consistent capitalization with other session/action modules.

### 11) `sources/desktop/plasma-workspace/po/da/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for “Switch Window” containment action plugin.
- **Important symbols/config:** UI mode choices (flat list/submenu/current desktop), “All Desktops”.
- **Dependencies/integration:** `config.ui`, `switch.cpp`.
- **Risks:** Very old revision (2014); potential stale terminology.
- **Study notes:** Verify desktop/workspace wording consistency with modern Plasma vocabulary.

### 12) `sources/desktop/plasma-workspace/po/da/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Strings for logout/shutdown/restart screens and splash phrase.
- **Important symbols/config:** Countdown plurals, update-install action labels, accelerator markers (`&`), firmware/boot-entry notices with `%1`.
- **Dependencies/integration:** `contents/logout/Logout.qml`, `contents/splash/Splash.qml`.
- **Risks:** Terminology mismatch spotted in one update+shutdown line (“genstarter” in shutdown context).
- **Study notes:** High-visibility UX; audit critical power-action verbs carefully.

### 13) `sources/desktop/plasma-workspace/po/da/plasma_runner_appstream.po`
- **Purpose:** KRunner plugin strings for finding/installing non-installed components.
- **Important symbols/config:** Query placeholder `:q:`, action “Get %1…”.
- **Dependencies/integration:** `appstreamrunner.cpp` tied to AppStream-backed search.
- **Risks:** Older revision date may miss newer runner phrasing conventions.
- **Study notes:** Keep `:q:` token untouched in translations.

### 14) `sources/desktop/plasma-workspace/po/da/plasma_runner_baloosearch.po`
- **Purpose:** File-search runner localization (type buckets and file actions).
- **Important symbols/config:** Category labels (Audio/Images/Videos/etc.), “Open Containing Folder”.
- **Dependencies/integration:** `baloosearchrunner.cpp`, Baloo index/search stack.
- **Risks:** Category nouns should stay plural-consistent for UI grouping.
- **Study notes:** Translator metadata fields correctly populated.

### 15) `sources/desktop/plasma-workspace/po/da/plasma_runner_bookmarksrunner.po`
- **Purpose:** KRunner bookmark search/listing strings.
- **Important symbols/config:** Keyword “bookmarks” and command description.
- **Dependencies/integration:** `bookmarksrunner.cpp`, browser bookmark backends.
- **Risks:** Very old revision (2009).
- **Study notes:** Simple but likely overdue modernization pass.

### 16) `sources/desktop/plasma-workspace/po/da/plasma_runner_calculatorrunner.po`
- **Purpose:** Calculator runner strings (copy result, function hint, approximation).
- **Important symbols/config:** Math operator list in explanatory text; approximation marker.
- **Dependencies/integration:** `calculatorrunner.cpp`.
- **Risks:** Technical text must preserve symbols exactly (`+, -, /, *, !, ^`).
- **Study notes:** Good candidate for terminology consistency with scientific calculator apps.

### 17) `sources/desktop/plasma-workspace/po/da/plasma_runner_kill.po`
- **Purpose:** Process-kill runner localization and config UI labels.
- **Important symbols/config:** `SIGTERM`/`SIGKILL`, trigger word settings, sort mode labels.
- **Dependencies/integration:** `killrunner.cpp`, `killrunner_config.*`, `killrunner_config.ui`.
- **Risks:** Potentially rough/dated wording (“dræb”) and old tooltip phrasing.
- **Study notes:** Safety-critical semantics; action labels should be unambiguous.

### 18) `sources/desktop/plasma-workspace/po/da/plasma_runner_locations.po`
- **Purpose:** Location runner text for local/network/web paths and actions.
- **Important symbols/config:** “Open/Launch with/Go to/Send email to” action variants.
- **Dependencies/integration:** `locationrunner.cpp`.
- **Risks:** Old revision (2013), mixed terminology for “locations/paths”.
- **Study notes:** Ensure URI/email action verbs remain distinct.

### 19) `sources/desktop/plasma-workspace/po/da/plasma_runner_placesrunner.po`
- **Purpose:** Runner strings for file-manager Places.
- **Important symbols/config:** Trigger keyword “places”, list and match descriptions.
- **Dependencies/integration:** `placesrunner.cpp` and KFilePlaces model.
- **Risks:** Old translation age (2009).
- **Study notes:** Tiny file; easy to refresh.

### 20) `sources/desktop/plasma-workspace/po/da/plasma_runner_recentdocuments.po`
- **Purpose:** Recent-documents runner localization.
- **Important symbols/config:** Query description and “Open Containing Folder”.
- **Dependencies/integration:** `recentdocuments.cpp`.
- **Risks:** Old revision; modern “recent files” language may differ.
- **Study notes:** Placeholder `:q:` integrity check needed.

### 21) `sources/desktop/plasma-workspace/po/da/plasma_runner_services.po`
- **Purpose:** Application/service runner localization for matching app names/descriptions and jump-list actions.
- **Important symbols/config:** Composite format `%1 - %2` and query phrase.
- **Dependencies/integration:** `servicerunner.cpp`.
- **Risks:** Old revision (2020); check compatibility with current launcher semantics.
- **Study notes:** Keep `%1/%2` order as intended for action/application readability.

### 22) `sources/desktop/plasma-workspace/po/da/plasma_runner_sessions.po`
- **Purpose:** Session-management runner commands and keywords.
- **Important symbols/config:** Semicolon-separated trigger keywords, action names (log out, shut down, restart, lock, save, switch user).
- **Dependencies/integration:** `sessionrunner.cpp`, session/power management stack.
- **Risks:** Duplicate keyword translations (“genstart;genstart”, “sluk;sluk”) reduce synonym coverage.
- **Study notes:** High command-discovery impact; improve keyword variety.

### 23) `sources/desktop/plasma-workspace/po/da/plasma_runner_shell.po`
- **Purpose:** Shell command runner localization.
- **Important symbols/config:** “Run in Terminal Window”, command match description with `:q:`.
- **Dependencies/integration:** `shellrunner.cpp`.
- **Risks:** Old translation age; ensure shell terminology still natural.
- **Study notes:** Keep technical wording concise because it appears in quick-runner hints.

### 24) `sources/desktop/plasma-workspace/po/da/plasma_runner_webshortcuts.po`
- **Purpose:** Web-shortcut runner strings (search provider query dispatch, private/incognito variants).
- **Important symbols/config:** Format “Search %1 for %2”, DuckDuckGo bang syntax mention.
- **Dependencies/integration:** `webshortcutrunner.cpp`, browser profile/incognito capability checks.
- **Risks:** Must preserve quoted `%1` and `:q:` behavior.
- **Study notes:** Good place to verify private/incognito wording consistency.

### 25) `sources/desktop/plasma-workspace/po/da/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Minimal localization for solid-color wallpaper plugin config.
- **Important symbols/config:** “Color” label and color picker action.
- **Dependencies/integration:** `contents/ui/config.qml`.
- **Risks:** Old revision (2015), but low complexity.
- **Study notes:** Essentially stable.

### 26) `sources/desktop/plasma-workspace/po/da/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large localization set for image/slideshow wallpaper UI and CLI helper messages.
- **Important symbols/config:** Positioning modes, dynamic wallpaper switching policy, slideshow order/intervals, file/folder management actions, `%1` placeholders, CLI diagnostics.
- **Dependencies/integration:** QML UI (`imagepackage`, `slideshowpackage`), backend C++ (`imagebackend.cpp`), CLI tool (`plasma-apply-wallpaperimage.cpp`), file-item action plugin.
- **Risks:** Some active `fuzzy` markers and mixed ellipsis style (`...` vs `…`); translation quality issues in technical error strings can mislead troubleshooting.
- **Study notes:** High-value file for UX and tooling; prioritize placeholder, punctuation, and error-text correctness.

### 27) `sources/desktop/plasma-workspace/po/da/plasmashell.po`
- **Purpose:** Core Plasma shell localization (startup/errors, OSD messages, panel/desktop actions, preview banner).
- **Important symbols/config:** Extensive action labels, `%1/%2` version strings, bug-report prompts, power/network/touchpad OSD state texts.
- **Dependencies/integration:** C++ shell core (`desktopview.cpp`, `main.cpp`, `osd.cpp`, `shellcorona.cpp`, etc.).
- **Risks:** Some product-name capitalization inconsistency (“Kde” vs “KDE”), and high impact if placeholders/context mismatched.
- **Study notes:** Critical system-facing file; regression checks should include OSD brevity and command discoverability.

### 28) `sources/desktop/plasma-workspace/po/da/plasmashellprivateplugin.po`
- **Purpose:** Shared/private shell plugin strings (calendar sections, widget explorer categories, session model, timezone selector).
- **Important symbols/config:** Category taxonomies, compatibility warnings with Plasma versions, kcfg labels for screen lock settings.
- **Dependencies/integration:** Mixed QML/C++ modules (`widgetexplorer.cpp`, calendar QML, session/timezone components).
- **Risks:** Typo risk (“Atronomi”), long compatibility warnings must keep `%1/%2` semantics.
- **Study notes:** Important cross-module vocabulary source; keep category names aligned with app catalog terms.

### 29) `sources/desktop/plasma-workspace/po/da/plasmawindowed.po`
- **Purpose:** Localization for standalone “Plasma Windowed” host app.
- **Important symbols/config:** CLI/help descriptions and close-window action.
- **Dependencies/integration:** `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Risks:** Minor grammar issues (“Appletten er åben” where infinitive expected).
- **Study notes:** Small and recent; easy polish pass.

### 30) `sources/desktop/plasma-workspace/po/da/session-shortcuts-kded.po`
- **Purpose:** Strings for session management global shortcut actions.
- **Important symbols/config:** Actions with and without confirmation (logout/shutdown/reboot).
- **Dependencies/integration:** `main.cpp` in kded module registering global actions.
- **Risks:** Must remain distinct from runner/lock-logout wording to avoid ambiguity in shortcut settings UI.
- **Study notes:** Compact but high-visibility in shortcuts KCM.

### 31) `sources/desktop/plasma-workspace/po/da/soliduiserver.po`
- **Purpose:** Localization for Solid UI password prompt when accessing protected devices.
- **Important symbols/config:** `%1` device placeholder in credential request.
- **Dependencies/integration:** `soliduiserver.cpp` device access flow.
- **Risks:** Old revision (2008); style may be dated but functionally clear.
- **Study notes:** Security-sensitive prompt should be concise and explicit; retain quoted device name formatting.

