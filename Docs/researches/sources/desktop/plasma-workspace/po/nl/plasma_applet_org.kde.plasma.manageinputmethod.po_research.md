# Research: sources/desktop/plasma-workspace/po/nl/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012915-5d5d126dbed2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/nl/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Dutch localization for Digital Clock plasmoid UI, config panes, tooltip text, time zone management, calendar/event messaging, and clipboard time formats.
- **Important symbols/config:** `Plural-Forms: nplurals=2; plural=n != 1;`; heavy use of `msgctxt` to disambiguate UI contexts (`@action`, `@label`, `@info`); source refs span QML and C++ plugin files (`CalendarView.qml`, `configAppearance.qml`, `plugin/timezonemodel.cpp`, etc.).
- **Dependencies:** Plasma clock QML components, calendar/event integration, timezone model plugin, clipboard menu plugin.
- **Integration role:** User-facing strings for panel clock + popup + settings, including edge-state warnings (“time zone not set”).
- **Risks/study notes:** Very large set with many obsolete (`#~`) legacy strings; high regression surface if source ids/contexts change. Pluralized hour text in Dutch (“uren”) should be reviewed for style consistency.

### `sources/desktop/plasma-workspace/po/nl/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Dutch strings for Icon plasmoid (desktop-file copy/setup errors, properties, open containing folder).
- **Important symbols/config:** Minimal set from `iconapplet.cpp` and `qml/main.qml`.
- **Dependencies:** Icon widget file operations and properties dialog.
- **Integration role:** Covers operational errors and context actions.
- **Risks/study notes:** Translation revision is very old (2017) vs recent POT; likely stale terminology/style compared with newer KDE Dutch files.

### `sources/desktop/plasma-workspace/po/nl/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Dutch localization for lock/logout applet actions (lock, switch user, shutdown, restart, sleep, hibernate, logout screen).
- **Important symbols/config:** Action labels/descriptions come from `data.js`; one “Unavailable” in config UI.
- **Dependencies:** Session/power management backends and availability checks.
- **Integration role:** Defines action names/tooltips shown in quick session controls.
- **Risks/study notes:** Contains many obsolete historical labels; ensure trigger/action names remain consistent with session runner and global shortcuts.

### `sources/desktop/plasma-workspace/po/nl/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Dutch strings for virtual keyboard/input method tray applet.
- **Important symbols/config:** Status states: unavailable, disabled, visible, show-on-non-mouse-input, show-with-all-input-devices.
- **Dependencies:** Virtual keyboard subsystem and System Settings module launcher.
- **Integration role:** User control/status surface for on-screen keyboard behavior.
- **Risks/study notes:** Recently updated (2026), low staleness risk; check casing consistency (“Tonen” mid-sentence).

### `sources/desktop/plasma-workspace/po/nl/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Dutch localization for media controller plasmoid (transport controls, shuffle/repeat, playback rate, tooltips).
- **Important symbols/config:** Context-sensitive labels for play/pause/previous/next and tooltip multiline status text.
- **Dependencies:** MPRIS/media backend, expanded + compact QML representations.
- **Integration role:** Core playback UX in panel and popup.
- **Risks/study notes:** One tooltip translation line appears potentially missing newline separation (“Midden-klik … Schuiven …”) and should be checked in UI.

### `sources/desktop/plasma-workspace/po/nl/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Dutch localization for notifications plasmoid, jobs/transfers UI, do-not-disturb controls, and notification actions.
- **Important symbols/config:** Extensive pluralization for time, counts, bytes/files/folders/items; many contextual labels (`@action`, `@info`, OSD-short text).
- **Dependencies:** Notification service, job tracking (file operations), global shortcut actions, QML components and C++ file menu helpers.
- **Integration role:** Central notification center + history + transfer progress UI.
- **Risks/study notes:** Broadest behavioral coverage in this set; any msgctxt drift can cause incorrect reuse. Good current revision date reduces staleness risk.

### `sources/desktop/plasma-workspace/po/nl/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Dutch strings for System Monitor applet embedding/open action.
- **Important symbols/config:** Config tabs (`Appearance`, `%1 Details`, `Sensors Details`) and action (`Open System Monitor…`).
- **Dependencies:** System Monitor app/plugin and sensor detail views.
- **Integration role:** Small bridge between panel applet and full monitor app.
- **Risks/study notes:** PO revision (2023) predates POT (2025); potential untranslated new strings outside provided subset.

