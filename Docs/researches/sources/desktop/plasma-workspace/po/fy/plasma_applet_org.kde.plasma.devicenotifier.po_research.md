# Research: sources/desktop/plasma-workspace/po/fy/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-012809-bf4bc0cc3e7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/fy/ksmserver.po`
- **Purpose:** Frisian (`fy`) localization for Plasma session manager (`ksmserver`) UI and notifications (logout/session lifecycle/startup failures/resource exhaustion).
- **Important symbols/configuration:** PO header shows very old translation revision (`2010-07-16`) vs POT (`2025-11-17`); plural rule `nplurals=2; plural=n != 1;`; many new strings empty; some `#, fuzzy` entries.
- **Dependencies:** Strings map to `logout.cpp`, `main.cpp`, `server.cpp`; uses KDE i18n context markers (`msgctxt`, `kde-format`, `kde-kuit-format`).
- **Integration role:** User-visible session startup/logout diagnostics and app-restore/resource warnings in Plasma startup path.
- **Risks:** High untranslated coverage for newer safety/error messages; fuzzy legacy KDE wording may mismatch current “Plasma” branding; missing translations degrade UX consistency.
- **Study notes:** Prioritize translating startup access errors, “Session is exiting,” and resource-exhaustion restore warnings since they affect critical failure paths.

### FILE: `sources/desktop/plasma-workspace/po/fy/libkworkspace.po`
- **Purpose:** Frisian localization for `libkworkspace` display/session labeling text.
- **Important symbols/configuration:** Context-sensitive labels (`user: …`, `… location`, `… host`, `session (location)`); some entries marked fuzzy; old PO revision (`2010-07-13`) vs POT (`2025-11-17`).
- **Dependencies:** Bound to `kdisplaymanager.cpp` session descriptors.
- **Integration role:** Formats session/login descriptors shown in session/display management UIs.
- **Risks:** Fuzzy translations around context punctuation/ellipsis can produce awkward or ambiguous labels.
- **Study notes:** Validate context-aware wording for TTY/X login strings and ensure consistency with current Plasma session terminology.

### FILE: `sources/desktop/plasma-workspace/po/fy/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Frisian localization for Analog Clock applet configuration and tooltip strings.
- **Important symbols/configuration:** POT is recent (`2026-03-03`), PO revision old (`2010-07-20`); configuration labels in QML (`Appearance`, `Show seconds hand`, `Show time zone`); tooltip string currently untranslated.
- **Dependencies:** `qml/config.qml`, `qml/configGeneral.qml`, `qml/main.qml`.
- **Integration role:** Controls localized text in clock widget settings and hover tooltip.
- **Risks:** Empty tooltip translation reduces completeness; fuzzy entries may retain outdated accelerator-style phrasing.
- **Study notes:** Translate runtime tooltip first (`Current time/date`) and normalize config labels to modern style.

### FILE: `sources/desktop/plasma-workspace/po/fy/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Frisian localization for Device Notifier applet actions/status/errors.
- **Important symbols/configuration:** Very large set of new storage-flow strings (mount/open/eject/repair/auth/busy/blocking apps); almost all currently empty; pluralized blocking-app message present.
- **Dependencies:** C++ action/message code (`actions/*.cpp`, `messageinfo.cpp`) plus QML views (`DeviceItem.qml`, `FullRepresentation.qml`, `main.qml`).
- **Integration role:** Core user-facing storage lifecycle UX (plug-in popups, safe removal, filesystem checks, auth failures).
- **Risks:** Major localization gap in safety-critical prompts (“Don’t unplug yet”, authorization and error states); untranslated plural forms likely surface raw English.
- **Study notes:** Highest-priority file in this batch for localization quality; verify plural handling and short-status strings (“Checking…”, “Repairing…”, “Accessing…”).

