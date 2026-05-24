# Research: sources/desktop/plasma-workspace/po/or/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-012933-7572501a42a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/or/kcm_autostart.po`
- **Purpose:** Oriya localization for Plasma Autostart KCM (apps/scripts on login/logout/pre-start).
- **Important symbols/config:** `autostartmodel.cpp` path/readability validation errors; `unit.cpp` runtime states (`Running`, `Starting`, `Failed`) and journal/systemd error strings; QML actions for Add/Remove/Start/Stop.
- **Dependencies indicated by strings:** Systemd units, journal log loading, QML UI pages (`ui/main.qml`, `ui/entry.qml`), executable-bit checks for scripts.
- **Integration role:** User-facing text for managing autostart entries and controlling active units from System Settings.
- **Risks:** Many untranslated `msgstr ""`; old `PO-Revision-Date` (2009) vs very new POT entries (2025) suggests major localization drift.
- **Study notes:** Several entries are marked `fuzzy`, so wording may be outdated or semantically stale.

## FILE: `sources/desktop/plasma-workspace/po/or/kcm_colors.po`
- **Purpose:** Localization for Plasma color-scheme KCM, color editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorssettings.kcfg` keys (`colorScheme`, `accentColor`, wallpaper-derived accent); many editor UI strings for sets/effects/contrast; CLI status/error outputs for applying schemes/accent.
- **Dependencies indicated by strings:** Qt/KConfig, editor dialogs (`scmeditordialog`, `scmeditorcolors`, effects/options UIs), file install/download paths, wallpaper accent integration.
- **Integration role:** Covers both GUI workflow (select/edit/install/remove schemes) and automation/CLI use in current session.
- **Risks:** Very large untranslated surface; warnings/constraints (contrast <15%, read-only scheme, invalid files) may not be visible to Oriya users.
- **Study notes:** Good map of feature breadth: filtering light/dark schemes, accent source modes, install/get-new flows, deletion constraints.

## FILE: `sources/desktop/plasma-workspace/po/or/kcm_componentchooser.po`
- **Purpose:** Localization for default-app chooser KCM (browser, mail, PDF, terminal, etc.).
- **Important symbols/config:** Per-component selectors in `components/componentchooser*.cpp`; MIME capability warnings and override actions in `ComponentOverlay.qml`.
- **Dependencies indicated by strings:** MIME associations, app model, QML grouped categories (Internet/Multimedia/Documents/Utilities/Map).
- **Integration role:** UI bridge for setting system default handlers and resolving incomplete MIME support.
- **Risks:** Untranslated warning/detail strings can hide correctness issues when chosen app does not advertise needed MIME types.
- **Study notes:** Presence of “Force All to Open in %1” indicates explicit override path beyond advertised support.

## FILE: `sources/desktop/plasma-workspace/po/or/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM + launch-feedback subdialog + `plasma-apply-cursortheme`.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), launch feedback timeout settings, install/download/overwrite theme flows.
- **Dependencies indicated by strings:** Theme archives (`*.tar.gz`, `*.tar.bz2`), per-session apply tool, XCursor size availability.
- **Integration role:** Manages pointer look and launch animations; exposes CLI for scripted session changes.
- **Risks:** Restart-required messages are critical; if untranslated, users may think setting failed.
- **Study notes:** Distinguishes active/system theme deletion restrictions in delegate tooltips.

## FILE: `sources/desktop/plasma-workspace/po/or/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and apply CLI.
- **Important symbols/config:** `desktopthemesettings.kcfg` current style name; install/remove results in `kcm.cpp`; theme filtering (all/light/dark/color-scheme-compatible).
- **Dependencies indicated by strings:** Theme archive install (`zip/tar.*`), session apply utility `plasma-apply-desktoptheme`.
- **Integration role:** User chooses Plasma visual style with safe deletion rules and optional editing path.
- **Risks:** Critical failure strings (“Theme installation failed”, remove failure reason) mostly untranslated.
- **Study notes:** “Follows color scheme” suggests dynamic style adaptation support in UI.

