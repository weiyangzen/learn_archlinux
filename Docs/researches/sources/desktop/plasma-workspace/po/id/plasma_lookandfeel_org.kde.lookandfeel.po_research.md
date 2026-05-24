# Research: sources/desktop/plasma-workspace/po/id/plasma_lookandfeel_org.kde.lookandfeel.po

Source group: `group-012838-e0cdead591d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/id/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Indonesian localization for Plasma look-and-feel UI, mainly logout/restart/shutdown flows and splash tagline.
- **Important symbols/config:** Plural pairs (`msgid`/`msgid_plural`) with `%1`; keyboard accelerators via `&`; context via `msgctxt`; `Plural-Forms: nplurals=2`.
- **Dependencies:** Strings mapped to `contents/logout/Logout.qml` and `contents/splash/Splash.qml`.
- **Integration role:** Supplies user-facing text for session-exit countdowns, firmware/boot options, and action buttons.
- **Risks:** Contains `fuzzy` entries (UEFI/boot-target lines) and many obsolete (`#~`) old strings; possible quality drift versus newer source text.
- **Study notes:** Prioritize reviewing fuzzy translations and accelerator consistency across destructive actions (`Restart`, `Shut Down`, `Log Out`).

### `sources/desktop/plasma-workspace/po/id/plasma_runner_appstream.po`
- **Purpose:** Localization for KRunner AppStream runner (discover/install non-installed components).
- **Important symbols/config:** Query token `:q:` and `%1` placeholder in “Get %1…”.
- **Dependencies:** `appstreamrunner.cpp`.
- **Integration role:** Text shown in KRunner for software discovery actions.
- **Risks:** PO revision is old (2022) vs newer POT; terminology may be stale.
- **Study notes:** Verify whether “Get %1…” tone aligns with current Indonesian UX vocabulary (install/acquire wording).

### `sources/desktop/plasma-workspace/po/id/plasma_runner_baloosearch.po`
- **Purpose:** Localization for Baloo-backed file/content search runner.
- **Important symbols/config:** Category labels (Audio, Images, Videos, etc.); translator metadata placeholders.
- **Dependencies:** `baloosearchrunner.cpp` and Baloo indexing backend.
- **Integration role:** Names actions/categories in KRunner search results.
- **Risks:** `File Search` is untranslated (`msgstr ""`); mixed terminology (“Folder Konten”) may be awkward.
- **Study notes:** Check consistency with other runners for “Open Containing Folder” and category nouns.

### `sources/desktop/plasma-workspace/po/id/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for browser bookmarks search/list runner.
- **Important symbols/config:** Reused keyword `bookmarks` in different contexts; query token `:q:`.
- **Dependencies:** `bookmarksrunner.cpp` and browser bookmark providers.
- **Integration role:** Enables Indonesian prompts for listing/finding bookmarks in KRunner.
- **Risks:** Very old revision (2019) against newer POT; potential mismatch with modern KRunner phrasing.
- **Study notes:** Confirm “markah” remains preferred term in current Indonesian KDE glossary.

### `sources/desktop/plasma-workspace/po/id/plasma_runner_calculatorrunner.po`
- **Purpose:** Localization for calculator runner outputs and hints.
- **Important symbols/config:** Math-symbol description (`+, -, /, *, !, ^`), “Approximation” context label.
- **Dependencies:** `calculatorrunner.cpp`.
- **Integration role:** User guidance and result actions (copy-to-clipboard) in KRunner math queries.
- **Risks:** Minor linguistic quality issues/typos in explanatory sentence can reduce clarity.
- **Study notes:** Validate technical readability of math-function hint and consistency of “clipboard” term.

