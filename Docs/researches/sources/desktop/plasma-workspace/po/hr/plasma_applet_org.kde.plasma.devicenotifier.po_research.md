# Research: sources/desktop/plasma-workspace/po/hr/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-012826-e9bb25937551`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/hr/klipper.po`
- **Purpose:** Croatian localization for Klipper (clipboard manager), covering config UI, action system, history UI, QML delegates, and `klipper.kcfg` settings text.
- **Important symbols/config:** `msgctxt` usage is heavy (`@info`, `@action`, column titles, units); pluralized entries (`%v entry/entries`, seconds) and many new strings tied to `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, and QML pages.
- **Dependencies:** Klipper C++ backend + Plasma QML frontend + KConfigXT (`klipper.kcfg`) + KDE i18n format markers (`kde-format`, `kde-kuit-format`).
- **Integration role:** User-facing language layer for clipboard behavior (selection sync, history retention, action popups, QR/barcode features).
- **Risks:** Many `fuzzy`/empty `msgstr` entries indicate stale translation vs 2026 POT; outdated wording can misrepresent clipboard/security semantics; plural grammar correctness is critical.
- **Study notes:** Prioritize untranslated security/behavior strings (history deletion, selection sync, command output handling) and verify placeholders `%1`, `%v`, `%0..%9`, markup tags.

## `sources/desktop/plasma-workspace/po/hr/krdb.po`
- **Purpose:** Croatian strings for `krdb` (Plasma-to-GTK color/theme bridge messaging).
- **Important symbols/config:** Primary active string is the generated header comment template created in `krdb.cpp`; obsolete block documents override behavior for non-Qt apps.
- **Dependencies:** Plasma color settings workflow and krdb-generated config files.
- **Integration role:** Explains generated config provenance and optional disabling of color propagation.
- **Risks:** Very old PO revision; active string untranslated; user guidance about cross-toolkit color behavior may be missing.
- **Study notes:** Check whether obsolete explanatory block should be revived/updated in source or docs rather than PO-only legacy.

## `sources/desktop/plasma-workspace/po/hr/ksmserver.po`
- **Purpose:** Localization for Plasma session manager (logout/shutdown/restart/session restore/errors).
- **Important symbols/config:** Startup diagnostics (`No write/read access`, installation problem text), command-line descriptions, lock mode toggles, session-resource exhaustion notifications.
- **Dependencies:** `ksmserver` core, XSMP session protocol messaging, lock screen component interactions.
- **Integration role:** Communicates session lifecycle status and failure modes to end users.
- **Risks:** Newer reliability/error strings are untranslated; could obscure actionable startup failures.
- **Study notes:** Validate terminology consistency for “session”, “log out”, “shut down”, “restart”, and resource-exhaustion notices.

## `sources/desktop/plasma-workspace/po/hr/libkworkspace.po`
- **Purpose:** Localization for workspace/session display labels (TTY/X login session descriptors).
- **Important symbols/config:** Context-sensitive short labels (`%1: TTY login`, `Unused`, `X login on %1`, `%1 (%2)`).
- **Dependencies:** `kdisplaymanager.cpp` session/user enumeration.
- **Integration role:** Labels shown in session/user switching interfaces.
- **Risks:** Mostly small strings but context-sensitive; mistranslation can confuse session origin/location.
- **Study notes:** Keep compact phrasing and preserve placeholders exactly.

## `sources/desktop/plasma-workspace/po/hr/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Croatian UI strings for Analog Clock applet config and tooltip.
- **Important symbols/config:** Config toggles (`Show seconds hand`, `Show time zone`), tooltip combining time/date.
- **Dependencies:** QML applet (`configGeneral.qml`, `main.qml`) and Plasma clock data providers.
- **Integration role:** Localized configuration and hover status text for clock widget.
- **Risks:** Several empty/new strings; potential partial localization in settings panel.
- **Study notes:** Confirm concise terminology for “seconds hand” vs generic “seconds”.

## `sources/desktop/plasma-workspace/po/hr/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for Device Notifier applet (mount/eject/remove/repair/check).
- **Important symbols/config:** Action labels in `actions/*.cpp`; status/error narratives in `messageinfo.cpp`; device state text in QML (`Checking…`, `Repairing…`, space/free formatting).
- **Dependencies:** Solid/UDisks-like storage backend, policy authorization, QML UI.
- **Integration role:** Primary UX text for removable media operations and safety warnings.
- **Risks:** High impact if mistranslated (“remove” vs “eject” vs “unmount”); pluralized blocking-app list and authorization errors must be precise.
- **Study notes:** Review terminology consistency around “safely remove”; verify plural forms in `%2` app list message.

