# Research: sources/desktop/plasma-workspace/po/ro/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012972-288a03ce3e3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Romanian localization for the Digital Clock applet (clock, calendar, tooltip, timezone switching, appearance/calendar/timezone config pages).
- **Important symbols/config:** Rich `msgctxt` use (`@action:button`, `@label:listbox`, tooltip contexts), Romanian `Plural-Forms` with 3 forms, many time/date-format strings (including Qt format-doc link), and timezone-offset phrases in `main.qml`.
- **Dependencies:** Bound to QML/C++ sources referenced in comments (`CalendarView.qml`, `config*.qml`, `plugin/timezonemodel.cpp`, etc.); relies on KDE i18n extraction and runtime lookup.
- **Integration role:** Supplies end-user UI copy for core time/calendar UX in Plasma panel/popup/settings.
- **Risks:** Very large obsolete (`#~`) tail suggests heavy churn; stale or fuzzy old entries can hide translation drift if maintainers rely on history; punctuation/ellipsis consistency matters for UI parity.
- **Study notes:** Good file to study context discipline in KDE localization (same English token translated differently by role).

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Localization for the “Icon” applet (desktop-file copy/setup errors, properties menu).
- **Important symbols/config:** Error strings with `%1/%2` paths; action strings like “Open Containing Folder” and “Properties”.
- **Dependencies:** `iconapplet.cpp`, `qml/main.qml`; file operations in backend are reflected by user-facing failure messages.
- **Integration role:** Provides diagnostics and context-menu text for icon widget lifecycle.
- **Risks:** `PO-Revision-Date` (2020) is far older than `POT-Creation-Date` (2025), so untranslated/new strings are likely in broader catalog lifecycle.
- **Study notes:** Useful for tracing how backend filesystem errors are surfaced via i18n.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for lock/logout applet actions (lock, switch user, shutdown/restart/logout/sleep/hibernate).
- **Important symbols/config:** Action definitions come from `data.js`; includes tooltips and “Unavailable” state in config UI.
- **Dependencies:** `config.qml`, `ConfigGeneral.qml`, `data.js`; session/power management backend capabilities gate availability.
- **Integration role:** User-facing action labels for session exit/power workflows from panel widget.
- **Risks:** Obsolete entries show naming evolution (“Leave”, older button variants); action wording must stay aligned with actual behavior and policy prompts.
- **Study notes:** Good file for mapping semantic distinctions between similar session actions.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Localization for virtual keyboard/input-method management applet.
- **Important symbols/config:** Distinct states (“unavailable”, “disabled”, “visible”, policy-based show modes); settings launcher string.
- **Dependencies:** `qml/main.qml`; depends on input method framework and virtual keyboard availability.
- **Integration role:** Drives status text and toggles in tray/panel control for on-screen keyboard behavior.
- **Risks:** Subtle phrasing around input-device policy can confuse if backend logic changes.
- **Study notes:** Compact, state-machine-like string set; useful for testing status-label completeness.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Localization for media controller applet (compact + expanded player controls).
- **Important symbols/config:** Playback controls, repeat/shuffle, playback rate strings, context-rich tooltips with artist/app placeholders.
- **Dependencies:** `AlbumArtStackView.qml`, `ExpandedRepresentation.qml`, `main.qml`; MPRIS/player backend state feeds placeholders.
- **Integration role:** Presents media session metadata and control actions in panel/tray.
- **Risks:** Placeholder order/line breaks in multi-line tooltips must stay exact; incorrect nuance around paused/playing can mislead.
- **Study notes:** Strong example of contextual translation for dynamic UI text.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Localization for notifications/history/jobs applet and related file-job UI.
- **Important symbols/config:** Extensive pluralized counters, DND presets (“Until Monday”, timed durations), job progress/speed labels, global shortcut OSD texts.
- **Dependencies:** Numerous QML components and C++ helpers (`filemenu.cpp`, `globalshortcuts.cpp`, `fileinfo.cpp`).
- **Integration role:** Core language layer for notification center, actionable popups, and transfer-job views.
- **Risks:** High churn domain; short OSD strings must stay terse; plural/percentage consistency is critical in progress and timers.
- **Study notes:** Prime file for validating translator handling of dense operational UI and accessibility labels.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Localization for System Monitor applet shell and config labels.
- **Important symbols/config:** Minimal set: appearance/details tabs, sensor detail labels, open action.
- **Dependencies:** `package/contents/config/*.qml`, `package/contents/ui/main.qml`.
- **Integration role:** Supplies visible labels for embedding/launching system monitor data views.
- **Risks:** Old revision date vs newer POT suggests possible lag.
- **Study notes:** Small catalog; useful sanity check for extraction plumbing.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Localization for System Tray config and expanded view behavior.
- **Important symbols/config:** Visibility modes (“Show when relevant/Always/Popup/Never”), category labels, icon size/spacing/direction options, cautionary risk text for disabling entries.
- **Dependencies:** `qml/ConfigGeneral.qml`, `ExpandedRepresentation.qml`, tray item QML.
- **Integration role:** Governs configuration UX language for one of Plasma’s highest-traffic components.
- **Risks:** Warning texts are policy-critical; mistranslation can cause user misconfiguration (clipboard/notifications disable risks).
- **Study notes:** Good sample of long-form i18n advisory copy in KUIT markup.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_containmentactions_applauncher.po`
- **Purpose:** Localization for containment action plugin that triggers app launcher behavior.
- **Important symbols/config:** Single config toggle (“Show applications by name”) plus plugin-config title.
- **Dependencies:** `config.ui`, `launch.cpp`.
- **Integration role:** Small but direct impact on right-click/containment action behavior.
- **Risks:** Sparse catalog means missed updates are easy to overlook.
- **Study notes:** Useful for tracing legacy QtWidgets `.ui` i18n in otherwise QML-heavy codebase.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for desktop/context-menu containment actions.
- **Important symbols/config:** Actions for KRunner, terminal, lock/logout, display config, separators/wallpaper action placeholders.
- **Dependencies:** `menu.cpp`.
- **Integration role:** Defines menu text for desktop right-click and related contextual actions.
- **Risks:** Action labels must map precisely to security-sensitive operations (lock/logout).
- **Study notes:** Shows plugin-scoped context keys (`plasma_containmentactions_contextmenu`) for disambiguation.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for window-switch containment action plugin.
- **Important symbols/config:** Config radio options for window listing scope (all desktops/submenus/current desktop), “All Desktops” menu labels.
- **Dependencies:** `config.ui`, `switch.cpp`.
- **Integration role:** Language for alternate window-selection UI from containment actions.
- **Risks:** Old translation revision (2020) vs newer POT; config semantics may drift.
- **Study notes:** Good for examining workspace/desktop terminology consistency.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_interactiveconsole.po`
- **Purpose:** Localization for Plasma interactive scripting console.
- **Important symbols/config:** Mode switches (Plasma/KWin), editor/output/load/save/execute labels, runtime reporting.
- **Dependencies:** `interactiveconsole.cpp`.
- **Integration role:** Developer-facing tooling text for script prototyping/debugging inside Plasma.
- **Risks:** Developer tools need precise wording to avoid operator mistakes (load vs use vs execute).
- **Study notes:** Helpful for understanding Plasma’s embedded scripting UX vocabulary.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Localization for logout/shutdown/restart screen and splash branding text.
- **Important symbols/config:** Countdown plural strings, “install updates and …” variants, firmware/bootloader warnings, action buttons (`Now` variants), splash tagline.
- **Dependencies:** `contents/logout/Logout.qml`, `contents/splash/Splash.qml`.
- **Integration role:** Critical session-transition UI copy seen during system exit flows.
- **Risks:** Some Romanian strings appear grammatically awkward in shutdown-update countdown line; high-visibility path where translation quality directly affects trust.
- **Study notes:** Key file for QA of plural logic and imperative-button consistency.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_runner_appstream.po`
- **Purpose:** Localization for KRunner AppStream runner (discover non-installed apps/components).
- **Important symbols/config:** Query description and action text “Get %1…”.
- **Dependencies:** `appstreamrunner.cpp`; ties into software center/AppStream metadata.
- **Integration role:** Extends KRunner results beyond installed apps.
- **Risks:** Outdated revision date can hide new capability strings.
- **Study notes:** Minimal catalog, easy to regression-test end-to-end in KRunner.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_runner_baloosearch.po`
- **Purpose:** Localization for KRunner file/content search via Baloo.
- **Important symbols/config:** Category labels (Audio/Images/Documents/etc.), “Open Containing Folder”, runner display name.
- **Dependencies:** `baloosearchrunner.cpp`; depends on Baloo indexing availability.
- **Integration role:** Primary local-file discovery path in KRunner.
- **Risks:** Category labels should match file-manager terminology; wrong mapping harms discoverability.
- **Study notes:** Good anchor for comparing semantic overlap with Places/RecentDocuments runners.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for browser bookmarks runner.
- **Important symbols/config:** Query help text and keyword trigger `bookmarks`.
- **Dependencies:** `bookmarksrunner.cpp`; depends on bookmark providers/backends.
- **Integration role:** Enables bookmark lookup/listing via KRunner.
- **Risks:** Very old translation revision (2009) indicates likely staleness.
- **Study notes:** Legacy runner; useful for checking long-term compatibility of runner keywords.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_runner_calculatorrunner.po`
- **Purpose:** Localization for calculator runner.
- **Important symbols/config:** Query syntax description, clipboard action, approximation marker.
- **Dependencies:** `calculatorrunner.cpp`; relies on expression parser/evaluator backend.
- **Integration role:** Fast math and quick-copy path in launcher/search UX.
- **Risks:** Math-symbol explanation must remain exact; mistranslation could imply unsupported syntax.
- **Study notes:** Compact but functionally important for onboarding users to expression entry.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_runner_kill.po`
- **Purpose:** Localization for KRunner process-termination runner and its config UI.
- **Important symbols/config:** SIGTERM/SIGKILL actions, trigger word (`kill`), sorting options (`CPU usage`, inverted, none), config labels/tooltips.
- **Dependencies:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`.
- **Integration role:** Administrative/process-control command path in KRunner.
- **Risks:** Security/operational sensitivity; ambiguous wording can cause unintended termination.
- **Study notes:** Good candidate for audit of imperative phrasing and warning affordances.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_runner_locations.po`
- **Purpose:** Localization for runner matching file paths, network locations, URLs, and email addresses.
- **Important symbols/config:** Action verbs (“Open”, “Launch with”, “Go to”, “Send email to”).
- **Dependencies:** `locationrunner.cpp`; integrates with URL handling and app association.
- **Integration role:** General-purpose locator/navigation runner.
- **Risks:** Old translation (2013) may not reflect newer behavior.
- **Study notes:** Broad semantic scope; useful for ambiguity testing on mixed input (`path`, `http`, `mailto`).

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_runner_placesrunner.po`
- **Purpose:** Localization for file-manager “Places” runner.
- **Important symbols/config:** Keyword `places`, list/find descriptions.
- **Dependencies:** `placesrunner.cpp`; depends on KDE Places model.
- **Integration role:** Quick jump to bookmarked filesystem locations via KRunner.
- **Risks:** Minimal catalog; regression can silently break discoverability.
- **Study notes:** Compare wording with Dolphin “Places” UI for consistency.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recent-documents runner.
- **Important symbols/config:** Query help text and “Open Containing Folder” action.
- **Dependencies:** `recentdocuments.cpp`; depends on recent-doc history source.
- **Integration role:** Complements file search with recency-biased access.
- **Risks:** Small file with older translation date; easy to miss updates.
- **Study notes:** Good for testing result-action consistency across runners.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_runner_services.po`
- **Purpose:** Localization for application/service runner.
- **Important symbols/config:** Jump-list result format `%1 - %2`; query description for app name/description matching.
- **Dependencies:** `servicerunner.cpp`; uses desktop-service metadata.
- **Integration role:** Main installed-app discovery path in KRunner.
- **Risks:** Translation lag (2020 revision) against newer POT; app-discovery phrasing influences search behavior expectations.
- **Study notes:** Important for ranking/explanation UX when multiple action matches appear.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_runner_sessions.po`
- **Purpose:** Localization for session-control runner (logout/shutdown/restart/lock/save/switch user).
- **Important symbols/config:** Localized keyword triggers with semicolon-separated synonyms; command labels and descriptions.
- **Dependencies:** `sessionrunner.cpp`; integrates with session manager/power management.
- **Integration role:** Enables direct operational commands from KRunner.
- **Risks:** Keyword translation quality directly affects command recall; dangerous commands require unambiguous wording.
- **Study notes:** Strong example of multilingual command-trigger design.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_runner_shell.po`
- **Purpose:** Localization for shell-command runner.
- **Important symbols/config:** “Run in Terminal Window”, generic query description, `Run %1`.
- **Dependencies:** `shellrunner.cpp`; shell syntax parsing and execution backend.
- **Integration role:** Bridge from launcher input to direct command execution.
- **Risks:** High-impact path; clarity around terminal execution behavior is essential.
- **Study notes:** Legacy obsolete blocks show historical privilege/scheduling UI no longer active here.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web-shortcut runner (including DuckDuckGo bang syntax).
- **Important symbols/config:** “Search %1 for %2”, private/incognito search options, query help text.
- **Dependencies:** `webshortcutrunner.cpp`; depends on configured web shortcuts and browser integration.
- **Integration role:** Quick web search/navigation from KRunner.
- **Risks:** Old revision (2022) vs 2026 POT; terminology for privacy modes must match browser behavior.
- **Study notes:** Useful for checking localization of branded syntax (“bang”) while preserving user intent.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Localization for solid-color wallpaper plugin config.
- **Important symbols/config:** Only color selector label/title.
- **Dependencies:** `contents/ui/config.qml`.
- **Integration role:** Minimal UI text for wallpaper selection mode.
- **Risks:** Extremely small; translation drift unlikely but easy to ignore in QA.
- **Study notes:** Baseline reference for simplest wallpaper plugin i18n.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large localization catalog for image/slideshow wallpaper plugin + CLI tool + file-manager action.
- **Important symbols/config:** Positioning modes, dynamic wallpaper switching policy, slideshow ordering/interval/grouping, folder/image management actions, CLI diagnostics (`plasma-apply-wallpaperimage`), context-menu “Set as Wallpaper” targets.
- **Dependencies:** Multiple QML packages, `plasma-apply-wallpaperimage.cpp`, `imagebackend.cpp`, file-item action plugin C++.
- **Integration role:** Covers both GUI and command-line workflows for desktop/lockscreen wallpaper management.
- **Risks:** High complexity; placeholder-heavy errors and mode names must stay technically accurate; obsolete entries indicate ongoing behavior/UI refactors.
- **Study notes:** Best file in this group for studying cross-surface i18n (settings UI, CLI, context menus) in one domain.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasmashell.po`
- **Purpose:** Core plasmashell localization (desktop/panel actions, OSD messages, startup errors, version banners, global actions).
- **Important symbols/config:** Preview banner controls, edit mode toggle, OSD status messages (audio/mic/network/touchpad/power profile), CLI options/help, crash/OpenGL failure messages.
- **Dependencies:** Many C++ units (`desktopview.cpp`, `main.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`, etc.) and QML OSD item.
- **Integration role:** Central language layer for shell-wide controls and runtime status feedback.
- **Risks:** Very visible strings; translation mismatch can confuse system-state notifications; hardcoded historical version strings (6.0 alpha/beta/rc) suggest legacy code paths that may age badly.
- **Study notes:** High-priority QA target because it spans both normal and failure-mode UX.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasmashellprivateplugin.po`
- **Purpose:** Localization for internal/private shell plugin components (calendar internals, widget explorer, timezone selector, sessions settings).
- **Important symbols/config:** Widget category taxonomy, compatibility warnings for plasmoids, timezone selector labels/help, session-lock kcfg labels, calendar navigation labels.
- **Dependencies:** Mixed QML/C++ and `.kcfg` entries across private modules (`widgetexplorer.cpp`, `TimezoneSelector.qml`, etc.).
- **Integration role:** Provides shared/private strings used by shell-internal UI pieces not always exposed as separate applets.
- **Risks:** Broad scope and mixed abstraction level increase chance of inconsistent terminology; compatibility-warning strings are support-critical.
- **Study notes:** Good map of internal component boundaries and reusable UI vocabulary.