### `sources/desktop/plasma-workspace/po/id/plasma_runner_kill.po`
- **Purpose:** Localization for process-termination runner and its config UI.
- **Important symbols/config:** Actions `SIGTERM`/`SIGKILL`; trigger word `kill`; sort options (`CPU usage`, inverted, none).
- **Dependencies:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`.
- **Integration role:** Provides text for terminating apps/processes via KRunner and config module labels/tooltips.
- **Risks:** Tone inconsistency (“Tewaskan” vs neutral technical wording), and unclear tooltip translation may mislead.
- **Study notes:** Recheck safety-critical wording for destructive actions and clarity of config descriptions.

### `sources/desktop/plasma-workspace/po/id/plasma_runner_locations.po`
- **Purpose:** Localization for location/path runner (local paths, network locations, URLs, email targets).
- **Important symbols/config:** Action templates (`Open %1`, `Go to %1`, `Send email to %1`, `Launch with %1`).
- **Dependencies:** `locationrunner.cpp`.
- **Integration role:** KRunner action labels for path/location resolution.
- **Risks:** Older translation (2019) may not match newer source semantics.
- **Study notes:** Validate terminology for “path” and naturalness of imperative action verbs.

### `sources/desktop/plasma-workspace/po/id/plasma_runner_placesrunner.po`
- **Purpose:** Localization for Places runner (file-manager places).
- **Important symbols/config:** Keyword `places`; query token `:q:`.
- **Dependencies:** `placesrunner.cpp`.
- **Integration role:** KRunner listing/filtering of bookmarked file-manager locations.
- **Risks:** Old PO revision; command phrasing may be dated.
- **Study notes:** Ensure translation of keyword-trigger text remains discoverable to Indonesian users.

### `sources/desktop/plasma-workspace/po/id/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recent-documents runner.
- **Important symbols/config:** Query token `:q:` and folder-opening action label.
- **Dependencies:** `recentdocuments.cpp`.
- **Integration role:** Displays recent file match actions in KRunner.
- **Risks:** Limited string set means any mistranslation has high visible impact.
- **Study notes:** Keep “recent” wording aligned with KDE-wide Indonesian terminology.

### `sources/desktop/plasma-workspace/po/id/plasma_runner_services.po`
- **Purpose:** Localization for application/service runner.
- **Important symbols/config:** Jump-list format string `%1 - %2` reordered in translation (`%2 - %1`).
- **Dependencies:** `servicerunner.cpp`.
- **Integration role:** App search and action labels in KRunner.
- **Risks:** Old PO revision; reordered placeholders are valid but should be rechecked for readability.
- **Study notes:** Confirm app-discovery phrasing and whether “System Settings” legacy strings should stay obsolete.

### `sources/desktop/plasma-workspace/po/id/plasma_runner_sessions.po`
- **Purpose:** Localization for session-control runner (logout, shutdown, reboot, lock, save session, switch user).
- **Important symbols/config:** Semicolon-separated keyword triggers in `msgctxt` (no whitespace rule is explicit); command labels.
- **Dependencies:** `sessionrunner.cpp` and session management components.
- **Integration role:** Maps typed commands/aliases to session actions in KRunner.
- **Risks:** `fuzzy` entries on updated keyword sets and switching-session text; incorrect keyword translation can break discoverability.
- **Study notes:** Verify trigger tokens are concise, searchable, and semicolon formatting remains exact.

### `sources/desktop/plasma-workspace/po/id/plasma_runner_shell.po`
- **Purpose:** Localization for shell-command runner.
- **Important symbols/config:** `Run in Terminal Window`, `Run %1`, and `:q:` query syntax help.
- **Dependencies:** `shellrunner.cpp`.
- **Integration role:** User-facing labels for command execution from KRunner.
- **Risks:** Old translation; shell-syntax explanation should remain precise.
- **Study notes:** Ensure wording does not imply unsafe privilege changes (legacy removed strings mention run-as-user).

### `sources/desktop/plasma-workspace/po/id/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web shortcut/bang-search runner.
- **Important symbols/config:** `Search %1 for %2`; private/incognito variants; `:q:` token.
- **Dependencies:** `webshortcutrunner.cpp` and configured web shortcuts.
- **Integration role:** Constructs search action labels opened in browser contexts.
- **Risks:** Old PO revision and browser-mode terminology drift (“private” vs “incognito” nuance).
- **Study notes:** Check consistency with browser UI terms commonly used in Indonesian.

### `sources/desktop/plasma-workspace/po/id/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Localization for solid-color wallpaper plugin config.
- **Important symbols/config:** Minimal labels (`Color:`, `Select Background Color`).
- **Dependencies:** `contents/ui/config.qml`.
- **Integration role:** Provides localized controls in wallpaper settings.
- **Risks:** Small file, but label consistency with image wallpaper plugin matters.
- **Study notes:** Keep “background color” translation identical across wallpaper modules.

