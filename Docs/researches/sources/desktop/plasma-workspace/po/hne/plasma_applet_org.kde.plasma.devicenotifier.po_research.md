# Research: sources/desktop/plasma-workspace/po/hne/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-012823-b4f1882c4921`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/hne/kcm_autostart.po`
- **Purpose:** Chhattisgarhi (`hne`) localization for Plasma Autostart KCM (apps/scripts/unit status, start/stop, add/remove entries, log loading, script selection).
- **Important symbols/configuration:** References to `autostartmodel.cpp`, `unit.cpp`, `ui/main.qml`, `ui/entry.qml`; many new systemd-oriented strings (`Start`, `Stop`, status labels, log refresh, executable checks).
- **Dependencies:** Autostart backend model, systemd unit status/log APIs, QML UI actions.
- **Integration role:** Supplies translated UI/error text used by the Autostart settings module.
- **Risks:** Large number of empty `msgstr` and `fuzzy` entries; very old `PO-Revision-Date` (2009) vs modern POT (2025) suggests incomplete localization and likely English fallback/mixed-language UX.
- **Study notes:** Prioritize untranslated operational strings (start/stop/status/errors) since they affect core manageability.

## FILE: `sources/desktop/plasma-workspace/po/hne/kcm_colors.po`
- **Purpose:** Localization for Color Scheme KCM, color-scheme editor, and `plasma-apply-colorscheme` CLI flow.
- **Important symbols/configuration:** `colorssettings.kcfg` keys (`colorScheme`, `accentColor`, wallpaper-derived accent toggle), editor UI (`scmeditor*`, preview UI), install/import/remove scheme messaging.
- **Dependencies:** KCM QML frontend, editor dialogs/widgets, file import/download paths, CLI argument handling.
- **Integration role:** Text layer for theme management, accent-color selection, and preview/edit workflows.
- **Risks:** High untranslated volume across newer accent/wallpaper features and warnings; mismatch between 2026 POT and 2009 translation baseline.
- **Study notes:** Track terminology consistency for “accent”, “scheme”, “inactive/disabled effects”, and safety warnings (contrast).

## FILE: `sources/desktop/plasma-workspace/po/hne/kcm_componentchooser.po`
- **Purpose:** Localization for default application chooser (browser, mail, calendar, phone, multimedia, utilities, map, etc.).
- **Important symbols/configuration:** Component chooser classes (`componentchooser*.cpp`) and QML overlay/details for MIME association coverage and force-open actions.
- **Dependencies:** Application model, MIME association handling, per-category chooser components.
- **Integration role:** User-facing strings for setting and validating default apps.
- **Risks:** Many modern strings are untranslated; potential ambiguity in warning/detail texts about unsupported MIME types.
- **Study notes:** Focus on accuracy of “default app” actions and manual configuration prompts.

## FILE: `sources/desktop/plasma-workspace/po/hne/kcm_cursortheme.po`
- **Purpose:** Localization for cursor/pointer theme KCM plus launch feedback dialog and `plasma-apply-cursortheme` CLI.
- **Important symbols/configuration:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), `launchfeedbacksettings.kcfg` timeouts, install/download/overwrite/remove flows.
- **Dependencies:** Theme archive handling, icon folder operations, session restart notices, QML settings UI.
- **Integration role:** Text for pointer theme management and launch animation feedback settings.
- **Risks:** Terminology drift (`icon theme archive` vs pointer theme), many untranslated/legacy fuzzy entries.
- **Study notes:** Verify consistency between “cursor/pointer/icon theme” wording to avoid user confusion.

## FILE: `sources/desktop/plasma-workspace/po/hne/kcm_fonts.po`
- **Purpose:** Localization for font settings KCM (font roles, anti-aliasing, hinting, subpixel rendering, DPI, global scale guidance).
- **Important symbols/configuration:** `fontssettings.kcfg` role fonts, `fontsaasettingsbase.kcfg` forced DPI on X11, `kxftconfig.cpp` option enums (Vendor default/RGB/BGR/etc).
- **Dependencies:** Font rendering stack, display scaling policy, QML warnings/tooltips.
- **Integration role:** Controls readability and rendering-quality UX through translated explanatory text.
- **Risks:** Critical guidance strings are partly untranslated; wrong or missing hints can cause misconfiguration.
- **Study notes:** High-value strings are warnings/tooltips about DPI/scaling and anti-aliasing tradeoffs.

## FILE: `sources/desktop/plasma-workspace/po/hne/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM (install/get/remove/open theme).
- **Important symbols/configuration:** `iconssettingsbase.kcfg` current theme name; `main.cpp` install pipeline and validation messages.
- **Dependencies:** Theme archive download/install logic and QML controls for destructive actions.
- **Integration role:** User text for icon theme lifecycle actions.
- **Risks:** New UI/tooltips mostly untranslated; deletion safety messages may fall back to English.
- **Study notes:** Ensure remove/install status messages are fully translated to reduce accidental destructive actions.

## FILE: `sources/desktop/plasma-workspace/po/hne/kcm_style.po`
- **Purpose:** Localization for application style KCM, toolbar/button icon label options, and GTK style integration page.
- **Important symbols/configuration:** `stylesettings.kcfg` (`widgetStyle`, icon visibility, toolbar label modes), GTK archive install/preview strings.
- **Dependencies:** Qt style plugin config dialogs, GTK theme bridge, QML popups/pages.
- **Integration role:** Text for appearance customization across Qt and GTK apps.
- **Risks:** Many new strings untranslated; mixed localization in style/GTK flows.
- **Study notes:** Validate option labels (“Text only/Beside icons/Below icon”) because they are frequent and visible.

