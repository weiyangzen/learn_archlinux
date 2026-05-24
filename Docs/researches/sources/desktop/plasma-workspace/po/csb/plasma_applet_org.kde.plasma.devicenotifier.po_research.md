# Research: sources/desktop/plasma-workspace/po/csb/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-012745-641349f3bc83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/csb/kcm_colors.po`
- **Purpose:** Kashubian localization for Plasma Color KCM and color scheme editor/CLI (`plasma-apply-colorscheme`), including QML and `.ui` previews.
- **Important symbols/config:** Heavy use of `msgctxt` for disambiguation (preview labels, hyperlink states); `%1` placeholders in status/error messages; kcfg-related strings for `colorScheme`, `accentColor`, wallpaper accent behavior.
- **Dependencies/integration role:** Tied to `colors.cpp`, `colorssettings.kcfg`, editor dialogs, and `ui/main.qml`; supports both settings UI and command-line flow.
- **Risks:** Many `fuzzy` and empty `msgstr` entries; very old `PO-Revision-Date` (2009) vs 2026 POT means likely stale coverage for new accent-color and install/remove flows.
- **Study notes:** Check placeholder and tooltip accuracy first; validate consistent terminology for “accent”, “selection”, and “titlebar”.

### `sources/desktop/plasma-workspace/po/csb/kcm_componentchooser.po`
- **Purpose:** Localization for default-app selector KCM (browser, email, calendar, terminal, file manager, media apps, map, etc.).
- **Important symbols/config:** Component-specific labels and overlay diagnostics about MIME support; `Other…`, “Configure Manually…”, and warning/status texts.
- **Dependencies/integration role:** Binds to `components/componentchooser*.cpp` and `ui/main.qml`/`ComponentOverlay.qml` for app choice and MIME association UX.
- **Risks:** Many untranslated new strings; stale old translations still present only in obsolete (`#~`) entries.
- **Study notes:** Prioritize MIME warning language and category headings; these are core UX for selecting defaults.

### `sources/desktop/plasma-workspace/po/csb/kcm_fonts.po`
- **Purpose:** Localization for Fonts KCM (font roles, anti-aliasing, hinting, sub-pixel rendering, DPI controls).
- **Important symbols/config:** kcfg labels for font roles (`font`, `fixed`, `menuFont`, etc.); rendering modes (`RGB/BGR`, hinting levels); warnings around tiny/huge fonts and scaling.
- **Dependencies/integration role:** Connected to `kxftconfig.cpp`, `ui/main.qml`, and `FontWidget.qml`; impacts both settings labels and technical guidance tooltips.
- **Risks:** Multiple untranslated help/tooltips and fuzzy strings; critical technical text may fallback to English.
- **Study notes:** Verify translator consistency for rendering terms (“hinting”, “sub-pixel”, “DPI”), since mis-translation can mislead configuration.

### `sources/desktop/plasma-workspace/po/csb/kcm_icons.po`
- **Purpose:** Localization for Icons KCM (theme selection, install/remove/get new).
- **Important symbols/config:** Theme installation/error messages and QML actions (`Install from File…`, remove constraints on active/system themes).
- **Dependencies/integration role:** Used by `main.cpp`, `iconssettingsbase.kcfg`, and `ui/main.qml`.
- **Risks:** Header appears malformed with duplicated `Plural-Forms` tail lines; plus many empty/fuzzy translations. Could trigger parser/tooling issues in strict checks.
- **Study notes:** Fix header integrity first, then fill untranslated install/remove/error strings.

### `sources/desktop/plasma-workspace/po/csb/kcm_style.po`
- **Purpose:** Localization for application style KCM (Qt widget style, icon/menu visibility, toolbar labels, GTK style bridge).
- **Important symbols/config:** kcfg entries (`widgetStyle`, `iconsOnButtons`, toolbar label modes), GTK theme archive strings, configure dialogs.
- **Dependencies/integration role:** Maps to `kcmstyle.cpp`, `gtkpage.cpp`, `stylesettings.kcfg`, `ui/main.qml`, and GTK-style subpage QML.
- **Risks:** New Plasma/GTK wording largely untranslated; style apply failure messages need reliable localization.
- **Study notes:** Harmonize UI wording between “Application style”, “GNOME/GTK Application Style”, and toolbar label options.

### `sources/desktop/plasma-workspace/po/csb/kcminit.po`
- **Purpose:** Localization for `kcminit` startup initializer CLI/help.
- **Important symbols/config:** App name/description and startup module listing options.
- **Dependencies/integration role:** Minimal, tied to `main.cpp` argument/help output.
- **Risks:** Mostly old but stable; low string volume, so gaps are limited.
- **Study notes:** Quick-win file for completion and consistency.