## FILE: `sources/desktop/plasma-workspace/po/or/kcm_fonts.po`
- **Purpose:** Localization for font settings KCM (font families + rendering/hinting/DPI).
- **Important symbols/config:** `fontssettings.kcfg` font roles; `fontsaasettingsbase.kcfg` forced DPI on X11; enums in `kxftconfig.cpp` for subpixel/hinting.
- **Dependencies indicated by strings:** Qt/QML UI, X11 DPI path, anti-aliasing/hinting/subpixel rendering concepts.
- **Integration role:** Central text-rendering control for Plasma apps; warns users about scaling vs extreme font sizes.
- **Risks:** Advisory and safety messages (too small/large fonts, display typefaces) are untranslated, reducing usability.
- **Study notes:** Explicitly encourages global scale instead of abusing font sizes, indicating intended UX path.

## FILE: `sources/desktop/plasma-workspace/po/or/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM.
- **Important symbols/config:** `iconssettingsbase.kcfg` current icon theme; install/download/archive validation messages in `main.cpp`.
- **Dependencies indicated by strings:** Theme archive extraction/install pipeline; QML management actions (install/get new/remove).
- **Integration role:** Theme selection and package installation for system iconography.
- **Risks:** Partial-install warning and invalid archive errors are untranslated.
- **Study notes:** Deletion protection distinguishes active vs system-installed themes.

## FILE: `sources/desktop/plasma-workspace/po/or/kcm_style.po`
- **Purpose:** Localization for application widget style KCM (Qt style + GTK style bridge).
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, icon/menu toggles, toolbar label policies); GTK archive validation in `gtkpage.cpp`.
- **Dependencies indicated by strings:** Style preview UI, style config dialogs, GTK theme install/get-new workflow.
- **Integration role:** Harmonizes application style preferences across Qt and GNOME/GTK apps.
- **Risks:** Apply failure and “error loading configuration dialog” strings untranslated; could hide broken style plugin states.
- **Study notes:** `EffectSettingsPopup.qml` centralizes icon/menu/toolbar text behavior controls.

## FILE: `sources/desktop/plasma-workspace/po/or/kcminit.po`
- **Purpose:** Localization for `kcminit` startup initializer CLI.
- **Important symbols/config:** Options to list startup modules and run a specific config module.
- **Dependencies indicated by strings:** Control modules run during session startup.
- **Integration role:** Internal startup orchestration tool with minimal user-facing surface.
- **Risks:** Mostly untranslated but low UI exposure; impact mainly CLI diagnostics/help text.
- **Study notes:** Small, stable catalog; good candidate for quick completion.

## FILE: `sources/desktop/plasma-workspace/po/or/kfontinst.po`
- **Purpose:** Localization for KDE Font Installer/Viewer/Printer and font-management KCM.
- **Important symbols/config:** Install scope choice (Personal/System), duplicate scan flows, group operations, backend job states/errors, Unicode preview metadata.
- **Dependencies indicated by strings:** KIO font backend (`KioFonts`), daemon/backends, file operations, preview engine (`FcEngine`), Unicode blocks/scripts.
- **Integration role:** Full font lifecycle management: install, enable/disable, move, group, print, inspect glyphs.
- **Risks:** Huge untranslated error/confirmation surface around destructive actions (delete/move/disable) and backend failures.
- **Study notes:** Rich operational taxonomy in `JobRunner` messages is useful for tracing backend state machine behavior.

## FILE: `sources/desktop/plasma-workspace/po/or/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO virtual directory labels/errors.
- **Important symbols/config:** “Applications/Programs” naming and unknown folder error.
- **Dependencies indicated by strings:** KIO slave for app-menu directory exposure.
- **Integration role:** Affects file-manager and launcher views that browse application entries.
- **Risks:** Small file; untranslated core labels still user-visible in navigation contexts.
- **Study notes:** Minimal but foundational terminology file.

