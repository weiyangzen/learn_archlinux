# Research: sources/desktop/plasma-workspace/po/lv/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012894-bb063506429c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/lv/kfontinst.po`
- **Purpose:** Latvian localization for KDE font management stack (`kfontinst`): installer, viewer, printer, KCM UI, KIO font backend, Unicode preview tooling.
- **Key symbols/config:** Rich plural usage (`nplurals=3`), many `%1/%2` placeholders, HTML/kuit-marked strings, large domain vocab (font families/styles, enable/disable/move/delete workflows).
- **Dependencies/integration:** Tied to source modules like `kcmfontinst/*`, `kio/KioFonts.cpp`, `viewpart/*`, `lib/FcEngine.cpp`; this PO is the user-facing text layer for those code paths.
- **Risks/study notes:** Very high translation surface and terminology consistency risk; contains `#, fuzzy` and obsolete (`#~`) entries, so merge hygiene and placeholder safety are critical.

### `sources/desktop/plasma-workspace/po/lv/kio_applications.po`
- **Purpose:** Latvian strings for KIO “applications:/” virtual location.
- **Key symbols/config:** Minimal set: “Applications/Programs”, unknown folder error.
- **Dependencies/integration:** Bound to `kio_applications.cpp`; supports file manager/app-launcher views of app directories.
- **Risks/study notes:** Small file but easy to drift because both “Applications” and “Programs” map to same Latvian term.

### `sources/desktop/plasma-workspace/po/lv/kio_desktop.po`
- **Purpose:** Latvian localization for KIO desktop folder naming.
- **Key symbols/config:** Single functional label (“Desktop Folder”).
- **Dependencies/integration:** Used by `kio_desktop.cpp` for desktop virtual path presentation.
- **Risks/study notes:** Very low complexity; metadata is old (2019 revision), so freshness checks matter.

### `sources/desktop/plasma-workspace/po/lv/klipper.po`
- **Purpose:** Major Latvian catalog for Klipper clipboard manager (C++ + QML UI + config schema).
- **Key symbols/config:** Extensive config/help text for selection vs clipboard semantics, action regex engine, command output handling, history behavior, QR flow, shortcuts.
- **Dependencies/integration:** Spans `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.kcfg`, QML pages.
- **Risks/study notes:** High risk around long explanatory strings, `%1` placeholders, and UI consistency across classic/QML surfaces; many obsolete historical strings indicate frequent feature churn.

### `sources/desktop/plasma-workspace/po/lv/krdb.po`
- **Purpose:** Latvian text for `krdb` generated header/comments (theme/color propagation context).
- **Key symbols/config:** Generated comment template strings.
- **Dependencies/integration:** Used by `krdb.cpp` when emitting config snippets.
- **Risks/study notes:** Low runtime risk but old removed comment block shows behavior messaging changed over time.

### `sources/desktop/plasma-workspace/po/lv/krunner.po`
- **Purpose:** Latvian localization for KRunner executable and shell UI.
- **Key symbols/config:** CLI flags (`--clipboard query`, background start, replace instance, plugin filter/list), QML controls (“Configure”, “Pin”, recent queries).
- **Dependencies/integration:** `main.cpp`, `view.cpp`, `qml/RunCommand.qml`.
- **Risks/study notes:** Placeholder correctness and command-line wording clarity matter; some ellipsis style inconsistency (`...` vs `…`) present.

### `sources/desktop/plasma-workspace/po/lv/ksecretprompter.po`
- **Purpose:** Latvian strings for wallet unlock/create password prompt service.
- **Key symbols/config:** Security-sensitive prompts with resource placeholders (`<resource>%1</resource>`), instance replacement arg.
- **Dependencies/integration:** `src/ksecretprompter.cpp`, `src/main.cpp`.
- **Risks/study notes:** Authentication wording must stay unambiguous; small but high-trust UI surface.

