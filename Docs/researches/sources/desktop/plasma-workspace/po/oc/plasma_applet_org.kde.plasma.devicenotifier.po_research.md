# Research: sources/desktop/plasma-workspace/po/oc/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-012932-c94fa18d683b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/oc/kcm_colors.po`
- **Purpose:** Occitan localization for Plasma Color Settings KCM, color-scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorssettings.kcfg` keys (`colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper`); many UI contexts (`color-kcm-preview`, `color-sets`); install/remove/import scheme flows.
- **Dependencies:** KDE i18n (`kde-format`), KCM C++/QML, `.ui` forms, CLI argument/help text.
- **Integration role:** Supplies user-visible strings for color preview labels, editor dialogs, scheme installation errors, and accent-color selection modes.
- **Risks:** Large number of empty/fuzzy entries; very old `PO-Revision-Date` (2008) vs POT 2026 implies heavy English fallback and inconsistent UX; short contextual tokens (`a`, `i`, `!`, `+`) are easy to mistranslate if context ignored.
- **Study notes:** Prioritize translating error/status messages and new accent-color workflow; validate tooltip/context-specific strings before bulk translation.

## `sources/desktop/plasma-workspace/po/oc/kcm_componentchooser.po`
- **Purpose:** Occitan strings for default-application chooser KCM (browser, email, PDF, terminal, etc.).
- **Important symbols/config:** Component chooser categories in `ui/main.qml` (Internet/Multimedia/Documents/Utilities/Map); overlay actions (`Open All in %1`, `Force All to Open in %1`, manual config).
- **Dependencies:** MIME association logic in component chooser backend + QML frontend.
- **Integration role:** Text shown while assigning preferred apps and warning when selected app lacks advertised MIME support.
- **Risks:** Most strings untranslated; MIME-warning strings are high-impact for correctness and user trust.
- **Study notes:** Translate category labels and warning/action buttons first; keep MIME-related phrasing precise.

## `sources/desktop/plasma-workspace/po/oc/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM, launch feedback dialog, and `plasma-apply-cursortheme` CLI.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), `launchfeedbacksettings.kcfg` timeouts; install/overwrite theme messaging.
- **Dependencies:** Cursor theme installer path handling, QML UI, CLI theme/size options.
- **Integration role:** Covers theme listing/apply feedback, install errors, delete constraints, and launch-animation settings.
- **Risks:** Untranslated operational errors and restart warnings can degrade supportability; pluralized second(s) needs correct Occitan forms.
- **Study notes:** Focus on CLI output and permission/error paths; verify consistency between “pointer theme” and “icon theme archive” wording.

## `sources/desktop/plasma-workspace/po/oc/kcm_fonts.po`
- **Purpose:** Localization for Fonts KCM (font families, anti-aliasing, hinting, DPI, scaling guidance).
- **Important symbols/config:** `fontssettings.kcfg` (general/fixed/small/toolbar/menu/title fonts), `fontsaasettingsbase.kcfg` (`forceFontDPI`); subpixel/hinting enum labels from `kxftconfig.cpp`.
- **Dependencies:** Fontconfig/Xft settings and QML controls/tooltips.
- **Integration role:** User guidance and warnings for rendering quality/scaling best practices, plus font picker labels.
- **Risks:** Many untranslated explanatory tooltips; these are critical for preventing misconfiguration (DPI/scaling confusion).
- **Study notes:** Translate long instructional tooltips carefully; preserve technical terms (hinting, sub-pixel, DPI).

## `sources/desktop/plasma-workspace/po/oc/kcm_icons.po`
- **Purpose:** Localization for icon-theme KCM and theme installation workflow.
- **Important symbols/config:** `iconssettingsbase.kcfg` (`Theme`); install progress messages (`Installing icon themes…`, per-theme status), delete restrictions for active/system themes.
- **Dependencies:** Icon theme archive installer + QML list/removal UI.
- **Integration role:** Strings for install/get-new/open-theme dialogs and error reporting.
- **Risks:** Mostly untranslated operational messages; partial-install warning is especially important for troubleshooting.
- **Study notes:** Prioritize install/error/progress and deletion-tooltip text.

## `sources/desktop/plasma-workspace/po/oc/kcm_style.po`
- **Purpose:** Localization for Application Style KCM (Qt style, toolbar/icon display policy, GTK theme integration).
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes); GTK import/archive validation strings.
- **Dependencies:** Qt style plugins, GTK theme manager, QML settings popups.
- **Integration role:** Exposes style selection and cross-toolkit visual configuration.
- **Risks:** Untranslated labels in core UI controls reduce discoverability; style apply failure string is critical.
- **Study notes:** Keep terminology consistent between “style”, “theme”, and “icons/toolbars” options.

## `sources/desktop/plasma-workspace/po/oc/kcminit.po`
- **Purpose:** Localization for `KCMInit` startup utility CLI/help.
- **Important symbols/config:** Options to list startup modules and run a specific config module.
- **Dependencies:** Control module startup infrastructure.
- **Integration role:** Mainly command-line descriptive/help output during session init.
- **Risks:** Small file but currently mostly untranslated; low UI surface, moderate admin/debug impact.
- **Study notes:** Translate binary description and option help for maintainers/admins.

