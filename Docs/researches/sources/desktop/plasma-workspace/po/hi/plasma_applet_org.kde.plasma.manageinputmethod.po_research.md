# Research: sources/desktop/plasma-workspace/po/hi/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012822-5957772a055d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/hi/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Hindi localization for Digital Clock plasmoid UI (calendar, timezone switching, appearance/date formats, tooltip text, clipboard formats).
- **Important symbols/config:** `msgctxt` is heavily used for disambiguation (`@action:button`, `@label:listbox`, `@info:tooltip`); plural forms used for hour offsets.
- **Dependencies:** Source strings come from QML (`CalendarView.qml`, `config*.qml`, `Tooltip.qml`) and C++ plugin files (`clipboardmenu.cpp`, `timezonemodel.cpp`).
- **Integration role:** Drives all user-visible clock/calendar/timezone strings in Plasma panel/popup.
- **Risks:** Many entries are `fuzzy` or empty `msgstr`; old translated/obsolete (`#~`) timezone corpus is huge and potentially stale; inconsistent translations for similar timezone phrases.
- **Study notes:** Prioritize untranslated safety-critical guidance (timezone unset warnings), then fuzzy UI labels affecting settings discoverability.

### `sources/desktop/plasma-workspace/po/hi/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Hindi strings for Icon plasmoid actions/errors.
- **Important symbols/config:** Error paths in `iconapplet.cpp` (`failed to create/copy`), context-menu actions (`Open Containing Folder`, `Properties`).
- **Dependencies:** `iconapplet.cpp`, `qml/main.qml`.
- **Integration role:** Localized diagnostics and file actions for desktop/file icon widgets.
- **Risks:** Old PO revision (2021) vs newer POT implies missing newer strings.
- **Study notes:** Check for untranslated runtime error messages first; they are user-facing and support-relevant.

### `sources/desktop/plasma-workspace/po/hi/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Hindi localization for lock/logout applet action list.
- **Important symbols/config:** Action catalog in `data.js` (lock, switch user, shutdown, restart, logout, sleep, hibernate); `ConfigGeneral.qml` includes availability state.
- **Dependencies:** QML config and JS action metadata.
- **Integration role:** Powers leave-session quick actions in panel/menus.
- **Risks:** Several fuzzy and empty translations (`Unavailable`, `Log out`), mixed terminology (“Shut down” variants) may reduce consistency with other session modules.
- **Study notes:** Align wording with `plasma_runner_sessions.po` and look-and-feel logout strings to avoid command ambiguity.

### `sources/desktop/plasma-workspace/po/hi/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Hindi strings for virtual keyboard/input method management applet.
- **Important symbols/config:** State texts (unavailable/disabled/visible/show policies), KCM launcher string.
- **Dependencies:** `qml/main.qml`, system virtual keyboard backend state.
- **Integration role:** User controls for on-screen keyboard behavior.
- **Risks:** 2021 PO vs 2026 POT; newer toggles likely partially untranslated/fuzzy.
- **Study notes:** Verify phrasing for policy options (“non-mouse input”, “all input devices”) since they encode behavior differences.

### `sources/desktop/plasma-workspace/po/hi/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Hindi localization for media controller plasmoid (compact + expanded views).
- **Important symbols/config:** Playback controls, tooltip interaction hints, shuffle/repeat, playback-rate menu labels.
- **Dependencies:** `main.qml`, `ExpandedRepresentation.qml`, `AlbumArtStackView.qml`.
- **Integration role:** MPRIS control surface text in panel/tooltip.
- **Risks:** Several empty/fuzzy entries for newer features (playback rate, tooltip variants), risking mixed-language UX.
- **Study notes:** Validate context-dependent tooltip multiline strings; they carry usage hints (middle-click, scroll volume).