### `sources/desktop/plasma-workspace/po/lv/ksmserver.po`
- **Purpose:** Latvian session manager localization (startup checks, logout flow, restoration/resource errors).
- **Key symbols/config:** Access error messages, XSMP/session description, resource exhaustion notifications with app names.
- **Dependencies/integration:** `main.cpp`, `logout.cpp`, `server.cpp`.
- **Risks/study notes:** Error text quality impacts support/debugging; includes many removed legacy power/session strings, so semantic drift is possible.

### `sources/desktop/plasma-workspace/po/lv/libkicker.po`
- **Purpose:** Latvian strings for launcher/menu models (`libkicker`).
- **Key symbols/config:** Actions (pin, add to panel/desktop, hide/unhide, forget recent items), root categories (favorites, recent places/files/apps, power/session).
- **Dependencies/integration:** `actionlist.cpp`, `appentry.cpp`, `rootmodel.cpp`, `recentusagemodel.cpp`, `systementry.cpp`.
- **Risks/study notes:** Contains unresolved/fuzzy areas (e.g., empty “Places”, fuzzy “Recent Places” family); affects discoverability in launcher UX.

### `sources/desktop/plasma-workspace/po/lv/libkmpris.po`
- **Purpose:** Latvian global media control shortcut labels (MPRIS service).
- **Key symbols/config:** Shortcut titles for play/pause/seek/volume commands.
- **Dependencies/integration:** `kded/mprisservice.cpp`.
- **Risks/study notes:** Low volume, but shortcut phrasing should remain concise for keybinding UIs.

### `sources/desktop/plasma-workspace/po/lv/libkworkspace.po`
- **Purpose:** Latvian session display/location labels from display manager utilities.
- **Key symbols/config:** TTY/X login status text and composed session labels.
- **Dependencies/integration:** `kdisplaymanager.cpp`.
- **Risks/study notes:** Low complexity; mostly formatting/placeholder integrity.

### `sources/desktop/plasma-workspace/po/lv/libnotificationmanager.po`
- **Purpose:** Latvian backend notification/job progress text.
- **Key symbols/config:** Complex pluralized transfer progress grammar (`n of m`, files/items/locations), unread notification summaries.
- **Dependencies/integration:** `job_p.cpp`, `jobsmodel*.cpp`, `notifications.cpp`.
- **Risks/study notes:** High plural/placeholder complexity; easy to introduce grammatical or numeric-order errors.

### `sources/desktop/plasma-workspace/po/lv/oom_notifier.po`
- **Purpose:** Latvian low-memory/OOM notification module strings.
- **Key symbols/config:** Distinguishes app vs background service kill cases; restart action.
- **Dependencies/integration:** `module.cpp`.
- **Risks/study notes:** Critical incident messaging; must stay clear and non-alarming while actionable.

### `sources/desktop/plasma-workspace/po/lv/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Latvian activity switcher applet text.
- **Key symbols/config:** Activity switch command, context menu entry to Activity Manager/configuration.
- **Dependencies/integration:** `qml/main.qml`.
- **Risks/study notes:** Small surface; verb tense/imperative consistency is main concern.

### `sources/desktop/plasma-workspace/po/lv/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Latvian analog clock applet config/tooltips.
- **Key symbols/config:** Show seconds hand, time zone display, appearance section.
- **Dependencies/integration:** `qml/config*.qml`, `qml/main.qml`.
- **Risks/study notes:** Minimal; ensure consistency with digital clock terminology.

### `sources/desktop/plasma-workspace/po/lv/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Latvian appmenu applet localization.
- **Key symbols/config:** Search labels, single-button/full-menu options, multi-screen menu option.
- **Dependencies/integration:** `appmenumodel.cpp`, `qml/configGeneral.qml`, delegates.
- **Risks/study notes:** One untranslated/empty-looking item (“Show menus for apps on different screens”) indicates possible completeness gap.

### `sources/desktop/plasma-workspace/po/lv/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Latvian compact calendar applet settings.
- **Key symbols/config:** Week numbers, compact icon display mode (day/week number).
- **Dependencies/integration:** `qml/configGeneral.qml`.
- **Risks/study notes:** Small, straightforward; date terminology should match digital clock module.