## FILE: `sources/desktop/plasma-workspace/po/or/klipper.po`
- **Purpose:** Localization for Klipper clipboard manager (history, actions, QR, editing).
- **Important symbols/config:** `klipper.kcfg` behavior toggles (history persistence, clipboard-selection sync, image handling, action menu timeout/size); action/command edit dialogs use regex capture substitutions.
- **Dependencies indicated by strings:** Clipboard history model, QAction menus/shortcuts, QML popup/delegates, URL/MIME action engine.
- **Integration role:** High-frequency desktop component controlling copy/paste behavior and automated actions.
- **Risks:** Large untranslated guidance/tooltips may cause misconfiguration, especially around selection vs clipboard semantics and destructive clear/remove actions.
- **Study notes:** Strong configurability surface; regex/action-command model is a key advanced feature.

## FILE: `sources/desktop/plasma-workspace/po/or/krdb.po`
- **Purpose:** Localization for small `krdb` generated header text.
- **Important symbols/config:** Template line “created by KDE Plasma, %1”.
- **Dependencies indicated by strings:** Resource database generation step.
- **Integration role:** Minor metadata output during environment/style propagation.
- **Risks:** Minimal functional risk due tiny catalog.
- **Study notes:** Effectively a one-string file.

## FILE: `sources/desktop/plasma-workspace/po/or/ksmserver.po`
- **Purpose:** Localization for Plasma session manager (`ksmserver`) startup/logout/session restoration messages.
- **Important symbols/config:** startup access checks (`No read/write access`), XSMP/session flags, logout cancellation, resource exhaustion notifications.
- **Dependencies indicated by strings:** Session management protocol, lock-screen mode flags, restoration/resource accounting.
- **Integration role:** Core session lifecycle feedback and failure diagnostics.
- **Risks:** Untranslated fatal startup/session errors reduce recoverability for affected users.
- **Study notes:** New strings about “session resources exhausted” indicate modern defensive handling against misbehaving apps.

## FILE: `sources/desktop/plasma-workspace/po/or/libkworkspace.po`
- **Purpose:** Localization for display/session description formatting in `libkworkspace`.
- **Important symbols/config:** TTY/X login descriptors and composed labels (`%1 (%2)`).
- **Dependencies indicated by strings:** Display manager/session enumeration.
- **Integration role:** Used where sessions/logins are listed or identified.
- **Risks:** Small but visible terminology file; untranslated “Unused/remote host” text.
- **Study notes:** Formatting strings imply multi-source session labeling logic.

## FILE: `sources/desktop/plasma-workspace/po/or/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for Analog Clock plasmoid.
- **Important symbols/config:** Appearance config: seconds hand, timezone display; tooltip format with current time/date.
- **Dependencies indicated by strings:** QML config and main applet UI.
- **Integration role:** Desktop widget settings and hover feedback.
- **Risks:** Mostly harmless, but tooltip/config untranslated impacts polish.
- **Study notes:** Tiny catalog, straightforward completion target.

## FILE: `sources/desktop/plasma-workspace/po/or/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for Device Notifier plasmoid (mount/eject/remove/repair/check).
- **Important symbols/config:** Action labels (`Mount`, `Safely remove`, `Check for Errors`), status phases (`Checking…`, `Repairing…`, `Accessing…`), error/auth messages.
- **Dependencies indicated by strings:** Storage access APIs, filesystem check/repair path, app-blocking unmount detection, QML full/compact representations.
- **Integration role:** Primary UX for removable media lifecycle and safety.
- **Risks:** Safety-critical strings (“Don’t unplug yet…”, authorization/errors) untranslated can cause data-loss mistakes.
- **Study notes:** Distinguishes removable/non-removable/all device views and batch “Remove All”.