## FILE: `sources/desktop/plasma-workspace/po/hne/kcminit.po`
- **Purpose:** Localization for `kcminit` CLI/help text (startup initialization of control modules).
- **Important symbols/configuration:** `main.cpp` app description, startup module listing, target module argument.
- **Dependencies:** Startup KCM init process and command-line parser.
- **Integration role:** Minimal but important for diagnostics/help output.
- **Risks:** Low functional risk; mostly stable and already translated.
- **Study notes:** Small file; suitable as translation-quality baseline.

## FILE: `sources/desktop/plasma-workspace/po/hne/kfontinst.po`
- **Purpose:** Large localization surface for font installer/manager, printer/viewer apps, KCM font management UI, backend/KIO error handling.
- **Important symbols/configuration:** `Installer.cpp`, `Printer.cpp`, `Viewer.cpp`, `KCmFontInst.cpp`, `JobRunner.cpp`, `KioFonts.cpp`, Unicode preview helpers; many operation states (install/move/enable/disable/delete/export/scan).
- **Dependencies:** Fontconfig, backend daemon, file ops, privilege/auth flows, UI dialogs, print pipeline.
- **Integration role:** Core text layer for end-to-end font administration and troubleshooting.
- **Risks:** High: huge file with many fuzzy/empty/legacy messages; operational and error strings may be inconsistent, impacting user trust during destructive actions.
- **Study notes:** Prioritize action confirmations, backend failure messages, authorization prompts, and progress states.

## FILE: `sources/desktop/plasma-workspace/po/hne/kio_applications.po`
- **Purpose:** Localization for `kio_applications` virtual directory labels/errors.
- **Important symbols/configuration:** `kio_applications.cpp` strings: “Applications”, “Programs”, “Unknown application folder”.
- **Dependencies:** KIO slave exposing app entries.
- **Integration role:** Affects file manager/system browser labeling for app locations.
- **Risks:** Very small scope; low risk.
- **Study notes:** Confirm naming consistency with desktop shell terminology.

## FILE: `sources/desktop/plasma-workspace/po/hne/krdb.po`
- **Purpose:** Localization for generated X resource header comments created by `krdb`.
- **Important symbols/configuration:** `krdb.cpp` template line `# created by KDE Plasma, %1`.
- **Dependencies:** Plasma-to-Xresources export/update path.
- **Integration role:** Mostly informational comments in generated config artifacts.
- **Risks:** Minimal runtime impact; mostly cosmetic/documentation text.
- **Study notes:** Historical removed block indicates prior guidance about GTK color override behavior.

## FILE: `sources/desktop/plasma-workspace/po/hne/ksmserver.po`
- **Purpose:** Localization for Plasma session manager startup/logout/resource-exhaustion notifications.
- **Important symbols/configuration:** `main.cpp` access/install checks and startup flags, `logout.cpp` status, `server.cpp` resource exhaustion notifications and broken app restore warnings.
- **Dependencies:** XSMP/session restore logic, startup environment checks, notification system.
- **Integration role:** Critical session lifecycle messaging.
- **Risks:** Untranslated failure messages can hinder diagnosing startup/session-restore issues.
- **Study notes:** High-priority to localize startup-failure and resource-exhaustion notices.

## FILE: `sources/desktop/plasma-workspace/po/hne/libkworkspace.po`
- **Purpose:** Localization for display/session descriptors in `kdisplaymanager`.
- **Important symbols/configuration:** Session/user/location formatting (`TTY login`, remote X login, `Unused`, `%1: %2`, `%1 (%2)`).
- **Dependencies:** Display manager/session listing internals.
- **Integration role:** Appears in session/user display contexts.
- **Risks:** Low-medium; format strings must stay exact to avoid broken interpolation.
- **Study notes:** Preserve placeholders and context markers carefully.

## FILE: `sources/desktop/plasma-workspace/po/hne/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for Analog Clock plasmoid configuration and tooltip text.
- **Important symbols/configuration:** `qml/configGeneral.qml` (`Show seconds hand`, `Show time zone`), `qml/main.qml` tooltip with current time/date.
- **Dependencies:** Plasmoid QML config and runtime tooltip formatter.
- **Integration role:** Small but user-visible widget settings text.
- **Risks:** Mostly untranslated modern strings; widget likely partially English.
- **Study notes:** Straightforward file; quick win for translation completeness.

## FILE: `sources/desktop/plasma-workspace/po/hne/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for Device Notifier plasmoid actions, status, mount/eject/repair flows, and authorization/error messages.
- **Important symbols/configuration:** Action classes (`checkaction`, `mountaction`, `mountandopenaction`), `messageinfo.cpp` detailed diagnostics, QML device state labels and filters.
- **Dependencies:** Solid/storage backend, auth/polkit responses, mount/unmount/check/repair operations, app-blocking detection.
- **Integration role:** Safety-critical user communication for removable media handling.
- **Risks:** High due to many untranslated permission/error/safety strings (“Don’t unplug yet…”, auth failures, busy-device diagnostics).
- **Study notes:** Prioritize translation of destructive-action and data-loss-prevention messages first.

## FILE: `sources/desktop/plasma-workspace/po/hne/plasma_runner_locations.po`
- **Purpose:** Localization for KRunner locations runner (files/dirs/URLs/email intents).
- **Important symbols/configuration:** `locationrunner.cpp` capability description and actions (`Open`, `Launch with`, `Go to`, `Send email to`).
- **Dependencies:** KRunner matching engine, URL/email handler dispatch.
- **Integration role:** Command/search UX text when resolving location-like queries.
- **Risks:** Moderate if action labels remain untranslated; functional behavior unaffected.
- **Study notes:** Verify concise imperative verbs for quick launcher readability.

