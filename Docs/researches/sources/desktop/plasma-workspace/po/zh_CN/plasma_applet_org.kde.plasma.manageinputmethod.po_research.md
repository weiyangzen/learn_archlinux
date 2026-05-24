# Research: sources/desktop/plasma-workspace/po/zh_CN/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-013101-0f3e718c1423`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/zh_CN/libnotificationmanager.po`
- **Purpose:** Simplified Chinese translations for `libnotificationmanager` job/notification strings.
- **Important symbols/config:** `%1/%2/%3` placeholders, plural pairs (`msgid_plural`), and `msgctxt` for disambiguation.
- **Dependencies:** KDE i18n runtime (`ki18n`), notification/job models referenced by source locations (`job_p.cpp`, `notifications.cpp`).
- **Integration role:** Supplies UI text for progress notifications, unread-summary notifications, and action buttons.
- **Risks:** Placeholder order mistakes can break grammar; `nplurals=1` requires careful Chinese phrasing for plural-origin English strings.
- **Study notes:** Compare with `plasma_applet_org.kde.plasma.notifications.po` to keep job-status wording consistent.

### `sources/desktop/plasma-workspace/po/zh_CN/oom_notifier.po`
- **Purpose:** Translations for OOM-killer user notifications.
- **Important symbols/config:** Kernel-termination explanation strings and `Restart Application` action.
- **Dependencies:** OOM notifier module (`module.cpp`) and KDE notification plumbing.
- **Integration role:** User-facing messaging when low-memory kills apps/services.
- **Risks:** Header has `PO-Revision-Date: YEAR-MO-DA...` (likely untranslated freshness metadata).
- **Study notes:** Validate tone clarity since this is stress-path UX (data-loss-adjacent).

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Activity bar applet menu/tooltip text.
- **Important symbols/config:** Activity switch action (`Switch to activity %1`) and manager/configure actions.
- **Dependencies:** QML applet (`qml/main.qml`) and Plasma Activities subsystem.
- **Integration role:** Labels context-menu actions for activity navigation/configuration.
- **Risks:** `%1` must remain intact for activity name injection.
- **Study notes:** Keep terminology for “Activity” aligned with other Plasma activity-related catalogs.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Analog clock applet configuration and tooltip strings.
- **Important symbols/config:** `Appearance`, seconds hand toggle, timezone toggle, combined time/date tooltip.
- **Dependencies:** Analog clock QML config/main views.
- **Integration role:** Localizes applet settings UI and hover information.
- **Risks:** Tooltip sentence structure must preserve both `%1` and `%2` values.
- **Study notes:** Cross-check wording parity with digital clock options.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Global app menu applet translations.
- **Important symbols/config:** Search labels, single-button/full-menu toggles, multi-screen menu behavior.
- **Dependencies:** `appmenumodel.cpp` + QML config/delegate.
- **Integration role:** Localized menu discovery/configuration in panel applet.
- **Risks:** Menu phrasing affects discoverability of “single button” vs “full menu” modes.
- **Study notes:** Confirm UX consistency with other search fields (`Search…` ellipsis style).

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Compact calendar applet configuration strings.
- **Important symbols/config:** Calendar version mode, week numbers, compact icon content choice.
- **Dependencies:** Calendar applet QML config.
- **Integration role:** Controls calendar icon/info density in panel.
- **Risks:** Two similar “week number” settings (calendar vs compact icon) need distinct wording clarity.
- **Study notes:** Validate with digital clock calendar settings to avoid duplication confusion.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Camera activity indicator applet strings.
- **Important symbols/config:** Device-in-use status text, state enum labels (`Active/Idle/Error/...`), tooltip plurals.
- **Dependencies:** Camera indicator QML views and camera state backend.
- **Integration role:** Privacy/status surface for camera usage.
- **Risks:** Status labels are short; mistranslation can hide severity (“Error” vs benign states).
- **Study notes:** Check consistency with microphone/privacy indicators if present elsewhere.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Clipboard applet basic UI text.
- **Important symbols/config:** Empty-state text, clear history, settings action.
- **Dependencies:** Clipboard applet QML.
- **Integration role:** Localizes clipboard popover and quick actions.
- **Risks:** Minimal file; missing/incorrect strings are highly visible.
- **Study notes:** Keep “History” wording aligned with system tray warnings about clipboard behavior.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Removable device notifier action/error/status translations.
- **Important symbols/config:** Mount/eject/remove/repair actions; detailed authorization and busy-file errors; per-device status text.
- **Dependencies:** Device notifier C++ actions/messages + QML list/overview.
- **Integration role:** Core UX for removable media lifecycle and safety prompts.
- **Risks:** Safety-critical wording (“Don’t unplug yet”) and permission/error distinctions must be precise.
- **Study notes:** Good candidate for regression checks around pluralized app-list blocking unmount.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Large translation set for digital clock/calendar/timezone configuration.
- **Important symbols/config:** Time/date format modes, timezone switching, custom format docs link, calendar add-ons, tooltip offsets.
- **Dependencies:** Multiple QML config panes + plugin C++ (`timezonemodel`, clipboard menu helpers).
- **Integration role:** Localizes one of the most-used Plasma widgets with many settings surfaces.
- **Risks:** High placeholder density (`%1/%2`, plural offsets) and terminology drift across panes.
- **Study notes:** Verify consistency of “systemwide time zone” vs “displayed time zone” distinction.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Icon widget action/error strings.
- **Important symbols/config:** Filesystem operation failures, properties/open-folder actions.
- **Dependencies:** `iconapplet.cpp` and QML main action.
- **Integration role:** Desktop/panel icon applet contextual operations.
- **Risks:** Error messages include paths `%1/%2`; formatting must preserve quoted filenames.
- **Study notes:** Align “Properties”/“Open Containing Folder” with other components for consistency.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Lock/logout widget labels and descriptions for power/session actions.
- **Important symbols/config:** Data-driven action catalog from `data.js` (`Lock`, `Switch user`, `Shut down`, etc.).
- **Dependencies:** QML config and JS action metadata.
- **Integration role:** Provides quick power/session command launcher text.
- **Risks:** Action descriptions should remain distinct to reduce accidental wrong action.
- **Study notes:** Keep wording synchronized with `plasma_runner_sessions.po` and logout screen texts.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Virtual keyboard applet state/action strings.
- **Important symbols/config:** Configure action, availability/visibility modes, behavior toggles.
- **Dependencies:** QML main for input method management.
- **Integration role:** User control surface for on-screen keyboard behavior.
- **Risks:** Likely translation bug: `Virtual Keyboard: disabled` appears translated as “已启用” (semantic inversion).
- **Study notes:** Audit all state labels (`unavailable/disabled/visible`) for logical consistency.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Media controller applet playback UI text.
- **Important symbols/config:** Transport controls, playback rate labels, shuffle/repeat, tooltip interaction hints.
- **Dependencies:** QML views (`ExpandedRepresentation.qml`, `main.qml`) and MPRIS-like player integration.
- **Integration role:** Localized compact/expanded playback control in panel.
- **Risks:** Multi-line tooltip strings and context-specific verbs (play/pause) must stay accurate.
- **Study notes:** Confirm “Repeat Track” vs generic “Repeat” distinction in UI state toggles.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Main notifications widget translations (history, jobs, DND, quick actions).
- **Important symbols/config:** Time-ago/remaining short formats, job progress/speed metrics, DND durations, global shortcut OSD text.
- **Dependencies:** Many QML components + helper C++ (`filemenu.cpp`, `globalshortcuts.cpp`).
- **Integration role:** Central notification UX layer in Plasma shell.
- **Risks:** Very high string surface; short-label truncation and numeric placeholders are easy regression points.
- **Study notes:** Cross-validate job-related phrases with `libnotificationmanager.po` to avoid conflicting terminology.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** System monitor applet core labels/config headings.
- **Important symbols/config:** Appearance/details pages, sensor label pattern `%1: %2`, launch action.
- **Dependencies:** Applet QML package and System Monitor application linkage.
- **Integration role:** Lightweight panel widget bridging to full monitor app.
- **Risks:** Minimal but high-visibility labels; `%1` sensor naming must remain neutral.
- **Study notes:** Keep “Details/传感器详情” terminology consistent with full app translations.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** System tray configuration and popup UI translations.
- **Important symbols/config:** Per-entry visibility policies, icon size/spacing/direction, risk-warning explanatory text.
- **Dependencies:** Tray QML config and expanded representation.
- **Integration role:** Governs discoverability and behavior of many tray-hosted components.
- **Risks:** Long cautionary `kde-kuit` texts must preserve intent and legal-ish warning semantics.
- **Study notes:** Review accessibility labels like grid description and ensure concise but clear Chinese.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_containmentactions_applauncher.po`
- **Purpose:** Desktop containment action plugin (application launcher) strings.
- **Important symbols/config:** “Show applications by name” option and plugin config title.
- **Dependencies:** `config.ui` and `launch.cpp`.
- **Integration role:** Mouse/containment action mapping UI.
- **Risks:** Low volume; mislabeling can confuse plugin purpose.
- **Study notes:** Keep plugin naming pattern aligned with other containment action plugins.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_containmentactions_contextmenu.po`
- **Purpose:** Containment context-menu plugin strings.
- **Important symbols/config:** KRunner/terminal/lock/logout/display actions; pseudo-items (`[Separator]`, `[Other Actions]`).
- **Dependencies:** `menu.cpp`.
- **Integration role:** Right-click desktop menu composition.
- **Risks:** Bracketed pseudo-items are configuration constructs; translating too literally may obscure function.
- **Study notes:** Ensure action labels match same actions elsewhere (lock/logout/display settings).

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_containmentactions_switchwindow.po`
- **Purpose:** Window-switch containment action plugin translations.
- **Important symbols/config:** List/submenu/current-desktop display modes; “All Desktops”.
- **Dependencies:** `config.ui`, `switch.cpp`.
- **Integration role:** Context action for selecting windows across virtual desktops.
- **Risks:** Desktop-scope wording needs precision to avoid behavioral misunderstanding.
- **Study notes:** Compare with task switcher/global desktop terminology.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_interactiveconsole.po`
- **Purpose:** Plasma interactive scripting console UI text.
- **Important symbols/config:** Mode tabs (`Plasma`, `KWin`), load/save/open actions, runtime output.
- **Dependencies:** `interactiveconsole.cpp`.
- **Integration role:** Developer/admin tool surface for script execution.
- **Risks:** Error string with HTML (`<b>%1</b>`) must keep markup safe/intact.
- **Study notes:** Verify terminology difference between “Execute/Use/Load” to reduce ambiguity.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Look-and-feel package strings for logout/splash flows.
- **Important symbols/config:** Countdown plural forms, update+restart/shutdown actions, firmware/bootloader notices.
- **Dependencies:** QML in `contents/logout` and `contents/splash`.
- **Integration role:** Session-end critical path messaging and initial splash branding.
- **Risks:** Safety-impact text about other logged-in users and firmware boot behavior must be unambiguous.
- **Study notes:** Confirm plural/time phrasing smoothness for one-plural Chinese handling.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_runner_appstream.po`
- **Purpose:** KRunner AppStream runner (discover non-installed software) strings.
- **Important symbols/config:** Query description with `:q:` token; “Get %1…” action.
- **Dependencies:** `appstreamrunner.cpp`, KRunner plugin API, AppStream data.
- **Integration role:** Search-to-install bridge in launcher.
- **Risks:** `:q:` token semantics should stay recognizable in description translations.
- **Study notes:** Keep imperative “Get …” tone aligned with software-center integration.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_runner_baloosearch.po`
- **Purpose:** File search runner translations (Baloo-backed).
- **Important symbols/config:** Category labels (Audio/Images/Videos/etc.), open-containing-folder action.
- **Dependencies:** `baloosearchrunner.cpp`, Baloo indexer.
- **Integration role:** Global search for indexed local content.
- **Risks:** Category nouns should map to user expectations in search filters.
- **Study notes:** Translator metadata is populated here (unlike some other files), indicating maintained locale ownership.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_runner_bookmarksrunner.po`
- **Purpose:** Browser bookmarks runner strings.
- **Important symbols/config:** Query description, `bookmarks` keyword trigger/list action.
- **Dependencies:** `bookmarksrunner.cpp`, browser/KDE bookmark sources.
- **Integration role:** KRunner bookmark discovery.
- **Risks:** Trigger keyword collisions with localized terms can affect discoverability.
- **Study notes:** Distinguish “list all” command from fuzzy-match behavior in help text.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_runner_calculatorrunner.po`
- **Purpose:** Calculator runner translations.
- **Important symbols/config:** Math-symbol explanation, common-function hint, approximation label.
- **Dependencies:** `calculatorrunner.cpp`, expression parser.
- **Integration role:** Inline computation in launcher with copy action.
- **Risks:** Symbol list clarity (`+ - / * ! ^`) matters for user trust.
- **Study notes:** Ensure “Approximation” clearly indicates non-exact results.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_runner_kill.po`
- **Purpose:** Process termination runner and config UI strings.
- **Important symbols/config:** SIGTERM/SIGKILL actions, trigger word (`kill`), sorting options in config.
- **Dependencies:** `killrunner.cpp`, `killrunner_config.*`, process query/kill permissions.
- **Integration role:** Administrative runner for stopping apps.
- **Risks:** High-impact actions; labels must make signal severity clear.
- **Study notes:** Tooltip “not sure this will take effect” is awkward; worth linguistic review.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_runner_locations.po`
- **Purpose:** Location runner (files/URLs/email) strings.
- **Important symbols/config:** Query description and action variants (`Open`, `Launch with`, `Go to`, `Send email`).
- **Dependencies:** `locationrunner.cpp`, URL handlers/KIO.
- **Integration role:** Interprets typed paths/URIs into context actions.
- **Risks:** Action verb precision impacts safety (open vs execute).
- **Study notes:** Verify consistency with file manager wording for path actions.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_runner_placesrunner.po`
- **Purpose:** Places runner for file manager shortcuts.
- **Important symbols/config:** `places` keyword trigger, list-all behavior, match description.
- **Dependencies:** `placesrunner.cpp`, KDE Places model.
- **Integration role:** Quick navigation to bookmarked locations.
- **Risks:** Low-volume file; keyword translations affect command discoverability.
- **Study notes:** Keep “位置/Places” consistent with Dolphin sidebar terminology.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_runner_recentdocuments.po`
- **Purpose:** Recent-documents runner translations.
- **Important symbols/config:** Query description and open-containing-folder action.
- **Dependencies:** `recentdocuments.cpp`, recent-document history provider.
- **Integration role:** Fast reopen of recently used files.
- **Risks:** Privacy-sensitive feature; wording should not imply broader indexing than actual.
- **Study notes:** Check consistency with file search runner and clipboard history terminology.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_runner_services.po`
- **Purpose:** Application/services runner text.
- **Important symbols/config:** Jump-list display format `%1 - %2`, app name/description match description.
- **Dependencies:** `servicerunner.cpp`, desktop service metadata.
- **Integration role:** Main app-launch matching in KRunner.
- **Risks:** Separator format can affect readability when app/action names already contain punctuation.
- **Study notes:** Confirm search description grammar in Chinese is natural and concise.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_runner_sessions.po`
- **Purpose:** Session-control runner keywords and actions.
- **Important symbols/config:** Multilingual keyword lists (English, Chinese, pinyin), logout/shutdown/restart/lock/save/switch actions.
- **Dependencies:** `sessionrunner.cpp`, session manager permissions.
- **Integration role:** Command-style power/session control from KRunner.
- **Risks:** High-impact commands; keyword breadth can trigger accidental matches.
- **Study notes:** Strong example of locale-specific trigger expansion strategy.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_runner_shell.po`
- **Purpose:** Shell command runner strings.
- **Important symbols/config:** “Run in Terminal Window”, command-match description, `Run %1`.
- **Dependencies:** `shellrunner.cpp`, shell execution subsystem.
- **Integration role:** Bridges launcher input to shell execution.
- **Risks:** Security-sensitive path; precise phrasing should indicate command execution, not file opening.
- **Study notes:** Keep terminology aligned with terminal launcher UI elsewhere.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_runner_webshortcuts.po`
- **Purpose:** Web shortcut runner translations.
- **Important symbols/config:** `Search %1 for %2`, provider-query description, private/incognito window actions.
- **Dependencies:** `webshortcutrunner.cpp`, web-shortcuts provider config.
- **Integration role:** Search-engine shortcut execution from KRunner.
- **Risks:** “Private” vs “Incognito” wording differs by browser; both strings must stay distinct.
- **Study notes:** Validate that DuckDuckGo bang syntax explanation remains understandable to non-technical users.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Solid-color wallpaper plugin config labels.
- **Important symbols/config:** Color selector label/title.
- **Dependencies:** Wallpaper plugin QML config.
- **Integration role:** Minimal localization for color wallpaper settings.
- **Risks:** Low complexity; still high visibility in personalization flow.
- **Study notes:** Keep exact wording same as color chooser used in image wallpaper fallback.