## `sources/desktop/plasma-workspace/po/hr/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Strings for Lock/Logout applet actions and tooltips.
- **Important symbols/config:** `data.js` action catalog (`Lock`, `Switch user…`, `Shut down`, `Restart`, `Log out`, `Sleep`, `Hibernate`) and availability state.
- **Dependencies:** Power/session services and lock screen infrastructure.
- **Integration role:** End-user launcher for session/power actions from widget.
- **Risks:** Untranslated critical action labels can degrade trust/clarity on destructive actions.
- **Study notes:** Ensure imperative verbs are distinct and consistent with ksmserver/session runner wording.

## `sources/desktop/plasma-workspace/po/hr/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Localization for Notifications & Jobs plasmoid (history, DND, job progress, inline actions).
- **Important symbols/config:** Extensive QML component strings (`HeadingButtons`, `JobDetails`, `Summary`, `FullRepresentation`, `main.qml`) plus C++ helpers (`filemenu.cpp`, `globalshortcuts.cpp`).
- **Dependencies:** Notification daemon, KIO job framework, global shortcuts, file actions.
- **Integration role:** Core message surface for alerts, transfers, DND policy, and history management.
- **Risks:** Large volume of untranslated/plural entries; time-remaining and job counters are easy to mistranslate; short OSD texts require brevity.
- **Study notes:** Prioritize pluralized job/notification counts and DND status variants; verify `%1/%2/%3` ordering in progress lines.

## `sources/desktop/plasma-workspace/po/hr/plasma_containmentactions_contextmenu.po`
- **Purpose:** Strings for desktop/panel context menu containment action plugin.
- **Important symbols/config:** Actions like `Show KRunner`, `Open Terminal`, `Lock Screen`, `Show Logout Screen`, `Display Configuration`; plugin config labels.
- **Dependencies:** Plasma containment action framework and shell actions.
- **Integration role:** Localized context menu entries on desktop containment.
- **Risks:** Minor functional risk but high discoverability impact if labels are unclear.
- **Study notes:** Keep action naming aligned with corresponding applets/runners.

## `sources/desktop/plasma-workspace/po/hr/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for “Switch Window” containment action and its config UI.
- **Important symbols/config:** `config.ui` display-mode radio options (all windows, submenu per desktop, current desktop only); menu label `All Desktops`.
- **Dependencies:** Window/task listing and virtual desktop model.
- **Integration role:** Determines how window switch lists are presented via containment action.
- **Risks:** Slight ambiguity in “desktop” (virtual desktop vs desktop environment) if translated loosely.
- **Study notes:** Preserve user mental model: list mode vs grouped mode.

## `sources/desktop/plasma-workspace/po/hr/plasma_runner_bookmarksrunner.po`
- **Purpose:** KRunner bookmarks runner localization.
- **Important symbols/config:** Trigger keyword `bookmarks`; description and list-all command.
- **Dependencies:** Browser bookmark providers (historically Konqueror + others).
- **Integration role:** Search/launch browser bookmarks from KRunner.
- **Risks:** Low; mainly keyword discoverability and command phrasing.
- **Study notes:** Ensure keyword remains intuitive and stable for Croatian users.

## `sources/desktop/plasma-workspace/po/hr/plasma_runner_calculatorrunner.po`
- **Purpose:** Calculator runner strings for KRunner math evaluation.
- **Important symbols/config:** Action `Copy to Clipboard`; parser capability description includes operators `+ - / * ! ^`; hint text and `Approximation` marker.
- **Dependencies:** Calculator runner parser/evaluator and clipboard action.
- **Integration role:** Inline computation and result actions in launcher.
- **Risks:** Translation of operator-related text must be exact; “approximation” needs clear meaning.
- **Study notes:** Confirm math terminology matches KDE calculator conventions.

## `sources/desktop/plasma-workspace/po/hr/plasma_runner_kill.po`
- **Purpose:** KRunner “kill” plugin localization for terminating processes.
- **Important symbols/config:** Actions `Send SIGTERM` / `Send SIGKILL`; trigger `kill`; config options for sorting (`CPU usage`, inverted, none).
- **Dependencies:** Process listing/management and runner config UI.
- **Integration role:** Fast process termination from launcher with optional trigger-word behavior.
- **Risks:** Security/safety sensitivity: wording must distinguish graceful terminate vs force kill.
- **Study notes:** Review old translation quality in config labels/tooltips (some phrasing appears awkward).

## `sources/desktop/plasma-workspace/po/hr/plasma_runner_locations.po`
- **Purpose:** Runner for file paths, URLs, and network locations.
- **Important symbols/config:** Actions `Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`.
- **Dependencies:** KIO URL handling, app launching, mailto support.
- **Integration role:** General location resolver in KRunner.
- **Risks:** Low-medium; action verbs must map correctly to URI types.
- **Study notes:** Validate email action translation completeness (currently empty in snippet).