### `sources/desktop/plasma-workspace/po/hi/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Hindi localization for notifications/history/jobs UI.
- **Important symbols/config:** Rich `msgctxt` usage for short time labels, job progress, DND presets, global shortcut OSD labels.
- **Dependencies:** Multiple QML components (`JobItem`, `FullRepresentation`, `HeadingButtons`, etc.) and C++ helpers (`filemenu.cpp`, `globalshortcuts.cpp`).
- **Integration role:** Central notification center UX, file transfer jobs, and DND state communication.
- **Risks:** Language-team metadata mismatch (`Language: hi` but Sanskrit team name), plus fuzzy/new strings in critical actions (“clear history”, active/fullscreen status) can confuse users.
- **Study notes:** High-priority audit target because it combines many interaction states and accessibility/tooltips.

### `sources/desktop/plasma-workspace/po/hi/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Hindi strings for System Monitor applet shell/config.
- **Important symbols/config:** Config tabs (`Appearance`, `%1 Details`, `Sensors Details`) and launch action.
- **Dependencies:** `package/contents/config/*.qml`, `package/contents/ui/main.qml`.
- **Integration role:** Minimal localization layer for opening/labeling monitor widget.
- **Risks:** Some entries empty (`%1: %2` formatted sensor line), old revision date.
- **Study notes:** Confirm placeholder ordering and punctuation for sensor readouts.

### `sources/desktop/plasma-workspace/po/hi/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Hindi localization for system tray UI/configuration.
- **Important symbols/config:** Visibility modes, icon size/spacing/direction controls, risk-warning help texts, expander labels.
- **Dependencies:** `qml/ConfigGeneral.qml`, `ExpandedRepresentation.qml`, tray item QMLs.
- **Integration role:** Governs discoverability and behavior of tray entries and hidden icons.
- **Risks:** Many new safety/usagetip strings are untranslated; disabling warnings (clipboard/notifications) may appear in English.
- **Study notes:** This file has policy-heavy text; translation quality directly impacts user safety decisions.

### `sources/desktop/plasma-workspace/po/hi/plasma_containmentactions_applauncher.po`
- **Purpose:** Hindi localization for desktop containment action plugin that opens app launcher.
- **Important symbols/config:** Config checkbox for sorting by app name; plugin configure title.
- **Dependencies:** `config.ui`, `launch.cpp`.
- **Integration role:** Mouse/desktop action binding labels.
- **Risks:** Small file but old; likely drift if options expanded upstream.
- **Study notes:** Straightforward maintenance target; keep terminology aligned with launcher modules.

### `sources/desktop/plasma-workspace/po/hi/plasma_containmentactions_contextmenu.po`
- **Purpose:** Hindi localization for containment context menu actions.
- **Important symbols/config:** Actions include KRunner, terminal, lock, logout screen, display config; section markers (`[Separator]`, `[Other Actions]`).
- **Dependencies:** `menu.cpp`.
- **Integration role:** Right-click desktop/panel contextual action menu labeling.
- **Risks:** Some newer entries empty/fuzzy (`Open Terminal`, `Display Configuration`).
- **Study notes:** Verify capitalization/style consistency with global action names elsewhere.

### `sources/desktop/plasma-workspace/po/hi/plasma_containmentactions_switchwindow.po`
- **Purpose:** Hindi strings for “switch window” containment action.
- **Important symbols/config:** UI mode radio choices (all windows/submenu per desktop/current desktop), menu labels (`Windows`, `All Desktops`).
- **Dependencies:** `config.ui`, `switch.cpp`.
- **Integration role:** Provides alternate window-switching menu behavior for mouse actions.
- **Risks:** Minimal, but outdated translation style/punctuation may remain.
- **Study notes:** Ensure option wording clearly distinguishes scope (all vs current desktop).

### `sources/desktop/plasma-workspace/po/hi/plasma_interactiveconsole.po`
- **Purpose:** Hindi localization for Plasma interactive scripting console.
- **Important symbols/config:** Toolbar modes (`Plasma`, `KWin`), file operations (`Load`, `Save Script File`), runtime/output messages.
- **Dependencies:** `interactiveconsole.cpp`.
- **Integration role:** Developer/debugging tool UI in Plasma workspace.
- **Risks:** Most strings currently untranslated; tool is likely mostly English in hi locale.
- **Study notes:** Technical audience file, but untranslated errors (`Unable to load script`) still hurt usability.