### `sources/desktop/plasma-workspace/po/nl/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Dutch localization for System Tray applet config and expanded UI.
- **Important symbols/config:** Entry visibility modes, icon sizing/spacing/direction options, category labels, risk warnings for disabling tray/clipboard/notifications.
- **Dependencies:** Tray item model, popup view, touch mode behavior, app-specific entry controls.
- **Integration role:** Governs tray discoverability and safety messaging for disabling critical items.
- **Risks/study notes:** Safety warnings are semantically important; mistranslation can cause user misconfiguration. String “Allen in pop-up tonen” likely typo (`Alleen`).

### `sources/desktop/plasma-workspace/po/nl/plasma_containmentactions_applauncher.po`
- **Purpose:** Dutch strings for containment action plugin that launches application menu.
- **Important symbols/config:** One config option (`Show applications by name`) and plugin config title.
- **Dependencies:** Containment mouse/trigger action infrastructure.
- **Integration role:** Defines behavior/options for app-launcher action binding.
- **Risks/study notes:** Very small file; low complexity but old revision (2021).

### `sources/desktop/plasma-workspace/po/nl/plasma_containmentactions_contextmenu.po`
- **Purpose:** Dutch localization for containment context menu plugin (desktop right-click actions).
- **Important symbols/config:** Actions for KRunner, terminal, lock/logout screen, display config; placeholders like `[Separator]`, `[Other Actions]`.
- **Dependencies:** Shell action providers and context menu composition.
- **Integration role:** Direct desktop interaction entrypoints.
- **Risks/study notes:** Action naming must stay aligned with actual capabilities/policy (especially “Open Terminal”, lock/logout).

### `sources/desktop/plasma-workspace/po/nl/plasma_containmentactions_switchwindow.po`
- **Purpose:** Dutch strings for window-switch containment action plugin.
- **Important symbols/config:** Config radio modes (all windows, submenu per desktop, current desktop only), labels `Windows`/`All Desktops`.
- **Dependencies:** Window model, virtual desktop metadata.
- **Integration role:** Mouse/containment-triggered window navigation.
- **Risks/study notes:** Old translation revision (2024) vs newer POT; verify newly added options not missing.

### `sources/desktop/plasma-workspace/po/nl/plasma_interactiveconsole.po`
- **Purpose:** Dutch localization for Plasma interactive scripting console.
- **Important symbols/config:** Mode switch buttons (`Plasma`, `KWin`), execute/load/use/save/open, runtime/output/error messages.
- **Dependencies:** Script execution engine, template loader, file dialogs.
- **Integration role:** Developer/debug tooling UI.
- **Risks/study notes:** Technical terms (“Runtime”) are left semi-English; acceptable but style consistency could be reviewed.

### `sources/desktop/plasma-workspace/po/nl/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Dutch strings for look-and-feel package, mainly logout/restart/shutdown dialogs and splash branding.
- **Important symbols/config:** Countdown plurals, update+restart/shutdown variants, warnings for other logged-in users, firmware/bootloader restart targets.
- **Dependencies:** Session management state, update system integration, boot options exposure.
- **Integration role:** Critical end-session UX with confirmation and safety messaging.
- **Risks/study notes:** High impact if mistranslated (data-loss warnings, action button semantics). Current revision is recent.

### `sources/desktop/plasma-workspace/po/nl/plasma_runner_appstream.po`
- **Purpose:** Dutch localization for KRunner AppStream runner (discover/install non-installed components).
- **Important symbols/config:** Runner description + “Get %1…” action label.
- **Dependencies:** AppStream metadata and software center integration.
- **Integration role:** Search-to-install pathway from KRunner.
- **Risks/study notes:** Very old translation revision (2021); ensure wording still matches current install workflow.

### `sources/desktop/plasma-workspace/po/nl/plasma_runner_baloosearch.po`
- **Purpose:** Dutch localization for KRunner file search (Baloo index).
- **Important symbols/config:** Category labels (`Audio`, `Images`, `Videos`, etc.) and action `Open Containing Folder`.
- **Dependencies:** Baloo indexing/search backend.
- **Integration role:** Core local content discovery in KRunner.
- **Risks/study notes:** Translator metadata updated recently; likely maintained. Category naming should remain plural-consistent.