### `sources/desktop/plasma-workspace/po/lv/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Latvian camera usage indicator applet strings.
- **Key symbols/config:** Per-device status states (Active/Idle/Error/etc.), tooltip plural for number of active cameras.
- **Dependencies/integration:** `qml/main.qml`, `qml/FullRepresentation.qml`.
- **Risks/study notes:** Privacy-sensitive indicator; status wording clarity is important.

### `sources/desktop/plasma-workspace/po/lv/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Latvian clipboard applet shell strings.
- **Key symbols/config:** Empty-state, clear history, open clipboard configuration.
- **Dependencies/integration:** `qml/main.qml`; front-end companion to Klipper.
- **Risks/study notes:** Small surface; behavior messaging should stay aligned with `klipper.po`.

### `sources/desktop/plasma-workspace/po/lv/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Latvian removable-device notifier applet and action strings.
- **Key symbols/config:** Mount/eject/remove/repair/check states, authorization and busy-device errors, per-device status text, popup filters.
- **Dependencies/integration:** C++ actions/message layer + QML views (`actions/*`, `messageinfo.cpp`, `qml/*`).
- **Risks/study notes:** High operational risk (safe removal workflows); includes fuzzy strings and nuanced “remove vs unmount” terminology that must stay consistent.

### `sources/desktop/plasma-workspace/po/lv/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Latvian digital clock/calendar applet localization.
- **Key symbols/config:** Extensive appearance/date/timezone config, tooltip content, timezone switching, clipboard export formats.
- **Dependencies/integration:** Multiple QML config pages + plugin C++ (`clipboardmenu.cpp`, `timezonemodel.cpp`).
- **Risks/study notes:** Several new offset strings appear untranslated (`msgstr` empty for “hour later/earlier” variants), indicating visible UI gaps.

### `sources/desktop/plasma-workspace/po/lv/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Latvian icon widget applet/system messages.
- **Key symbols/config:** Folder creation/copy failure errors, open containing folder, properties.
- **Dependencies/integration:** `iconapplet.cpp`, `qml/main.qml`.
- **Risks/study notes:** Error messages should preserve path placeholders and quote style for diagnostics.

### `sources/desktop/plasma-workspace/po/lv/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Latvian lock/logout widget strings and action metadata.
- **Key symbols/config:** Action catalog from `data.js` (lock, switch user, shutdown, restart, logout, sleep, hibernate), availability state.
- **Dependencies/integration:** `ConfigGeneral.qml`, `data.js`.
- **Risks/study notes:** Contains fuzzy historical entries; action naming must match session manager terminology across Plasma.

### `sources/desktop/plasma-workspace/po/lv/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Latvian virtual keyboard/input method tray applet text.
- **Key symbols/config:** Configure virtual keyboards, state labels (unavailable/disabled/visible), show-mode toggles.
- **Dependencies/integration:** `qml/main.qml`.
- **Risks/study notes:** Newer mode strings are fuzzy; could cause awkward UX wording.

### `sources/desktop/plasma-workspace/po/lv/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Latvian media controller applet strings.
- **Key symbols/config:** Playback controls, rate display, shuffle/repeat, tooltip interaction hints (middle-click/scroll).
- **Dependencies/integration:** `ExpandedRepresentation.qml`, `main.qml`.
- **Risks/study notes:** Must coordinate terminology with `libkmpris.po`; sign/typography (`−`, `×`) already localized carefully.

### `sources/desktop/plasma-workspace/po/lv/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Latvian notifications applet UI (history, DND, job progress, inline reply, file actions).
- **Key symbols/config:** Rich plural/time-remaining strings, job detail counters, DND schedules, global shortcuts labels.
- **Dependencies/integration:** Many QML components + helper C++ (`fileinfo.cpp`, `filemenu.cpp`, `globalshortcuts.cpp`).
- **Risks/study notes:** High complexity; contains fuzzy updates in job progress format and shortcut labels, so regression risk is non-trivial.