### `sources/desktop/plasma-workspace/po/hi/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Hindi strings for logout/shutdown/restart/sleep dialog and splash snippets in look-and-feel package.
- **Important symbols/config:** Countdown plurals, firmware/boot-loader notices, update-and-restart/shutdown actions, accelerator-marked buttons (`&Restart` etc.).
- **Dependencies:** `contents/logout/Logout.qml`, `contents/splash/Splash.qml`.
- **Integration role:** Session-end UX text during critical system actions.
- **Risks:** Empty translations for update-related countdown/button labels; fuzzy entries around firmware wording.
- **Study notes:** High-impact localization; action labels must be precise and consistent with session runner and shortcuts modules.

### `sources/desktop/plasma-workspace/po/hi/plasma_runner_appstream.po`
- **Purpose:** Hindi localization for AppStream KRunner plugin (discover non-installed apps/components).
- **Important symbols/config:** Query help sentence and action label `Get %1…`.
- **Dependencies:** `appstreamrunner.cpp`.
- **Integration role:** Search result messaging for software discovery.
- **Risks:** Metadata team mismatch (Sanskrit label), potential quality drift.
- **Study notes:** Small file; prioritize correctness of the descriptive help sentence.

### `sources/desktop/plasma-workspace/po/hi/plasma_runner_baloosearch.po`
- **Purpose:** Hindi strings for Baloo-backed file search runner.
- **Important symbols/config:** Category labels (`Audio`, `Images`, etc.), “Open Containing Folder”, runner name.
- **Dependencies:** `baloosearchrunner.cpp`.
- **Integration role:** KRunner file content/type search categorization.
- **Risks:** Translator placeholder fields still default (`Your names/emails`), several core nouns untranslated/fuzzy.
- **Study notes:** Check plural-noun guidance contexts; category words should be consistently localized across file managers.

### `sources/desktop/plasma-workspace/po/hi/plasma_runner_bookmarksrunner.po`
- **Purpose:** Hindi localization for bookmark search runner.
- **Important symbols/config:** Query description and list-all keyword (`bookmarks`).
- **Dependencies:** `bookmarksrunner.cpp`.
- **Integration role:** KRunner integration with browser/Konqueror bookmarks.
- **Risks:** Older translation; minor typo in “वेव ब्रॉउजर”.
- **Study notes:** Preserve trigger keyword behavior while improving natural Hindi phrasing in descriptions.

### `sources/desktop/plasma-workspace/po/hi/plasma_runner_calculatorrunner.po`
- **Purpose:** Hindi strings for calculator runner.
- **Important symbols/config:** Clipboard action, parser capability description, approximation marker.
- **Dependencies:** `calculatorrunner.cpp`.
- **Integration role:** Inline calculation + result actions in KRunner.
- **Risks:** “Enter a common math function” untranslated; long description has punctuation/spacing artifacts.
- **Study notes:** Technical clarity matters for accepted symbol list and user expectations.

