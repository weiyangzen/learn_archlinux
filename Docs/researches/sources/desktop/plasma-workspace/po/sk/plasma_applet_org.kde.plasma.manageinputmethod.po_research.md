# Research: sources/desktop/plasma-workspace/po/sk/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012999-e98cccf7a10d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [plasma_applet_org.kde.plasma.lock_logout.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_applet_org.kde.plasma.lock_logout.po)
- **Purpose:** Slovak localization for the Lock/Logout Plasma applet (session/power actions).
- **Important symbols/config:** `config.qml`/`ConfigGeneral.qml` labels; `data.js` action strings (`Lock`, `Switch user`, `Shut down`, `Restart`, `Log out`, `Sleep`, `Hibernate`) with tooltip contexts.
- **Dependencies/integration:** Bound to QML + JS action model; consumed by applet UI and menu/tooltips.
- **Risks/study notes:** `PO-Revision-Date` (2023) lags `POT` (2026); one active translation is still English (`Log out`), and old fuzzy/obsolete entries indicate churn.

### [plasma_applet_org.kde.plasma.manageinputmethod.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_applet_org.kde.plasma.manageinputmethod.po)
- **Purpose:** Slovak strings for virtual keyboard/input-method management applet.
- **Important symbols/config:** Status states (`unavailable`, `disabled`, `visible`) and behavior toggles (`non-mouse input`, `all input devices`), plus configure action.
- **Dependencies/integration:** Driven by `qml/main.qml`; surfaced in system tray/input method control flow.
- **Risks/study notes:** Translation snapshot is older than POT; check for newly introduced untranslated strings and status wording consistency.

### [plasma_applet_org.kde.plasma.mediacontroller.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_applet_org.kde.plasma.mediacontroller.po)
- **Purpose:** Localization for media controller widget (compact + expanded views).
- **Important symbols/config:** Playback controls (`Previous`, `Play/Pause`, `Next`, `Stop`, `Quit`), shuffle/repeat, playback rate labels (`%1x`, `-%1` remaining time), “Choose player automatically”.
- **Dependencies/integration:** QML views (`AlbumArtStackView`, `ExpandedRepresentation`, `main.qml`) with placeholder-heavy tooltips.
- **Risks/study notes:** Placeholder/context-sensitive strings are error-prone; revision is older than POT, so verify any recent transport/control additions.

### [plasma_applet_org.kde.plasma.notifications.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_applet_org.kde.plasma.notifications.po)
- **Purpose:** Large localization catalog for notification center, job progress UI, and DND controls.
- **Important symbols/config:** Plural-heavy counters/time labels, job details (`%2 of %1`, bytes/files/folders), DND presets (`1h`, `4h`, `until Monday`), global shortcut OSD strings.
- **Dependencies/integration:** Mixed QML components + C++ helpers (`fileinfo.cpp`, `filemenu.cpp`, `globalshortcuts.cpp`); central to Plasma notification UX.
- **Risks/study notes:** At least one likely wrong active translation (`Notification history cleared` mapped to “Notifications On” text); revision lags POT, so re-audit active/ unread wording and OSD semantics.

### [plasma_applet_org.kde.plasma.systemmonitor.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_applet_org.kde.plasma.systemmonitor.po)
- **Purpose:** Localization for the lightweight System Monitor applet and config.
- **Important symbols/config:** Appearance/config pages (`%1 Details`, `Sensors Details`) and action `Open System Monitor…`.
- **Dependencies/integration:** QML package config and main representation.
- **Risks/study notes:** Small surface area but stale revision vs POT; validate any newly added sensor/action strings.

### [plasma_applet_org.kde.plasma.systemtray.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_applet_org.kde.plasma.systemtray.po)
- **Purpose:** Localization for system tray behavior, appearance, and hidden-items popup.
- **Important symbols/config:** Entry visibility modes, safety warnings for disabling tray entries, icon size/spacing/direction controls, expander actions (`Show hidden icons`, `Close popup`).
- **Dependencies/integration:** QML config + expanded representation + hidden-items view.
- **Risks/study notes:** Potential semantic mismatch (`Direction:` translated as non-direction text); check warnings and advanced settings for precise UX meaning; POT newer than revision.