### FILE: `sources/desktop/plasma-workspace/po/fy/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Frisian localization for lock/logout applet actions and descriptions.
- **Important symbols/configuration:** Action catalog in `data.js` (Lock, Switch user, Shut down, Restart, Log out, Sleep, Hibernate); most new strings empty; one fuzzy “General”.
- **Dependencies:** `config.qml`, `ConfigGeneral.qml`, `data.js`.
- **Integration role:** Power/session command labels and tooltips in panel applet.
- **Risks:** Missing translations for destructive/system actions can mix languages in critical menus.
- **Study notes:** Ensure wording distinctions between “Log out”, “Shut down”, and “Restart” are explicit and consistent with session runner terms.

### FILE: `sources/desktop/plasma-workspace/po/fy/plasma_runner_bookmarksrunner.po`
- **Purpose:** Frisian localization for KRunner bookmarks search plugin.
- **Important symbols/configuration:** Runner description, keyword (“bookmarks”), and list-all command are translated; minor duplication for context-specific “bookmarks”.
- **Dependencies:** `bookmarksrunner.cpp`.
- **Integration role:** Provides discoverability/help text and trigger keyword in KRunner.
- **Risks:** Low; file is mostly complete and small.
- **Study notes:** Confirm keyword choice aligns with Frisian search habits; keep consistent with other runner keyword translations.

### FILE: `sources/desktop/plasma-workspace/po/fy/plasma_runner_calculatorrunner.po`
- **Purpose:** Frisian localization for calculator runner actions/help text.
- **Important symbols/configuration:** Added operator list now includes `!`; strings like “Copy to Clipboard”, “Enter a common math function”, “Approximation” remain untranslated; one fuzzy legacy formula-help line.
- **Dependencies:** `calculatorrunner.cpp`.
- **Integration role:** Math query UX and result action labeling in KRunner.
- **Risks:** Untranslated action labels reduce usability; fuzzy help text may omit new operator semantics.
- **Study notes:** Update mathematical help string carefully so operator coverage matches parser capabilities.

### FILE: `sources/desktop/plasma-workspace/po/fy/plasma_runner_locations.po`
- **Purpose:** Frisian localization for location/path runner (files, network, URLs, email).
- **Important symbols/configuration:** Core match/open/launch/go strings translated; “Send email to %1” untranslated.
- **Dependencies:** `locationrunner.cpp`.
- **Integration role:** Presents action text when KRunner matches paths/URLs/emails.
- **Risks:** Partial translation causes mixed-language action menus.
- **Study notes:** Fill missing email action; review phrasing of “Launch with %1” for clarity.

### FILE: `sources/desktop/plasma-workspace/po/fy/plasma_runner_placesrunner.po`
- **Purpose:** Frisian localization for Places runner (file manager locations).
- **Important symbols/configuration:** Minimal string set (keyword `places`, list/find descriptions); appears translated.
- **Dependencies:** `placesrunner.cpp`.
- **Integration role:** KRunner integration with Dolphin/KIO places entries.
- **Risks:** Keyword left as English “places”; may be intentional for command compatibility but could reduce native-language discoverability.
- **Study notes:** Decide whether to localize keyword aliases or preserve canonical trigger.

### FILE: `sources/desktop/plasma-workspace/po/fy/plasma_runner_recentdocuments.po`
- **Purpose:** Frisian localization for recent documents runner.
- **Important symbols/configuration:** Two strings shown; both currently untranslated (“Open Containing Folder”, description line).
- **Dependencies:** `recentdocuments.cpp`.
- **Integration role:** KRunner recent-file search actions/help.
- **Risks:** Complete fallback to English for this runner in Frisian locale.
- **Study notes:** Small, high-impact fix candidate due to tiny scope.