### `sources/desktop/plasma-workspace/po/hi/plasma_runner_kill.po`
- **Purpose:** Hindi localization for process-termination runner.
- **Important symbols/config:** SIGTERM/SIGKILL actions, trigger word config, sorting options, process details.
- **Dependencies:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`.
- **Integration role:** KRunner admin-like process control path.
- **Risks:** Sensitive action area; wording must clearly differentiate soft vs force kill.
- **Study notes:** Validate safety and consistency of imperative verbs (“Terminate”, “kill”) in Hindi.

### `sources/desktop/plasma-workspace/po/hi/plasma_runner_locations.po`
- **Purpose:** Hindi strings for location/path/email runner.
- **Important symbols/config:** Descriptive matcher text; actions `Open`, `Launch with`, `Go to`, `Send email`.
- **Dependencies:** `locationrunner.cpp`.
- **Integration role:** KRunner handling of local/network/URL/mail targets.
- **Risks:** Minor grammar issues; otherwise low complexity.
- **Study notes:** Ensure prepositions in action labels stay natural (`%1 पर ईमेल भेजें`, etc.).

### `sources/desktop/plasma-workspace/po/hi/plasma_runner_placesrunner.po`
- **Purpose:** Hindi localization for “Places” runner.
- **Important symbols/config:** Trigger keyword `places`, list/match descriptions.
- **Dependencies:** `placesrunner.cpp`.
- **Integration role:** KRunner access to file manager places entries.
- **Risks:** Very small file; low risk except stale phrasing.
- **Study notes:** Keep keyword behavior intact; improve wording only if it does not affect command recognition docs.

### `sources/desktop/plasma-workspace/po/hi/plasma_runner_recentdocuments.po`
- **Purpose:** Hindi strings for recent documents runner.
- **Important symbols/config:** Description with `:q:` matching; `Open Containing Folder` action.
- **Dependencies:** `recentdocuments.cpp`.
- **Integration role:** KRunner quick access to recently used files.
- **Risks:** Low; mostly stable.
- **Study notes:** Check grammar and consistency with other “containing folder” translations.

### `sources/desktop/plasma-workspace/po/hi/plasma_runner_services.po`
- **Purpose:** Hindi localization for application/service runner.
- **Important symbols/config:** Jump-list formatted result `%1 - %2`; description of name/description match.
- **Dependencies:** `servicerunner.cpp`.
- **Integration role:** Primary KRunner app launcher search text.
- **Risks:** Aging translation; must preserve placeholder ordering.
- **Study notes:** Review hyphenated jump-list format readability in Hindi locale.

### `sources/desktop/plasma-workspace/po/hi/plasma_runner_sessions.po`
- **Purpose:** Hindi strings for session-control runner (logout/restart/shutdown/lock/save/switch user).
- **Important symbols/config:** Command keyword lists split by semicolons; action labels and descriptions.
- **Dependencies:** `sessionrunner.cpp`.
- **Integration role:** KRunner command interface for session management.
- **Risks:** Fuzzy/new wording around switch-user semantics and expanded shutdown keywords; mistranslation can trigger wrong mental model.
- **Study notes:** Keyword lists are functional metadata; translation must keep separators/trigger intent intact.

### `sources/desktop/plasma-workspace/po/hi/plasma_runner_shell.po`
- **Purpose:** Hindi localization for shell command runner.
- **Important symbols/config:** “Run in Terminal Window”, matcher description, `Run %1`.
- **Dependencies:** `shellrunner.cpp`.
- **Integration role:** KRunner command execution UX text.
- **Risks:** Old file; mostly stable, low risk.
- **Study notes:** Ensure verb choice for “Run” matches other runner files for consistency.

### `sources/desktop/plasma-workspace/po/hi/plasma_runner_webshortcuts.po`
- **Purpose:** Hindi localization for web shortcut runner and DuckDuckGo bang mode.
- **Important symbols/config:** `Search %1 for %2`, private/incognito window actions, provider-specific description.
- **Dependencies:** `webshortcutrunner.cpp`.
- **Integration role:** KRunner web-search dispatch text.
- **Risks:** Needs consistency for “private” vs “incognito”; both appear as alternatives.
- **Study notes:** Check spacing/order in `%2 के लिए %1 में ढूंढें` for naturalness and placeholder safety.

### `sources/desktop/plasma-workspace/po/hi/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Hindi strings for solid-color wallpaper config.
- **Important symbols/config:** Color label and color picker dialog title.
- **Dependencies:** `contents/ui/config.qml`.
- **Integration role:** Wallpaper plugin configuration UI.
- **Risks:** Minimal.
- **Study notes:** Keep punctuation/casing aligned with image wallpaper plugin labels.

