# Research: sources/desktop/plasma-workspace/po/si/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-012996-9cc66362fa03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/si/kfontinst.po`
- **Purpose:** Sinhala localization for KDE Font Installer/Manager (`kfontinst`) covering installer, printer, viewer, KCM, backend/KIO errors, Unicode preview metadata.
- **Important symbols/config:** Standard PO header, `Plural-Forms: nplurals=2; plural=(n != 1);`, many `kde-format` entries, many `%1/%2` placeholders, rich-text (`<p>`, `<qt>`, `<i>`, `<b>`) and context markers.
- **Dependencies:** Strings map to `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/FcEngine.cpp`, `viewpart/*`; depends on KDE i18n extraction and runtime formatting.
- **Integration role:** User-facing text for font install/move/delete/enable/disable flows, duplicate scanning, printing, and detailed backend failure reporting.
- **Risks:** Very old translation revision (2009) vs POT 2026; many `fuzzy` entries; some untranslated/English leftovers; punctuation modernization (ellipsis) is partial; high chance of UI inconsistency and mistranslation in critical prompts.
- **Study notes:** Prioritize QA on destructive-action prompts, plural forms, placeholder order, and HTML-tag integrity.

## `sources/desktop/plasma-workspace/po/si/kio_applications.po`
- **Purpose:** Sinhala strings for `kio_applications` virtual location.
- **Important symbols/config:** Minimal catalog (`Applications`, `Programs`, unknown-folder error); standard plural header present though unused.
- **Dependencies:** `kio_applications.cpp` KIO worker UI strings.
- **Integration role:** Labels/errors shown when browsing `applications:/`.
- **Risks:** Sparse catalog, old PO timestamp; low functional risk but missing modernization likely.
- **Study notes:** Quick sync against POT is straightforward due to tiny scope.

## `sources/desktop/plasma-workspace/po/si/klipper.po`
- **Purpose:** Sinhala localization for Klipper clipboard manager (Qt widgets + QML UI + config schema text).
- **Important symbols/config:** Many `@info`, `@action`, `@title` contexts; `klipper.kcfg` option labels/tooltips; regex/action-command editor strings with placeholders and links.
- **Dependencies:** `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.cpp`, multiple QML files.
- **Integration role:** Drives clipboard history UX, action popup behavior, shortcuts/configuration clarity, QR features, starred items.
- **Risks:** Heavy fuzzy/untranslated coverage; multiple blank `msgstr`; old 2009 translation against POT 2026; configuration semantics can be misunderstood if inaccurate.
- **Study notes:** Validate technical terms (selection vs clipboard), regex help text, and safety prompts (clear history/remove starred).

## `sources/desktop/plasma-workspace/po/si/krdb.po`
- **Purpose:** Sinhala localization for `krdb` generated comment/header text.
- **Important symbols/config:** Very small catalog; only current active msgid appears to be generated file header.
- **Dependencies:** `krdb.cpp`.
- **Integration role:** Affects textual comments written into generated config outputs.
- **Risks:** Mostly untranslated; minimal user-visible impact.
- **Study notes:** Keep aligned with upstream wording around Plasma/GTK override guidance.

## `sources/desktop/plasma-workspace/po/si/ksmserver.po`
- **Purpose:** Sinhala strings for Plasma session manager (`ksmserver`) startup, logout, and session restoration resource errors.
- **Important symbols/config:** Rich notification strings with `%1`, `%2`; startup diagnostics and command-line option descriptions.
- **Dependencies:** `logout.cpp`, `main.cpp`, `server.cpp`.
- **Integration role:** Critical session lifecycle messaging (startup failure, logout canceled, restore-resource exhaustion).
- **Risks:** Many empty translations; high severity if users cannot understand session failure reasons.
- **Study notes:** Prioritize complete translation of failure diagnostics and actionable error messages.

## `sources/desktop/plasma-workspace/po/si/libkworkspace.po`
- **Purpose:** Sinhala localization for `libkworkspace` display/session labeling.
- **Important symbols/config:** Context-sensitive labels (`TTY login`, `X login on %1`, `Unused`, `%1 (%2)`).
- **Dependencies:** `kdisplaymanager.cpp`.
- **Integration role:** Session/user display text shown in session-management UIs.
- **Risks:** Minor fuzzies; low volume but context-sensitive phrasing can be ambiguous.
- **Study notes:** Confirm user/session/location ordering remains natural in Sinhala.