### `sources/desktop/plasma-workspace/po/nl/plasma_runner_bookmarksrunner.po`
- **Purpose:** Dutch strings for bookmarks runner.
- **Important symbols/config:** Trigger keyword `bookmarks`; list and match descriptions.
- **Dependencies:** Browser/Konqueror bookmark providers.
- **Integration role:** KRunner bookmark lookup/listing.
- **Risks/study notes:** Very old revision (2009) suggests terminology aging; may still function but style likely outdated.

### `sources/desktop/plasma-workspace/po/nl/plasma_runner_calculatorrunner.po`
- **Purpose:** Dutch localization for calculator runner.
- **Important symbols/config:** Description of supported operators, clipboard action, approximation result marker.
- **Dependencies:** Expression parser/evaluator and clipboard.
- **Integration role:** Inline calculation in KRunner.
- **Risks/study notes:** Low volume; verify typo duplication in Dutch description (“en en wiskundige”).

### `sources/desktop/plasma-workspace/po/nl/plasma_runner_kill.po`
- **Purpose:** Dutch strings for process-kill runner and its config.
- **Important symbols/config:** SIGTERM/SIGKILL actions, trigger word `kill`, sorting options (`CPU usage`, inverted, none), config labels.
- **Dependencies:** Process listing/termination, KRunner config UI.
- **Integration role:** Power-user process control from search.
- **Risks/study notes:** Safety-critical action naming; ensure users can distinguish gentle terminate vs force kill.

### `sources/desktop/plasma-workspace/po/nl/plasma_runner_locations.po`
- **Purpose:** Dutch localization for path/location runner (files, network, URLs, mailto).
- **Important symbols/config:** Actions `Open`, `Launch with`, `Go to`, `Send email to`.
- **Dependencies:** URL parsing, default app resolution.
- **Integration role:** Generic location intent handler in KRunner.
- **Risks/study notes:** Older revision; ensure modern URI behaviors still match text expectations.

### `sources/desktop/plasma-workspace/po/nl/plasma_runner_placesrunner.po`
- **Purpose:** Dutch strings for Places runner (file manager places).
- **Important symbols/config:** Trigger keyword `places`; list/match descriptions.
- **Dependencies:** File manager places model/bookmarks.
- **Integration role:** Quick access to mounted/common locations via KRunner.
- **Risks/study notes:** Very old revision (2010), likely stale style but tiny functional surface.

### `sources/desktop/plasma-workspace/po/nl/plasma_runner_recentdocuments.po`
- **Purpose:** Dutch localization for recent documents runner.
- **Important symbols/config:** Query description and `Open Containing Folder` action.
- **Dependencies:** Recent documents history source.
- **Integration role:** Recently-used-document retrieval in KRunner.
- **Risks/study notes:** Minimal file; low complexity.

### `sources/desktop/plasma-workspace/po/nl/plasma_runner_services.po`
- **Purpose:** Dutch strings for application/service runner.
- **Important symbols/config:** App/action jump list format `%1 - %2`, description for name/description matching.
- **Dependencies:** Desktop service metadata and jump-list/action export.
- **Integration role:** Primary app discovery/launch from KRunner.
- **Risks/study notes:** Revision is old (2020) against newer POT; likely misses newer vocabulary elsewhere.

### `sources/desktop/plasma-workspace/po/nl/plasma_runner_sessions.po`
- **Purpose:** Dutch localization for session-control runner commands.
- **Important symbols/config:** Keyword lists for logout/shutdown/restart/lock/save/switch user; action labels and command descriptions.
- **Dependencies:** Session/power manager actions and permission flows.
- **Integration role:** Natural-language-to-session-action bridge in KRunner.
- **Risks/study notes:** Keyword translation quality affects discoverability; Dutch keywords should match user habit and avoid ambiguity.

### `sources/desktop/plasma-workspace/po/nl/plasma_runner_shell.po`
- **Purpose:** Dutch strings for shell-command runner.
- **Important symbols/config:** `Run in Terminal Window`, command match description, `Run %1`.
- **Dependencies:** Shell command resolver and terminal launcher.
- **Integration role:** Command execution path inside KRunner.
- **Risks/study notes:** Old revision; still short and stable.

### `sources/desktop/plasma-workspace/po/nl/plasma_runner_webshortcuts.po`
- **Purpose:** Dutch localization for web shortcut runner (including DuckDuckGo bang syntax).
- **Important symbols/config:** “Search %1 for %2” pattern, private/incognito window actions.
- **Dependencies:** KDE web shortcut providers + browser private mode support.
- **Integration role:** Query routing to search engines via shortcut prefixes.
- **Risks/study notes:** Old revision (2021) may lag new shortcut UX wording.