### FILE: `sources/desktop/plasma-workspace/po/fy/plasma_runner_services.po`
- **Purpose:** Frisian localization for application/service runner.
- **Important symbols/configuration:** New jump-list formatting string `%1 - %2` untranslated; general app search description translated.
- **Dependencies:** `servicerunner.cpp`.
- **Integration role:** App discovery and action display in KRunner.
- **Risks:** Untranslated jump-list action format may produce inconsistent result presentation.
- **Study notes:** Verify punctuation/spacer conventions in `%1 - %2` formatting for Frisian UI norms.

### FILE: `sources/desktop/plasma-workspace/po/fy/plasma_runner_sessions.po`
- **Purpose:** Frisian localization for session-control runner commands.
- **Important symbols/configuration:** Many keyword lists and command labels for logout/shutdown/restart/lock/save/switch user are empty; some fuzzy remnants from older “New Session” terminology.
- **Dependencies:** `sessionrunner.cpp`.
- **Integration role:** KRunner command triggers for session/power management.
- **Risks:** Missing keyword translations can hurt command discoverability; untranslated action labels in critical system-control flow.
- **Study notes:** Align terminology with lock/logout applet and ksmserver to avoid conflicting wording.

### FILE: `sources/desktop/plasma-workspace/po/fy/plasma_runner_shell.po`
- **Purpose:** Frisian localization for shell-command runner.
- **Important symbols/configuration:** Description and “Run %1” translated; “Run in Terminal Window” fuzzy with capitalization/style update.
- **Dependencies:** `shellrunner.cpp`.
- **Integration role:** KRunner command execution UX and action labels.
- **Risks:** Minor inconsistency due to fuzzy state; otherwise mostly complete.
- **Study notes:** Normalize terminal action wording and confirm shell terminology (“shell syntax”) is understandable in Frisian.

### FILE: `sources/desktop/plasma-workspace/po/fy/plasma_runner_webshortcuts.po`
- **Purpose:** Frisian localization for web shortcut runner (search providers and bang syntax).
- **Important symbols/configuration:** Search format strings translated; new strings for DuckDuckGo bang syntax and private/incognito window are untranslated.
- **Dependencies:** `webshortcutrunner.cpp`.
- **Integration role:** KRunner web search command UX, including privacy-mode actions.
- **Risks:** Privacy-related actions appearing in English may confuse users; terminology differences between “private” and “incognito” need careful handling.
- **Study notes:** Keep `%1/%2` placeholder order intact in search templates; define consistent Frisian privacy-window vocabulary.

### FILE: `sources/desktop/plasma-workspace/po/fy/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Frisian localization for Plasma image wallpaper plugin, slideshow UI, CLI tool, and file manager actions.
- **Important symbols/configuration:** Very broad surface: QML config/options, slideshow ordering/timers/plurals, dynamic light/dark/day-night switching, CLI `plasma-apply-wallpaperimage` diagnostics, file-item “Set as Wallpaper” actions; many empty/fuzzy entries; plural strings for hours/minutes/seconds.
- **Dependencies:** QML UI files, `plasma-apply-wallpaperimage.cpp`, `plugin/imagebackend.cpp`, wallpaper file item action plugin C++.
- **Integration role:** Desktop/lockscreen wallpaper selection, slideshow behavior, and external wallpaper-setting workflows.
- **Risks:** Large untranslated area across both GUI and CLI; potential pluralization and terminology issues in timed slideshow controls; error strings (invalid file/mode) untranslated impact troubleshooting.
- **Study notes:** Triage by user impact: action buttons and fatal CLI errors first, then slideshow/plural strings, then advanced dynamic wallpaper options.

### FILE: `sources/desktop/plasma-workspace/po/fy/soliduiserver.po`
- **Purpose:** Frisian localization for Solid UI server authentication prompt.
- **Important symbols/configuration:** Single active password prompt string currently untranslated.
- **Dependencies:** `soliduiserver.cpp`.
- **Integration role:** Device/resource access password dialog text.
- **Risks:** Security/auth prompt shown in English in Frisian locale.
- **Study notes:** Small but important trust/safety string; should be translated with clear, non-ambiguous password wording.