## `sources/desktop/plasma-workspace/po/si/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Sinhala strings for Analog Clock applet config and tooltip.
- **Important symbols/config:** `Appearance`, toggles for seconds/time zone, tooltip with `%1/%2`.
- **Dependencies:** QML (`config.qml`, `configGeneral.qml`, `main.qml`).
- **Integration role:** Controls applet settings panel and runtime tooltip readability.
- **Risks:** Several untranslated entries despite very small file.
- **Study notes:** Easy candidate for full completion.

## `sources/desktop/plasma-workspace/po/si/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Sinhala localization for Device Notifier applet and storage actions/status.
- **Important symbols/config:** Action verbs (`Mount`, `Eject`, `Safely remove`, `Try to Fix`), authorization errors, busy-device diagnostics, QML status strings with contexts.
- **Dependencies:** C++ action/message classes + QML representation files.
- **Integration role:** User guidance for removable media lifecycle, including safety-critical remove/unmount flows.
- **Risks:** Many fuzzy/untranslated messages; security/authorization errors may be unclear; plural app-list message partially untranslated.
- **Study notes:** Prioritize clarity for data-loss-risk states (“Don’t unplug yet”, open-file blockers, repair failures).

## `sources/desktop/plasma-workspace/po/si/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Sinhala strings for Lock/Logout applet actions.
- **Important symbols/config:** Action metadata in `data.js` (lock, switch user, shutdown, restart, logout, sleep, hibernate).
- **Dependencies:** QML config + JS action model.
- **Integration role:** Labels/tooltips in power/session applet UI.
- **Risks:** Many untranslated core power actions.
- **Study notes:** High visibility, low volume; complete translation pass is quick and impactful.

## `sources/desktop/plasma-workspace/po/si/plasma_containmentactions_contextmenu.po`
- **Purpose:** Sinhala localization for desktop context-menu containment actions.
- **Important symbols/config:** Entries for KRunner, terminal, lock/logout screen, display config, plugin configuration markers.
- **Dependencies:** `menu.cpp`.
- **Integration role:** Right-click desktop context menu wording.
- **Risks:** Some fuzzies and blanks on common actions.
- **Study notes:** Verify consistency with other session/lock terminology.

## `sources/desktop/plasma-workspace/po/si/plasma_containmentactions_switchwindow.po`
- **Purpose:** Sinhala strings for “switch window” containment action and config UI.
- **Important symbols/config:** Behavior modes (all windows list, submenu per desktop, current desktop only), group labels (`Windows`, `All Desktops`).
- **Dependencies:** `config.ui`, `switch.cpp`.
- **Integration role:** Controls desktop context action for window switching scope.
- **Risks:** Limited fuzzies; moderate impact on discoverability.
- **Study notes:** Ensure “desktop” vs “workspace” terminology is consistent.

## `sources/desktop/plasma-workspace/po/si/plasma_runner_bookmarksrunner.po`
- **Purpose:** Sinhala localization for KRunner bookmarks runner.
- **Important symbols/config:** Trigger keyword `bookmarks`, listing/help text.
- **Dependencies:** `bookmarksrunner.cpp`.
- **Integration role:** Search/help descriptions in KRunner plugin ecosystem.
- **Risks:** Context mismatch (“konqueror” legacy context still present) may cause wording drift.
- **Study notes:** Align terminology to “web browser bookmarks” consistently.

## `sources/desktop/plasma-workspace/po/si/plasma_runner_calculatorrunner.po`
- **Purpose:** Sinhala strings for calculator runner.
- **Important symbols/config:** Command/action label (`Copy to Clipboard`), parser help mentioning operators (`+, -, /, *, !, ^`), approximation indicator.
- **Dependencies:** `calculatorrunner.cpp`.
- **Integration role:** KRunner math evaluation UX and result actions.
- **Risks:** Some untranslated strings and older operator docs in previous translations.
- **Study notes:** Validate math-notation clarity and command naming.

## `sources/desktop/plasma-workspace/po/si/plasma_runner_locations.po`
- **Purpose:** Sinhala localization for location/file/URL runner.
- **Important symbols/config:** Actions (`Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`).
- **Dependencies:** `locationrunner.cpp`.
- **Integration role:** KRunner results for local/network/web paths and mail addresses.
- **Risks:** Description/action strings partly untranslated.
- **Study notes:** Check placeholder grammar for Sinhala sentence order.