## `sources/desktop/plasma-workspace/po/hr/plasma_runner_placesrunner.po`
- **Purpose:** Runner exposing file manager “Places”.
- **Important symbols/config:** Keyword `places`; list-all and filtered-match descriptions.
- **Dependencies:** File manager places/bookmarks model.
- **Integration role:** Quick navigation to known locations via KRunner.
- **Risks:** Low; mostly discoverability wording.
- **Study notes:** Keep “places” translation consistent with Dolphin/Plasma nav terminology.

## `sources/desktop/plasma-workspace/po/hr/plasma_runner_recentdocuments.po`
- **Purpose:** Runner for recently used documents.
- **Important symbols/config:** Action `Open Containing Folder`; query description for recent docs matching `:q:`.
- **Dependencies:** Recent documents history provider and file manager integration.
- **Integration role:** Shortcut retrieval path in KRunner for recent files.
- **Risks:** Minimal; ensure “containing folder” is idiomatic and clear.
- **Study notes:** Check whether “recent” phrasing aligns with other KDE components.

## `sources/desktop/plasma-workspace/po/hr/plasma_runner_services.po`
- **Purpose:** Application/service runner localization.
- **Important symbols/config:** Search result formatting `%1 - %2` (jump-list action + app), generic app search description.
- **Dependencies:** Service metadata (`.desktop` entries), jump-list action providers.
- **Integration role:** Main app discovery path in KRunner.
- **Risks:** Placeholder ordering is important; mistranslation can invert action/app semantics.
- **Study notes:** Preserve concise, searchable phrasing for name/description matching.

## `sources/desktop/plasma-workspace/po/hr/plasma_runner_sessions.po`
- **Purpose:** Session/power command runner localization (logout, shutdown, restart, lock, save session, switch user).
- **Important symbols/config:** Keyword lists split by semicolons (`logout;log out`, `shutdown;...`, etc.); command labels and descriptions.
- **Dependencies:** Session manager + power management + lock service.
- **Integration role:** Natural-language command routing in KRunner for session control.
- **Risks:** Keyword localization can break discoverability if semicolon format/spacing is altered; destructive action clarity is critical.
- **Study notes:** Keep keyword tokens short and common; verify command/action alignment with lock/logout applet.

## `sources/desktop/plasma-workspace/po/hr/plasma_runner_shell.po`
- **Purpose:** Shell command runner localization.
- **Important symbols/config:** Action `Run in Terminal Window`; generic shell-syntax query description; result `Run %1`.
- **Dependencies:** Command discovery/execution and terminal invocation path.
- **Integration role:** Direct command execution from KRunner.
- **Risks:** Medium safety UX: terminal vs direct execution wording should be unambiguous.
- **Study notes:** Legacy obsolete strings suggest older run-as-user UI; current active surface is minimal.

## `sources/desktop/plasma-workspace/po/hr/plasma_runner_webshortcuts.po`
- **Purpose:** Web shortcut runner localization, including DuckDuckGo bang and private/incognito search actions.
- **Important symbols/config:** `Search %1 for %2`; provider description with query placeholder `:q:`; private/incognito variant labels.
- **Dependencies:** KUriFilter web shortcut providers + browser invocation.
- **Integration role:** Fast web search dispatch from KRunner.
- **Risks:** Terms “private” vs “incognito” may differ by browser; string reuse must remain neutral.
- **Study notes:** Confirm verb tense in Croatian result line (“Searches”) for natural UX.

## `sources/desktop/plasma-workspace/po/hr/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Localization for image wallpaper plugin, slideshow UI, CLI wallpaper apply tool, and file item action plugin.
- **Important symbols/config:** Fill modes (`Scaled and cropped`, etc.), dynamic wallpaper switching policy, background blur/solid color, slideshow cadence/order/folder controls, CLI error/success outputs in `plasma-apply-wallpaperimage.cpp`.
- **Dependencies:** Plasma wallpaper plugin/QML, KPackage wallpapers, file manager context menu integration, lockscreen config handling.
- **Integration role:** End-to-end wallpaper UX: select/manage/apply on desktop/lockscreen, including automation and error handling.
- **Risks:** Large modern feature set with many untranslated entries; high placeholder/format risk in CLI errors and pluralized time intervals; typo-sensitive filename quote warning.
- **Study notes:** Prioritize command-line messages and destructive actions (`Remove Wallpaper`), then slideshow controls and dynamic switching semantics.

## `sources/desktop/plasma-workspace/po/hr/soliduiserver.po`
- **Purpose:** Localization for Solid UI server password prompt for protected devices.
- **Important symbols/config:** Core prompt template with `%1` device identifier.
- **Dependencies:** Solid hardware abstraction and auth dialogs.
- **Integration role:** User authentication messaging during device access.
- **Risks:** Security-critical prompt clarity; incorrect tone can reduce trust.
- **Study notes:** Keep direct imperative style; ensure `%1` remains safely interpolated.