### [plasma_containmentactions_applauncher.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_containmentactions_applauncher.po)
- **Purpose:** Strings for containment mouse-action plugin that opens application launcher.
- **Important symbols/config:** `Show applications by name` option and plugin config label.
- **Dependencies/integration:** `config.ui` + `launch.cpp` for desktop/panel contextual actions.
- **Risks/study notes:** Minimal file; mainly watch for terminology consistency with launcher naming elsewhere.

### [plasma_containmentactions_contextmenu.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_containmentactions_contextmenu.po)
- **Purpose:** Localization for desktop context-menu containment action plugin.
- **Important symbols/config:** Actions: KRunner, terminal, lock/logout screen, display config; structural tokens (`[Other Actions]`, `[Separator]`).
- **Dependencies/integration:** `menu.cpp`; bridges shell actions into right-click menu.
- **Risks/study notes:** Old/obsolete entries show behavior rename history; verify current labels align with modern Settings naming.

### [plasma_containmentactions_switchwindow.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_containmentactions_switchwindow.po)
- **Purpose:** Localization for window-switch containment action plugin.
- **Important symbols/config:** Display mode radio options (flat list, per-desktop submenu, current desktop only), menu labels (`Windows`, `All Desktops`).
- **Dependencies/integration:** `config.ui` + `switch.cpp`.
- **Risks/study notes:** Very old translation date (2014) against 2026 POT; high chance of untranslated/new strings outside shown subset.

### [plasma_interactiveconsole.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_interactiveconsole.po)
- **Purpose:** Strings for Plasma interactive scripting console (Plasma/KWin modes).
- **Important symbols/config:** Toolbar/actions (`Execute`, `Plasma`, `KWin`, `Templates`, `Load`, `Use`), file dialogs, runtime/output diagnostics.
- **Dependencies/integration:** `interactiveconsole.cpp`; developer/debug tooling in Plasma ecosystem.
- **Risks/study notes:** Ensure technical terms stay consistent with developer UI; mostly healthy and recent compared to others.

### [plasma_lookandfeel_org.kde.lookandfeel.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_lookandfeel_org.kde.lookandfeel.po)
- **Purpose:** Localization for look-and-feel package strings, especially logout/shutdown/restart screens and splash text.
- **Important symbols/config:** Countdown plurals, update+restart/shutdown buttons, multi-user warnings, firmware/bootloader messaging.
- **Dependencies/integration:** `contents/logout/Logout.qml` and `contents/splash/Splash.qml`.
- **Risks/study notes:** Multiple likely semantic errors in active strings (e.g., shutdown/update text translated as restart variants; bootloader line translated as firmware screen); prioritize targeted QA here.

### [plasma_runner_appstream.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_runner_appstream.po)
- **Purpose:** KRunner AppStream runner localization (discover non-installed components).
- **Important symbols/config:** Query description and acquisition action (`Get %1…`).
- **Dependencies/integration:** `appstreamrunner.cpp`; feeds KRunner result text.
- **Risks/study notes:** Old revision date; check style consistency with Discover/AppStream terminology.

### [plasma_runner_baloosearch.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_runner_baloosearch.po)
- **Purpose:** Localization for Baloo-backed file search runner.
- **Important symbols/config:** Runner title (`File Search`), action (`Open Containing Folder`), media/type buckets (`Audio`, `Images`, `Videos`, etc.).
- **Dependencies/integration:** `baloosearchrunner.cpp`; integrates with indexed search results.
- **Risks/study notes:** Placeholder translator metadata still generic; confirm category nouns fit UI plural behavior.