## `sources/desktop/plasma-workspace/po/si/plasma_runner_placesrunner.po`
- **Purpose:** Sinhala strings for “places” runner (file manager locations).
- **Important symbols/config:** Keyword `places`, listing/help lines.
- **Dependencies:** `placesrunner.cpp`.
- **Integration role:** KRunner integration with Dolphin/Places locations.
- **Risks:** Low volume; untranslated keyword/help reduces discoverability.
- **Study notes:** Confirm keyword strategy (possibly keep English trigger plus localized description).

## `sources/desktop/plasma-workspace/po/si/plasma_runner_recentdocuments.po`
- **Purpose:** Sinhala localization for recent documents runner.
- **Important symbols/config:** Action `Open Containing Folder`, query-help description.
- **Dependencies:** `recentdocuments.cpp`.
- **Integration role:** KRunner retrieval of recent files.
- **Risks:** Main strings untranslated; small but user-visible.
- **Study notes:** Ensure phrasing distinguishes “recently used” vs “recently modified”.

## `sources/desktop/plasma-workspace/po/si/plasma_runner_sessions.po`
- **Purpose:** Sinhala strings for KRunner session/power commands.
- **Important symbols/config:** Semicolon-separated keyword triggers (`logout;log out`, `shutdown;...`, `lock;lock screen`, etc.), command labels (`Log Out`, `Shut Down`, `Restart`, `Switch User`).
- **Dependencies:** `sessionrunner.cpp`.
- **Integration role:** Natural-language command entry points to session/power actions.
- **Risks:** Some fuzzy/blank translations on high-impact commands; trigger keywords may need careful localization policy.
- **Study notes:** Preserve functional trigger syntax exactly; avoid whitespace/semicolon errors.

## `sources/desktop/plasma-workspace/po/si/plasma_runner_shell.po`
- **Purpose:** Sinhala localization for shell command runner.
- **Important symbols/config:** `Run in Terminal Window`, matcher description, result action `Run %1`.
- **Dependencies:** `shellrunner.cpp`.
- **Integration role:** KRunner shell execution pathway messaging.
- **Risks:** Untranslated safety-relevant action text (“Run in Terminal”).
- **Study notes:** Keep imperative verbs concise and unambiguous.

## `sources/desktop/plasma-workspace/po/si/plasma_runner_webshortcuts.po`
- **Purpose:** Sinhala strings for web-shortcuts runner (including DuckDuckGo bangs/private mode).
- **Important symbols/config:** Template `Search %1 for %2`, generic help text, private/incognito alternatives.
- **Dependencies:** `webshortcutrunner.cpp`.
- **Integration role:** KRunner mediated web search and shortcut providers.
- **Risks:** Mostly untranslated newer features; privacy-mode labels may be inconsistent.
- **Study notes:** Verify `%1/%2` placement and consistent translation of “private/incognito”.

## `sources/desktop/plasma-workspace/po/si/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Sinhala localization for image wallpaper plugin, slideshow config, CLI wallpaper apply tool, and file-manager “Set as Wallpaper” actions.
- **Important symbols/config:** Extensive QML config vocabulary (positioning modes, dynamic wallpaper switching policies, intervals, folder/image management), CLI diagnostics (`plasma-apply-wallpaperimage.cpp`) with errors/success messages.
- **Dependencies:** QML UI, C++ backend/plugin, file item action plugin.
- **Integration role:** Desktop/lockscreen wallpaper management UX and automation feedback.
- **Risks:** Large number of untranslated/fuzzy strings; many new 2026 features (dynamic wallpapers/day-night) likely not localized; error strings include technical details requiring precise translation.
- **Study notes:** Prioritize configuration labels, destructive/remove actions, and CLI error messages with placeholders.

## `sources/desktop/plasma-workspace/po/si/soliduiserver.po`
- **Purpose:** Sinhala localization for Solid UI server device-auth prompt.
- **Important symbols/config:** Password-required access prompt with `%1`.
- **Dependencies:** `soliduiserver.cpp`.
- **Integration role:** Security prompt shown for protected device access.
- **Risks:** Small scope; active string is translated, but legacy entries indicate older flow changes.
- **Study notes:** Verify tone/politeness and placeholder placement in authentication dialogs.

## Cross-file observations
- **Overall state:** Most PO files have **2009 revision dates** but **2025–2026 POT creation dates**, indicating significant drift.
- **Common risks:** `fuzzy` entries, blank `msgstr`, and occasional English leftovers in plural branches.
- **Recommended study pass:** 1) high-risk system/device/session flows, 2) high-frequency applets/runners, 3) low-volume cleanup files.