### `sources/desktop/plasma-workspace/po/csb/kfontinst.po`
- **Purpose:** Extensive localization for font installer/manager ecosystem (installer, viewer, printer, KCM, backend errors, Unicode previews).
- **Important symbols/config:** High placeholder/plural density (`%1`, `%2`, HTML-formatted prompts, plural rules); status workflow terms (install/move/enable/disable); Unicode block/script names.
- **Dependencies/integration role:** Spans many modules (`apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `viewpart/*`, `lib/*`), so this PO is central for font UX.
- **Risks:** Large surface with many fuzzy/new strings; technical error texts and confirmation dialogs can become inconsistent; potential mistranslation of security/permission messages.
- **Study notes:** Prioritize operational/error paths and plural correctness; then normalize terminology across KCM and viewer.

### `sources/desktop/plasma-workspace/po/csb/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO slave naming and errors.
- **Important symbols/config:** Root labels (“Applications”, “Programs”) and unknown-folder error.
- **Dependencies/integration role:** Used in virtual filesystem navigation contexts via `kio_applications.cpp`.
- **Risks:** Small file but old revision; low maintenance risk.
- **Study notes:** Ensure folder naming matches current Plasma information architecture.

### `sources/desktop/plasma-workspace/po/csb/klipper.po`
- **Purpose:** Localization for Klipper clipboard manager (config pages, action system, history UI, QR/barcode, editing).
- **Important symbols/config:** Rich UI taxonomy (`General`, `Action Menu`, `Shortcuts`), selection-vs-clipboard semantics, command action placeholders (`%s`, `%0..%9`), history/star behavior.
- **Dependencies/integration role:** Connected to C++ dialogs/config (`configdialog.cpp`, `editactiondialog.cpp`, etc.), KCFG keys, and QML menu/delegate pages.
- **Risks:** Many new explanatory/tooltips untranslated; this can degrade discoverability of nuanced clipboard behavior.
- **Study notes:** Preserve technical meaning of selection/clipboard distinctions; verify action command placeholder descriptions carefully.

### `sources/desktop/plasma-workspace/po/csb/krdb.po`
- **Purpose:** Localization for generated `xrdb`/resource-db comment header.
- **Important symbols/config:** Created-by banner text with `%1` timestamp/version interpolation.
- **Dependencies/integration role:** Used by `krdb.cpp` when writing configuration resources.
- **Risks:** Tiny file, low impact; obsolete guidance text removed from active catalog.
- **Study notes:** Keep comment language coherent with Plasma branding (“KDE Plasma”).

### `sources/desktop/plasma-workspace/po/csb/ksmserver.po`
- **Purpose:** Localization for session manager startup/shutdown/restore messaging.
- **Important symbols/config:** Installation access errors (`No read/write access`), startup failure block, session resource exhaustion notifications.
- **Dependencies/integration role:** Used in `main.cpp`, `logout.cpp`, `server.cpp`; affects core session lifecycle UX.
- **Risks:** Critical-path messages include several untranslated modern strings; poor localization here impacts failure diagnostics.
- **Study notes:** Focus on startup failure and resource exhaustion strings first.

### `sources/desktop/plasma-workspace/po/csb/libkworkspace.po`
- **Purpose:** Localization for display/session listing strings in workspace library.
- **Important symbols/config:** Context-sensitive labels for TTY/X login and composed `%1 (%2)` session display.
- **Dependencies/integration role:** Used by `kdisplaymanager.cpp` to present login/session entries.
- **Risks:** Small set, but context markers (`msgctxt`) must remain precise.
- **Study notes:** Validate punctuation/ellipsis style consistency in context labels.

### `sources/desktop/plasma-workspace/po/csb/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for analog clock applet config and tooltip.
- **Important symbols/config:** Config toggles (`Show seconds hand`, `Show time zone`) and combined time/date tooltip placeholders.
- **Dependencies/integration role:** QML-only integration (`configGeneral.qml`, `main.qml`).
- **Risks:** Minor, but new tooltip string currently untranslated.
- **Study notes:** Straightforward completion candidate.

### `sources/desktop/plasma-workspace/po/csb/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for device notifier applet actions/status/errors (mount/eject/remove/check/repair).
- **Important symbols/config:** Action labels, authorization errors, busy-device diagnostics including pluralized application list `%2`; status microcopy in QML.
- **Dependencies/integration role:** Tied to action classes (`mountaction`, `checkaction`, etc.), `messageinfo.cpp`, and notifier QML representations.
- **Risks:** Safety-critical UX (device removal) has many untranslated/fuzzy strings; mistranslation can cause data-loss-prone misunderstandings.
- **Study notes:** Prioritize “safe remove”, “busy/in use”, and auth-failure wording.

### `sources/desktop/plasma-workspace/po/csb/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for KRunner bookmarks search/list runner.
- **Important symbols/config:** Query placeholder `:q:` and keyword “bookmarks”.
- **Dependencies/integration role:** Used by `bookmarksrunner.cpp` in KRunner matching and help text.
- **Risks:** Low complexity; mostly stable.
- **Study notes:** Ensure keyword translation still aligns with user search habits.

### `sources/desktop/plasma-workspace/po/csb/plasma_runner_calculatorrunner.po`
- **Purpose:** Localization for calculator runner actions and help.
- **Important symbols/config:** “Copy to Clipboard”, supported operators list (`+, -, /, *, !, ^`), approximation label.
- **Dependencies/integration role:** Used by `calculatorrunner.cpp`.
- **Risks:** Some new strings untranslated; operator-help text should remain exact.
- **Study notes:** Keep mathematical terminology concise and unambiguous.

### `sources/desktop/plasma-workspace/po/csb/plasma_runner_locations.po`
- **Purpose:** Localization for file/network/web location runner.
- **Important symbols/config:** Action variants (`Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`).
- **Dependencies/integration role:** Mapped to `locationrunner.cpp` runtime actions.
- **Risks:** Mostly translated, but newer action (“Send email”) is empty.
- **Study notes:** Verify verbs for file vs URL contexts.

### `sources/desktop/plasma-workspace/po/csb/plasma_runner_placesrunner.po`
- **Purpose:** Localization for KRunner “places” provider.
- **Important symbols/config:** Keyword `places`, list/find descriptions with `:q:`.
- **Dependencies/integration role:** Used by `placesrunner.cpp`.
- **Risks:** Very small; appears mostly translated.
- **Study notes:** Confirm translated keyword remains discoverable.

### `sources/desktop/plasma-workspace/po/csb/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recent-documents runner.
- **Important symbols/config:** “Open Containing Folder” action and `:q:` description.
- **Dependencies/integration role:** Used by `recentdocuments.cpp`.
- **Risks:** New action label untranslated.
- **Study notes:** Minimal file; fast to complete.

### `sources/desktop/plasma-workspace/po/csb/plasma_runner_services.po`
- **Purpose:** Localization for app/service runner and jump-list action rendering.
- **Important symbols/config:** Composite result format `%1 - %2`; app name/description matching text.
- **Dependencies/integration role:** Used in `servicerunner.cpp` KRunner results.
- **Risks:** New formatted label untranslated; formatting correctness matters.
- **Study notes:** Ensure `%1/%2` ordering reads naturally in Kashubian.

### `sources/desktop/plasma-workspace/po/csb/plasma_runner_sessions.po`
- **Purpose:** Localization for KRunner session/power commands (logout, shutdown, reboot, lock, save session, switch user).
- **Important symbols/config:** Semicolon-separated keyword triggers in `msgctxt`; command labels and descriptions.
- **Dependencies/integration role:** Consumed by `sessionrunner.cpp` for command matching and action display.
- **Risks:** Keyword localization is functional, not just cosmetic; poor keywords reduce command discoverability.
- **Study notes:** Validate translated keyword sets for practical search behavior.

### `sources/desktop/plasma-workspace/po/csb/plasma_runner_shell.po`
- **Purpose:** Localization for shell command runner.
- **Important symbols/config:** “Run in Terminal Window”, “Run %1”, shell-syntax matching description.
- **Dependencies/integration role:** Used by `shellrunner.cpp`.
- **Risks:** Limited; one key action string recently updated.
- **Study notes:** Keep imperative verbs consistent with other runners.

### `sources/desktop/plasma-workspace/po/csb/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web shortcuts runner (including DuckDuckGo bang support and private/incognito search actions).
- **Important symbols/config:** `Search %1 for %2`, query `:q:` help text, private/incognito action variants.
- **Dependencies/integration role:** Used by `webshortcutrunner.cpp`; integrates with configured web shortcut providers.
- **Risks:** Several modern strings untranslated; search/privacy action labels should be clear and concise.
- **Study notes:** Check consistency between generic web-shortcut phrasing and provider-specific `%1/%2` results.