### `sources/desktop/plasma-workspace/po/nl/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Dutch strings for solid-color wallpaper plugin config.
- **Important symbols/config:** `Color:` label and `Select Background Color` action.
- **Dependencies:** Wallpaper color picker UI.
- **Integration role:** Simplest wallpaper mode configuration.
- **Risks/study notes:** Tiny, very old revision (2014) but low change frequency.

### `sources/desktop/plasma-workspace/po/nl/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Dutch localization for image/slideshow wallpaper plugin and CLI tool `plasma-apply-wallpaperimage`.
- **Important symbols/config:** Positioning modes, dynamic wallpaper switching policy (light/dark or day/night), slideshow order/interval/folder controls, file actions, DBus error outputs.
- **Dependencies:** Wallpaper backend/plugin, file dialogs, slideshow engine, lockscreen wallpaper action plugin, DBus config operations.
- **Integration role:** Main wallpaper management UX and command-line integration.
- **Risks/study notes:** High breadth; includes user-facing error diagnostics and destructive actions (remove wallpaper). Verify technical terms (`fill mode`) and punctuation consistency.

### `sources/desktop/plasma-workspace/po/nl/plasmashell.po`
- **Purpose:** Dutch localization for core Plasma Shell executable and shell UI/system OSD messages.
- **Important symbols/config:** Startup failure diagnostics (OpenGL/software fallback), preview banner controls, edit mode toggles, global actions, OSD states (audio/mic/touchpad/wifi/bluetooth/power profile), panel config visibility toggles.
- **Dependencies:** Shell core (`desktopview`, `shellcorona`, `panelview`, `osd`, `main.cpp`), hardware state providers, global shortcuts.
- **Integration role:** Foundational shell text across session lifecycle, troubleshooting, and core desktop interactions.
- **Risks/study notes:** Critical operational strings; incorrect translation can mislead during failure states. One source-visible oddity (“OpenGL 2 gebruikt terugval software”) may need linguistic cleanup.

### `sources/desktop/plasma-workspace/po/nl/plasmashellprivateplugin.po`
- **Purpose:** Dutch localization for internal shell private plugin components (calendar widgets, widget explorer, sessions/timezone selectors, compatibility warnings).
- **Important symbols/config:** Widget categories, install/download flows, compatibility error templates, calendar navigation/action text, kcfg labels for screen lock behavior.
- **Dependencies:** Widget explorer/install system, calendar models/QML, session model, timezone selector UI.
- **Integration role:** Shared private UI strings used by multiple shell-side components.
- **Risks/study notes:** Broad cross-component impact; compatibility warning clarity is important for third-party widget support issues.

### `sources/desktop/plasma-workspace/po/nl/plasmawindowed.po`
- **Purpose:** Dutch strings for `plasmawindowed` app (run plasmoids in standalone windows).
- **Important symbols/config:** CLI options for debugger, shell plugin, applet arguments, keep-alive in notification area.
- **Dependencies:** Plasma Windowed corona/view runtime.
- **Integration role:** Developer/user utility for isolated plasmoid execution.
- **Risks/study notes:** Old revision (2023); check if new options were added in newer POT.

### `sources/desktop/plasma-workspace/po/nl/session-shortcuts-kded.po`
- **Purpose:** Dutch localization for session-management global shortcuts daemon module.
- **Important symbols/config:** Actions for showing logout screen, logout/shutdown/reboot with/without confirmation.
- **Dependencies:** KDED module exposing global actions into shortcut system.
- **Integration role:** Keyboard shortcut entrypoint for session control.
- **Risks/study notes:** Safety-sensitive; “without confirmation” wording must remain unmistakable.

### `sources/desktop/plasma-workspace/po/nl/soliduiserver.po`
- **Purpose:** Dutch localization for Solid UI server password prompt for device access.
- **Important symbols/config:** Single active prompt string requiring password for `%1`.
- **Dependencies:** Solid hardware/device access notifications and auth prompts.
- **Integration role:** Security prompt messaging when mounting/accessing protected devices.
- **Risks/study notes:** Very small and old; wording still clear, but verify punctuation/formality against modern KDE Dutch style.