### `sources/desktop/plasma-workspace/po/lv/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Latvian system monitor applet labels/config headings.
- **Key symbols/config:** Appearance/sensor detail pages, “Open System Monitor”.
- **Dependencies/integration:** Applet package QML.
- **Risks/study notes:** Low complexity.

### `sources/desktop/plasma-workspace/po/lv/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Latvian system tray container/app config and popup UI.
- **Key symbols/config:** Item visibility policy matrix, icon sizing/spacing/direction settings, risk warnings when disabling key tray items.
- **Dependencies/integration:** QML config + tray popup representations.
- **Risks/study notes:** Several untranslated/fuzzy/new strings (e.g., quit label, spacing/direction section) suggest partial localization; high visibility impact.

### `sources/desktop/plasma-workspace/po/lv/plasma_containmentactions_applauncher.po`
- **Purpose:** Latvian text for desktop containment “application launcher” action plugin.
- **Key symbols/config:** Config checkbox “show apps by name”, plugin configure title.
- **Dependencies/integration:** `config.ui`, `launch.cpp`.
- **Risks/study notes:** Minimal.

### `sources/desktop/plasma-workspace/po/lv/plasma_containmentactions_contextmenu.po`
- **Purpose:** Latvian strings for containment context menu actions.
- **Key symbols/config:** Show KRunner, open terminal, lock screen, logout screen, display config, action separators/groups.
- **Dependencies/integration:** `menu.cpp`.
- **Risks/study notes:** Small; action labels should remain synchronized with related applets/modules.

### `sources/desktop/plasma-workspace/po/lv/plasma_containmentactions_switchwindow.po`
- **Purpose:** Latvian localization for window-switch containment action plugin.
- **Key symbols/config:** Config modes (all windows, submenu per desktop, current desktop only); menu labels.
- **Dependencies/integration:** `config.ui`, `switch.cpp`.
- **Risks/study notes:** Low complexity; desktop terminology consistency matters.

### `sources/desktop/plasma-workspace/po/lv/plasma_interactiveconsole.po`
- **Purpose:** Latvian strings for Plasma interactive scripting console.
- **Key symbols/config:** Execute/plasma/kwin modes, template usage, load/save/open script, runtime output.
- **Dependencies/integration:** `interactiveconsole.cpp`.
- **Risks/study notes:** Developer-facing tool; error clarity and file-operation wording are key.

### `sources/desktop/plasma-workspace/po/lv/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Latvian strings for lock/login/logout/splash look-and-feel package.
- **Key symbols/config:** Countdown/status messaging for restart/shutdown/logout with update-install variants; firmware/bootloader notices; power action buttons.
- **Dependencies/integration:** QML in `contents/logout/*` and `contents/splash/*`.
- **Risks/study notes:** High visibility and high-stakes actions; includes fuzzy firmware string and some wording mismatches (shutdown/restart update variants) worth review.

### `sources/desktop/plasma-workspace/po/lv/plasma_runner_appstream.po`
- **Purpose:** Latvian KRunner AppStream runner strings for non-installed software discovery.
- **Key symbols/config:** Query hint and “Get %1…” action.
- **Dependencies/integration:** `appstreamrunner.cpp`.
- **Risks/study notes:** Low complexity; terse phrasing must remain clear.

### `sources/desktop/plasma-workspace/po/lv/plasma_runner_baloosearch.po`
- **Purpose:** Latvian file search runner localization.
- **Key symbols/config:** Category buckets (audio/images/videos/docs/etc.), open containing folder.
- **Dependencies/integration:** `baloosearchrunner.cpp`.
- **Risks/study notes:** Category naming consistency with file manager/search UI is important.

### `sources/desktop/plasma-workspace/po/lv/plasma_runner_bookmarksrunner.po`
- **Purpose:** Latvian bookmarks runner text.
- **Key symbols/config:** Query help for matching/listing browser bookmarks.
- **Dependencies/integration:** `bookmarksrunner.cpp`.
- **Risks/study notes:** Very old metadata (2009) may hide outdated style/terminology.