### `sources/desktop/plasma-workspace/po/zh_CN/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Image/slideshow/dynamic wallpaper plugin + CLI helper translations.
- **Important symbols/config:** Fill modes, dynamic switching modes, slideshow order/interval, file/folder management actions, CLI error/success messages.
- **Dependencies:** Multiple QML packages, `plasma-apply-wallpaperimage.cpp`, backend plugin, file item action plugin.
- **Integration role:** Full wallpaper management UX (desktop and lockscreen paths).
- **Risks:** High complexity; many placeholders and error paths, including filename quoting edge-case warning.
- **Study notes:** Good source to map wallpaper architecture: UI package + backend + command-line + file-manager action plugin.

### `sources/desktop/plasma-workspace/po/zh_CN/plasmashell.po`
- **Purpose:** Core Plasma shell strings (startup, OSD, panel/desktop actions, crash/errors).
- **Important symbols/config:** Version banner variants, edit mode toggles, shell CLI options, OSD status texts, panel warnings, global actions.
- **Dependencies:** Core shell C++ (`main.cpp`, `desktopview.cpp`, `shellcorona.cpp`, `osd.cpp`, etc.).
- **Integration role:** Primary localization surface for shell-wide behavior and diagnostics.
- **Risks:** Very broad blast radius; mismatches can degrade both normal UX and failure troubleshooting.
- **Study notes:** Some hardcoded version examples (`6.0 Beta`) coexist with generic `%1` patterns; useful for release-phase messaging study.