## `sources/desktop/plasma-workspace/po/oc/kfontinst.po`
- **Purpose:** Large localization domain for KDE Font Installer/Viewer/Printer/KCM, font grouping, enable/disable, move/delete, duplicate scanning, backend errors.
- **Important symbols/config:** Multiple binaries (`Installer`, `Printer`, `Viewer`), KCM actions (`Find Duplicates`, group ops), backend/KIO errors, Unicode preview metadata (`UnicodeBlocks.h`, `UnicodeScripts.h`), constants in `KfiConstants.h`.
- **Dependencies:** Fontconfig backend, KIO font slave (`kio/KioFonts.cpp`), daemon/job runner, viewpart components.
- **Integration role:** End-to-end font management UX and diagnostics across GUI + backend operations.
- **Risks:** Very high translation surface; many untranslated error/status/confirmation strings can break safety-critical actions (delete/move/enable). Some old translations appear semantically off in script/block names.
- **Study notes:** Triage by severity: destructive-action confirmations, backend errors, progress states, then taxonomy/Unicode labels.

## `sources/desktop/plasma-workspace/po/oc/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO worker labels.
- **Important symbols/config:** Root labels (`Applications`, `Programs`) and unknown-folder error.
- **Dependencies:** KIO applications protocol handler.
- **Integration role:** Appears in file dialogs/browsers when browsing application entries.
- **Risks:** Minimal scope, but untranslated error string affects diagnostics.
- **Study notes:** Quick-win file; complete translation is straightforward.

## `sources/desktop/plasma-workspace/po/oc/klipper.po`
- **Purpose:** Localization for Klipper clipboard manager (history, action menu, regex-based commands, QR code view/edit, shortcuts).
- **Important symbols/config:** `klipper.kcfg` keys for history retention, sync selection/clipboard, action popup timeout, image/text selection policies, MIME actions; action/command editor terminology.
- **Dependencies:** Klipper core C++, QML applet pages, regex command execution framework.
- **Integration role:** Governs clipboard UX, automation actions, safety confirmations, and menu/shortcut discoverability.
- **Risks:** Many untranslated strings in settings/tooltips/confirmations; misunderstanding can cause privacy or data-loss issues (history clearing, sync behaviors).
- **Study notes:** Prioritize config explanations and destructive confirmations; ensure regex placeholder docs (`%s`, `%0..%9`) are accurately localized.

## `sources/desktop/plasma-workspace/po/oc/krdb.po`
- **Purpose:** Localization for `krdb` generated-header text when exporting KDE/Plasma resources.
- **Important symbols/config:** One formatted header message in `krdb.cpp`.
- **Dependencies:** Plasma runtime resource database export path.
- **Integration role:** Cosmetic annotation in generated files.
- **Risks:** Very low functional risk; untranslated string only affects comment header text.
- **Study notes:** Low-priority maintenance item.

## `sources/desktop/plasma-workspace/po/oc/ksmserver.po`
- **Purpose:** Localization for Plasma session manager (startup checks, logout/session-exit state, restore behavior, resource exhaustion notices).
- **Important symbols/config:** CLI options in `main.cpp` (restore, remote, locked mode, no lock screen); runtime notifications in `server.cpp`.
- **Dependencies:** XSMP session management and Plasma startup flow.
- **Integration role:** Critical session lifecycle messaging and failure diagnostics.
- **Risks:** Untranslated startup failure messages are high impact during broken-session recovery.
- **Study notes:** Translate startup/access errors and resource-exhaustion notifications first.

## `sources/desktop/plasma-workspace/po/oc/libkworkspace.po`
- **Purpose:** Localization for workspace library display/session descriptions (TTY/X login/session labels).
- **Important symbols/config:** `kdisplaymanager.cpp` format strings (`%1: TTY login`, `Unused`, `X login on %1`, `%1 (%2)`).
- **Dependencies:** Display manager/session enumeration logic.
- **Integration role:** User/session listing in workspace/system tools.
- **Risks:** Moderate: untranslated session descriptors reduce admin clarity.
- **Study notes:** Maintain concise, system-admin-friendly wording.

## `sources/desktop/plasma-workspace/po/oc/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for analog clock applet settings and tooltip.
- **Important symbols/config:** `configGeneral.qml` toggles (`Show seconds hand`, `Show time zone`), tooltip format with current time/date.
- **Dependencies:** Plasma applet QML config UI.
- **Integration role:** Small but visible panel widget localization.
- **Risks:** Low; mostly untranslated configuration labels.
- **Study notes:** Quick completion candidate.

## `sources/desktop/plasma-workspace/po/oc/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for removable-device notifier applet (mount/eject/remove/repair/check errors, filtering views).
- **Important symbols/config:** Action labels in `actions/*`, error/status mapping in `messageinfo.cpp`, device-state texts in QML (`Checking…`, `Repairing…`, `Accessing…`, `Removing…`).
- **Dependencies:** Solid device backend, mount/unmount/repair actions, QML applet.
- **Integration role:** Critical user feedback for storage safety and permissions.
- **Risks:** High: untranslated safety/authorization/error strings may lead to unsafe unplugging or confusion about repair state.
- **Study notes:** Prioritize safety-critical statuses, permission failures, and “remove vs unmount” wording consistency.

## `sources/desktop/plasma-workspace/po/oc/soliduiserver.po`
- **Purpose:** Localization for Solid UI password prompt when accessing protected devices/resources.
- **Important symbols/config:** Single key prompt in `soliduiserver.cpp`.
- **Dependencies:** Solid device access/authentication flow.
- **Integration role:** Authentication prompt text shown in runtime device interactions.
- **Risks:** Low file size, but untranslated prompt harms immediate usability.
- **Study notes:** Fast to complete; ensure polite imperative and password wording are clear.