### `sources/desktop/plasma-workspace/po/lv/plasma_runner_calculatorrunner.po`
- **Purpose:** Latvian calculator runner strings.
- **Key symbols/config:** Expression capability description, copy result action, approximation marker.
- **Dependencies/integration:** `calculatorrunner.cpp`.
- **Risks/study notes:** Math symbol coverage is explicit; keep technical accuracy in help text.

### `sources/desktop/plasma-workspace/po/lv/plasma_runner_kill.po`
- **Purpose:** Latvian process-termination runner and config UI.
- **Key symbols/config:** SIGTERM/SIGKILL actions, trigger keyword, sorting modes, process ID output.
- **Dependencies/integration:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`.
- **Risks/study notes:** Safety-critical semantics (“terminate/kill”) must remain precise.

### `sources/desktop/plasma-workspace/po/lv/plasma_runner_locations.po`
- **Purpose:** Latvian runner for local paths, network locations, URLs, and email targets.
- **Key symbols/config:** Open/go to/launch with/send email actions.
- **Dependencies/integration:** `locationrunner.cpp`.
- **Risks/study notes:** Ambiguous location verbs can confuse users; keep action verbs distinct.

### `sources/desktop/plasma-workspace/po/lv/plasma_runner_placesrunner.po`
- **Purpose:** Latvian runner for file manager “Places”.
- **Key symbols/config:** Keyword `places`, list and match descriptions.
- **Dependencies/integration:** `placesrunner.cpp`.
- **Risks/study notes:** Low complexity.

### `sources/desktop/plasma-workspace/po/lv/plasma_runner_recentdocuments.po`
- **Purpose:** Latvian recent documents runner text.
- **Key symbols/config:** Query description and open containing folder action.
- **Dependencies/integration:** `recentdocuments.cpp`.
- **Risks/study notes:** Minor, but should align with other “recent” terminology across launcher/notifications.

### `sources/desktop/plasma-workspace/po/lv/plasma_runner_services.po`
- **Purpose:** Latvian application/service runner strings.
- **Key symbols/config:** Jump-list result composition (`%1 - %2`), name/description match hint.
- **Dependencies/integration:** `servicerunner.cpp`.
- **Risks/study notes:** Placeholder ordering critical for readable combined labels.

### `sources/desktop/plasma-workspace/po/lv/plasma_runner_sessions.po`
- **Purpose:** Latvian runner for session/power commands (logout, shutdown, restart, lock, save session, switch user).
- **Key symbols/config:** Semicolon-separated keyword triggers in Latvian, command descriptions and action labels.
- **Dependencies/integration:** `sessionrunner.cpp`.
- **Risks/study notes:** Command-trigger synonyms determine discoverability; stale/ambiguous synonyms can degrade runner UX.

### `sources/desktop/plasma-workspace/po/lv/plasma_runner_shell.po`
- **Purpose:** Latvian shell command runner text.
- **Key symbols/config:** “Run in terminal window”, generic shell syntax matching hint, run action format.
- **Dependencies/integration:** `shellrunner.cpp`.
- **Risks/study notes:** Security/usability balance depends on concise but clear wording.

### `sources/desktop/plasma-workspace/po/lv/plasma_runner_webshortcuts.po`
- **Purpose:** Latvian web-shortcut runner localization.
- **Key symbols/config:** Template “Search %1 for %2”, DuckDuckGo bang hint, private/incognito search actions.
- **Dependencies/integration:** `webshortcutrunner.cpp`.
- **Risks/study notes:** Search-provider phrasing and privacy mode labels must match browser conventions.

### `sources/desktop/plasma-workspace/po/lv/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Latvian solid-color wallpaper plugin settings text.
- **Key symbols/config:** Color selector label and dialog title.
- **Dependencies/integration:** `contents/ui/config.qml`.
- **Risks/study notes:** Minimal, stable surface.