### `sources/desktop/plasma-workspace/po/hi/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large Hindi localization for image/slideshow wallpaper plugin and CLI helper.
- **Important symbols/config:** Positioning modes, dynamic wallpaper switching modes, slideshow ordering/timing, add/select actions, CLI errors (`plasma-apply-wallpaperimage.cpp`), file item context actions.
- **Dependencies:** Multiple QML components plus C++ backend/tools (`imagebackend.cpp`, `plasma-apply-wallpaperimage.cpp`, action plugin).
- **Integration role:** Core desktop wallpaper UX and command-line wallpaper setter messaging.
- **Risks:** Mix of fuzzy/new untranslated strings (especially new dynamic wallpaper and action-button context labels), plus sensitive CLI error messages requiring precision.
- **Study notes:** High-value file; verify placeholders, accelerator-free action labels, and consistency between GUI/CLI terminology.

### `sources/desktop/plasma-workspace/po/hi/plasmashell.po`
- **Purpose:** Hindi localization for Plasma shell core UI, OSD messages, startup errors, panel/desktop actions, and command-line options.
- **Important symbols/config:** Version/banner strings, edit mode toggles, OSD state labels (audio/wifi/bluetooth/power profiles), crash/OpenGL fallback errors, shell actions.
- **Dependencies:** C++ shell sources (`desktopview.cpp`, `shellcorona.cpp`, `main.cpp`, `osd.cpp`, etc.) and QML (`OsdItem.qml`).
- **Integration role:** Central shell-level user messaging across session lifecycle.
- **Risks:** PO revision (2023) lags POT (2026); preview-banner and power-profile strings partly untranslated/fuzzy; hardcoded older version strings (6.0 alpha/beta labels) coexist with generic `%1` paths.
- **Study notes:** Treat as top-priority for locale quality due to breadth and frequency of exposure.

### `sources/desktop/plasma-workspace/po/hi/plasmashellprivateplugin.po`
- **Purpose:** Hindi localization for private shell plugin internals (calendar delegates, widget explorer categories, timezone selector, battery/session models).
- **Important symbols/config:** Many category names and helper UI labels; compatibility warning strings for plasmoids; timezone selector labels and map warnings.
- **Dependencies:** Mixed C++ and QML components under shell private plugin.
- **Integration role:** Supports widget explorer, calendar internals, timezone picker, and session-related helper UIs.
- **Risks:** Large number of untranslated entries; high chance of mixed-language experience in widget explorer and timezone dialogs.
- **Study notes:** Prioritize user navigation labels (categories, selectors, buttons) before deeper technical warnings.

### `sources/desktop/plasma-workspace/po/hi/plasmawindowed.po`
- **Purpose:** Hindi strings for `plasmawindowed` executable/app wrapper.
- **Important symbols/config:** App name, command-line option descriptions, close action text.
- **Dependencies:** `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Integration role:** Localized CLI/help text and minimal runtime labels for running a plasmoid in a window.
- **Risks:** Mostly untranslated currently.
- **Study notes:** Small maintenance surface; easy win for localization completeness.

### `sources/desktop/plasma-workspace/po/hi/session-shortcuts-kded.po`
- **Purpose:** Hindi strings for KDED session management global shortcuts/actions.
- **Important symbols/config:** Actions for logout/shutdown/reboot with and without confirmation; “Show Logout Screen”.
- **Dependencies:** `main.cpp` of `session-shortcuts-kded`.
- **Integration role:** Keyboard shortcut labels shown in shortcut settings and action registries.
- **Risks:** Untranslated action names reduce discoverability in localized shortcut UIs.
- **Study notes:** Align exact wording with `plasma_runner_sessions.po` and logout dialog labels.

### `sources/desktop/plasma-workspace/po/hi/soliduiserver.po`
- **Purpose:** Hindi localization for Solid UI server prompts (device/password access).
- **Important symbols/config:** Password-required message for device `%1`.
- **Dependencies:** `soliduiserver.cpp`.
- **Integration role:** Device access authentication prompts.
- **Risks:** Very old translation (2007); may not reflect modern terminology/style.
- **Study notes:** Legacy but security-relevant prompt; keep phrasing clear and unambiguous.