### [plasma_runner_bookmarksrunner.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_runner_bookmarksrunner.po)
- **Purpose:** KRunner bookmarks search/list localization.
- **Important symbols/config:** `bookmarks` keyword and listing description.
- **Dependencies/integration:** `bookmarksrunner.cpp`; likely consumed by browser bookmark providers.
- **Risks/study notes:** Very old file (2009); includes non-diacritic Slovak (“zalozky”), likely needs normalization.

### [plasma_runner_calculatorrunner.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_runner_calculatorrunner.po)
- **Purpose:** Localization for calculator runner and result actions.
- **Important symbols/config:** `Copy to Clipboard`, math-expression description, hint to enter common function, `Approximation` label.
- **Dependencies/integration:** `calculatorrunner.cpp`.
- **Risks/study notes:** Good coverage of user guidance; verify punctuation/terminology consistency with KRunner math UX.

### [plasma_runner_kill.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_runner_kill.po)
- **Purpose:** Process termination runner localization plus config dialog strings.
- **Important symbols/config:** Kill modes (`SIGTERM`, `SIGKILL`), trigger word settings, sort criteria (`CPU usage`, inverted, none), process detail labels.
- **Dependencies/integration:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`.
- **Risks/study notes:** Some wording is awkward/dated; safety-critical semantics should be reviewed to avoid accidental misuse.

### [plasma_runner_locations.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_runner_locations.po)
- **Purpose:** Localization for generic location/path runner.
- **Important symbols/config:** Actions (`Open`, `Launch with`, `Go to`, `Send email to`) and mixed local/network/internet query description.
- **Dependencies/integration:** `locationrunner.cpp`.
- **Risks/study notes:** Very old translation; validate URI/location wording against current KIO behavior.

### [plasma_runner_placesrunner.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_runner_placesrunner.po)
- **Purpose:** KRunner integration for file-manager “Places”.
- **Important symbols/config:** Trigger/keyword `places`, list-all and query-match descriptions.
- **Dependencies/integration:** `placesrunner.cpp`; likely tied to Dolphin/KFilePlaces model.
- **Risks/study notes:** Old translation vintage; small file but high visibility keyword.

### [plasma_runner_recentdocuments.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_runner_recentdocuments.po)
- **Purpose:** Localization for recent-documents runner.
- **Important symbols/config:** Query description and `Open Containing Folder` action.
- **Dependencies/integration:** `recentdocuments.cpp`.
- **Risks/study notes:** Limited string set; confirm recency wording aligns with current activity/history backend.

### [plasma_runner_services.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_runner_services.po)
- **Purpose:** Localization for application/service runner (name/description matching).
- **Important symbols/config:** Jump-list result formatting `%1 - %2`; general app search description.
- **Dependencies/integration:** `servicerunner.cpp`; key for app launching from KRunner.
- **Risks/study notes:** Old revision; verify that modern “System Settings”/component names remain aligned in related catalogs.

### [plasma_runner_sessions.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_runner_sessions.po)
- **Purpose:** Session-control runner localization (logout/restart/shutdown/lock/save/switch user).
- **Important symbols/config:** Semicolon-separated keyword triggers and action labels.
- **Dependencies/integration:** `sessionrunner.cpp`; maps textual commands to session manager operations.
- **Risks/study notes:** Some active strings appear typo-prone (`Vypnut`); keyword quality directly affects discoverability, so prioritize lexical cleanup.

### [plasma_runner_shell.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_runner_shell.po)
- **Purpose:** Localization for shell command runner.
- **Important symbols/config:** `Run in Terminal Window`, command-match description, `Run %1`.
- **Dependencies/integration:** `shellrunner.cpp`; interfaces with command execution path.
- **Risks/study notes:** Old translation base; ensure wording does not imply elevated privileges or altered execution mode.

### [plasma_runner_webshortcuts.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_runner_webshortcuts.po)
- **Purpose:** Localization for web shortcuts runner (search providers and bang syntax).
- **Important symbols/config:** Template `Search %1 for %2`, DuckDuckGo bang description, private/incognito window actions.
- **Dependencies/integration:** `webshortcutrunner.cpp`; plugs into browser launch behavior.
- **Risks/study notes:** Distinction between private/incognito variants should match browser backend capabilities.

### [plasma_wallpaper_org.kde.color.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_wallpaper_org.kde.color.po)
- **Purpose:** Solid-color wallpaper plugin localization.
- **Important symbols/config:** `Color:` and `Select Background Color`.
- **Dependencies/integration:** `contents/ui/config.qml`.
- **Risks/study notes:** Tiny and stable, but very old revision; easy candidate for quick freshness pass.

### [plasma_wallpaper_org.kde.image.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasma_wallpaper_org.kde.image.po)
- **Purpose:** Major localization catalog for image/slideshow wallpaper plugin, CLI wallpaper setter, and file-manager wallpaper actions.
- **Important symbols/config:** Fill/positioning modes, dynamic wallpaper policy, slideshow ordering/interval, folder/image management actions, CLI validation/error/success strings.
- **Dependencies/integration:** QML UI (`imagepackage`, `slideshowpackage`), C++ backend (`imagebackend.cpp`), CLI (`plasma-apply-wallpaperimage.cpp`), file action plugin.
- **Risks/study notes:** Broad surface with many placeholders/plurals; review for typos and semantic precision in operational/error messages because these affect scripting and file manager workflows.

### [plasmashell.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasmashell.po)
- **Purpose:** Core Plasma shell localization (startup, panel/desktop actions, OSD, diagnostics, global actions).
- **Important symbols/config:** Edit mode toggles, preview banner controls, crash/OpenGL failure messages, OSD states (audio/network/power/input), shell CLI options.
- **Dependencies/integration:** Multiple shell C++ units (`desktopview`, `main`, `osd`, `panelview`, `shellcorona`, etc.) + QML OSD.
- **Risks/study notes:** High-impact catalog; includes many versioned strings and operational warnings. Reconcile stale translation date with 2026 POT updates to avoid mixed-language shell UX.

### [plasmashellprivateplugin.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasmashellprivateplugin.po)
- **Purpose:** Localization for private shell plugin internals (calendar, widget explorer, timezone selector, session settings, battery names).
- **Important symbols/config:** Widget categories/filters, compatibility warnings for widget Plasma versions, install/download flows, calendar navigation controls, timezone selectors.
- **Dependencies/integration:** Mixed QML/C++/KConfig across private plugin modules.
- **Risks/study notes:** Very heterogeneous file with many UX domains; prioritize compatibility-warning clarity and widget-management actions.

### [plasmawindowed.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/plasmawindowed.po)
- **Purpose:** Localization for `plasmawindowed` host application.
- **Important symbols/config:** CLI options (debugger, force plugin, applet args), tray-survival behavior on window close, window close action string.
- **Dependencies/integration:** `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Risks/study notes:** Small file; verify technical phrasing around tray persistence and argument passing.

### [session-shortcuts-kded.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/session-shortcuts-kded.po)
- **Purpose:** Localization for KDED session-management shortcut actions.
- **Important symbols/config:** Actions for logout screen, log out/shutdown/reboot, and no-confirmation variants.
- **Dependencies/integration:** `main.cpp` in session-shortcuts daemon module.
- **Risks/study notes:** Likely semantic error: “Show Logout Screen” translated as lock-screen wording; important because it maps to global shortcuts users trigger blindly.

### [soliduiserver.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/sk/soliduiserver.po)
- **Purpose:** Localization for Solid UI password prompt (device/media access).
- **Important symbols/config:** Single key runtime prompt requiring password for `%1`.
- **Dependencies/integration:** `soliduiserver.cpp`; invoked during hardware/device access flows.
- **Risks/study notes:** Very old translation but minimal scope; ensure placeholder `%1` remains intact and context-neutral for many device types.