### `sources/desktop/plasma-workspace/po/zh_CN/plasmashellprivateplugin.po`
- **Purpose:** Internal/shared plugin strings used by calendar, widget explorer, sessions, timezone selector, battery naming, etc.
- **Important symbols/config:** Widget compatibility warnings, category taxonomy, timezone selector labels, screen lock setting metadata.
- **Dependencies:** Mixed C++/QML modules under `shellprivate`, calendar helpers, session config schemas.
- **Integration role:** Reusable text layer for multiple shell-private components.
- **Risks:** Terminology inconsistency here propagates into many downstream UIs.
- **Study notes:** Useful “cross-cutting” file for understanding private plugin responsibilities and feature boundaries.

### `sources/desktop/plasma-workspace/po/zh_CN/plasmawindowed.po`
- **Purpose:** Translations for `plasmawindowed` host app (running plasmoids in standalone windows).
- **Important symbols/config:** CLI options, keep-alive notification-area mode, applet argument text, close-window label.
- **Dependencies:** `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Integration role:** Developer/user utility for launching widgets outside panel/desktop containment.
- **Risks:** CLI/help text must remain precise for automation use.
- **Study notes:** Pairs conceptually with `plasmashell.po` shell-option strings.

### `sources/desktop/plasma-workspace/po/zh_CN/session-shortcuts-kded.po`
- **Purpose:** Session-management global shortcut action names.
- **Important symbols/config:** Logout/shutdown/reboot with and without confirmation, logout-screen action.
- **Dependencies:** KDED module `main.cpp` for session shortcuts.
- **Integration role:** Labels shown in shortcut settings and action dispatch.
- **Risks:** “Without confirmation” actions are high-risk; wording must clearly convey bypass.
- **Study notes:** Keep parity with session runner and logout-screen command labels.

### `sources/desktop/plasma-workspace/po/zh_CN/soliduiserver.po`
- **Purpose:** Single prompt string for Solid UI server password-protected device access.
- **Important symbols/config:** `%1` device identifier interpolation.
- **Dependencies:** `soliduiserver.cpp`, Solid hardware abstraction and auth flow.
- **Integration role:** Authentication prompt for protected storage/media access.
- **Risks:** Security prompt clarity is critical; ambiguous wording can cause phishing-like confusion.
- **Study notes:** Even one-string files need strict placeholder and quote-style correctness due trust-sensitive context.