### FILE: `sources/desktop/plasma-workspace/po/ro/plasmawindowed.po`
- **Purpose:** Localization for `plasmawindowed` executable (running plasmoids in standalone windows).
- **Important symbols/config:** App name, debugger flag text, “stay alive in notification area” behavior, applet/argument CLI help, close action label.
- **Dependencies:** `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Integration role:** Developer/power-user utility for isolated plasmoid execution.
- **Risks:** Old revision (2024) with 2026 POT implies potential missing new options.
- **Study notes:** Useful when tracing plasmoid behavior differences between containment and standalone window mode.

### FILE: `sources/desktop/plasma-workspace/po/ro/session-shortcuts-kded.po`
- **Purpose:** Localization for KDED session-management global shortcut actions.
- **Important symbols/config:** Shortcut-exposed actions with and without confirmation (logout/shutdown/reboot).
- **Dependencies:** `main.cpp` in `session-shortcuts-kded` module.
- **Integration role:** Names shown in shortcut settings and action dispatch.
- **Risks:** Confirmation-bypass commands are sensitive; wording must clearly distinguish destructive variants.
- **Study notes:** Good source for auditing consistency with runner/session applet terminology.

### FILE: `sources/desktop/plasma-workspace/po/ro/soliduiserver.po`
- **Purpose:** Localization for Solid UI server prompts (device/password access).
- **Important symbols/config:** Password-required prompt with `%1` device placeholder.
- **Dependencies:** `soliduiserver.cpp`; tied to device authorization/mount flows.
- **Integration role:** Security prompt text in hardware access path.
- **Risks:** Very old translation metadata (2009) despite newer POT; security prompt clarity is critical.
- **Study notes:** Small but high-sensitivity string set; good candidate for modernization pass.