### `sources/desktop/plasma-workspace/po/id/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large localization set for image/slideshow wallpaper plugin plus CLI helper (`plasma-apply-wallpaperimage`).
- **Important symbols/config:** Positioning modes; dynamic wallpaper switching modes; `%1` placeholders; pluralized time intervals; KUIT `<nl/>`; action contexts (`Desktop`, `Lockscreen`, `Both`).
- **Dependencies:** QML config/delegate/slideshow files, `plasma-apply-wallpaperimage.cpp`, backend/action plugins.
- **Integration role:** End-to-end text for wallpaper selection, slideshow management, and command-line wallpaper application.
- **Risks:** Several untranslated or fuzzy newer strings (dynamic wallpaper options, select-all controls, configure button); high user-visible surface.
- **Study notes:** Prioritize completion of empty `msgstr`, verify punctuation/quotes in error strings, and keep lockscreen/desktop action terms consistent.

### `sources/desktop/plasma-workspace/po/id/plasmashell.po`
- **Purpose:** Core Plasma Shell localization (startup messages, banners, OSD, panel/desktop actions, CLI options, error dialogs).
- **Important symbols/config:** Extensive `%1/%2` placeholders, contextual labels (`@action`, `@info`, etc.), one untranslated `%1%` OSD entry.
- **Dependencies:** `desktopview.cpp`, `main.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`, QML items, notifier/userfeedback files.
- **Integration role:** Defines much of the shell’s visible Indonesian UI and runtime notices.
- **Risks:** Very broad impact; some translations appear malformed (e.g., beta labels missing version text), and stale/fuzzy content can degrade UX.
- **Study notes:** Audit high-frequency strings first (OSD, panel actions, startup/failure dialogs), then preview-banner and hardware-warning texts.

### `sources/desktop/plasma-workspace/po/id/plasmashellprivateplugin.po`
- **Purpose:** Localization for private shell plugin components (calendar, widget explorer, session settings, timezone selector, compatibility notices).
- **Important symbols/config:** Plural event strings, category taxonomy, kcfg labels/whatsthis text, widget compatibility warnings with version placeholders.
- **Dependencies:** Multiple C++/QML modules under battery/calendar/sessionsprivate/shellprivate/timezoneselector.
- **Integration role:** Powers supporting UI text used by widgets explorer, calendar popups, timezone picker, and internal settings.
- **Risks:** Notable quality issues: singular `%1 event` translation loses placeholder, several fuzzy compatibility/category entries.
- **Study notes:** Re-validate plural forms and placeholder retention; review terminology consistency for widget lifecycle/install filters.

### `sources/desktop/plasma-workspace/po/id/plasmawindowed.po`
- **Purpose:** Localization for Plasma Windowed launcher (run plasmoids in standalone windows).
- **Important symbols/config:** CLI option/help strings; `%1` close action label.
- **Dependencies:** `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Integration role:** User-facing text for standalone plasmoid execution mode and arguments.
- **Risks:** Small but command-line help must stay exact to avoid misuse.
- **Study notes:** Confirm technical terms (“shell plugin”, “plasmoid arguments”) are understandable and consistent with other KDE CLI texts.

### `sources/desktop/plasma-workspace/po/id/session-shortcuts-kded.po`
- **Purpose:** Localization for session-management global shortcut daemon actions.
- **Important symbols/config:** Action names including “without confirmation” variants.
- **Dependencies:** `main.cpp` in `session-shortcuts-kded`.
- **Integration role:** Appears in shortcut configuration and invoked actions for logout/power operations.
- **Risks:** Wording precision matters for destructive no-confirmation actions.
- **Study notes:** Ensure imperative labels clearly distinguish confirmed vs immediate actions.

### `sources/desktop/plasma-workspace/po/id/soliduiserver.po`
- **Purpose:** Localization for Solid UI server prompt when a device/resource requires a password.
- **Important symbols/config:** `%1` device/resource placeholder.
- **Dependencies:** `soliduiserver.cpp` and Solid hardware integration stack.
- **Integration role:** Authentication prompt text for accessing protected devices.
- **Risks:** Older translation may still be fine, but password prompt clarity is security-relevant.
- **Study notes:** Confirm tone is direct and unambiguous; keep “password” term aligned with KDE security dialogs.