## FILE: `sources/desktop/plasma-workspace/po/or/plasma_runner_locations.po`
- **Purpose:** Localization for KRunner locations runner.
- **Important symbols/config:** Match description for local/network/web paths; actions `Open`, `Launch with`, `Go to`, `Send email`.
- **Dependencies indicated by strings:** KRunner query token `:q:`, URI/file handling and app launching.
- **Integration role:** Quick-open/navigation provider in global search.
- **Risks:** Small but user-facing action phrasing currently untranslated.
- **Study notes:** Covers multiple target types (file path, URL, mailto).

## FILE: `sources/desktop/plasma-workspace/po/or/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for KRunner recent-documents runner.
- **Important symbols/config:** Search description and `Open Containing Folder` action.
- **Dependencies indicated by strings:** Recent-documents index and filesystem open actions.
- **Integration role:** Retrieval path for recently used files in launcher/search.
- **Risks:** Minimal; two key strings still untranslated.
- **Study notes:** Very small module.

## FILE: `sources/desktop/plasma-workspace/po/or/plasma_runner_sessions.po`
- **Purpose:** Localization for KRunner session/power commands.
- **Important symbols/config:** Trigger keywords (`logout`, `shutdown`, `restart`, `lock`, `save session`, `switch user`) and command labels.
- **Dependencies indicated by strings:** Session manager and power actions.
- **Integration role:** Natural-language command surface for session control.
- **Risks:** Untranslated keywords can reduce discoverability in Oriya input scenarios.
- **Study notes:** Keyword lists are semicolon-delimited and whitespace-sensitive.

## FILE: `sources/desktop/plasma-workspace/po/or/plasma_runner_shell.po`
- **Purpose:** Localization for KRunner shell-command runner.
- **Important symbols/config:** `Run in Terminal Window`, `Run %1`, and syntax description for shell-style matching.
- **Dependencies indicated by strings:** KRunner command matching + terminal invocation.
- **Integration role:** Fast command execution from launcher.
- **Risks:** Untranslated command-action strings reduce clarity in high-risk execution context.
- **Study notes:** Small, high-impact runner.

## FILE: `sources/desktop/plasma-workspace/po/or/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for KRunner web shortcuts/bang search runner.
- **Important symbols/config:** `Search %1 for %2`, private/incognito variants, DuckDuckGo bang syntax hint.
- **Dependencies indicated by strings:** Browser integration and web shortcut providers.
- **Integration role:** Routes launcher queries into configured web engines.
- **Risks:** Untranslated private/incognito labels may obscure privacy-sensitive choice.
- **Study notes:** Supports multiple render paths for same query action.

## FILE: `sources/desktop/plasma-workspace/po/or/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Localization for image/slideshow wallpaper plugin and wallpaper-apply CLI.
- **Important symbols/config:** Positioning modes, dynamic wallpaper switching policies (style/day-night), slideshow order/interval/folders, “set as wallpaper” file action plugin.
- **Dependencies indicated by strings:** QML config UIs, wallpaper KPackage/image paths, DBus apply operations, lockscreen config file access.
- **Integration role:** End-user wallpaper management plus command-line/scriptable wallpaper changes.
- **Risks:** Error strings for invalid fill mode, stray quote in filename, and apply failures are untranslated; may block troubleshooting.
- **Study notes:** Includes both desktop and lockscreen targeting (`Desktop`, `Lockscreen`, `Both`).

## FILE: `sources/desktop/plasma-workspace/po/or/soliduiserver.po`
- **Purpose:** Localization for Solid UI server password prompt when accessing protected devices/resources.
- **Important symbols/config:** Single prompt string requesting password for `%1`.
- **Dependencies indicated by strings:** Solid hardware/storage access authorization flow.
- **Integration role:** Security prompt text in device-access path.
- **Risks:** Untranslated auth prompt can confuse credential requests.
- **Study notes:** Tiny catalog with high-context importance (security UX).

