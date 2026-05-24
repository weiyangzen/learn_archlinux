# Research: sources/desktop/plasma-workspace/po/se/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-012994-d0485857be70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/se/kcm_colors.po`
- **Purpose:** Northern Sami localization catalog for Plasma Color KCM, color-scheme editor, and `plasma-apply-colorscheme` CLI/QML UI.
- **Important symbols/config:** `colorssettings.kcfg` entries (`colorScheme`, `accentColor`, `accentColorFromWallpaper`, `lastUsedCustomAccentColor`), many `msgctxt` UI-preview tokens (`color-kcm-preview`, `color-sets`), install/remove tooltips, and CLI diagnostics.
- **Dependencies/integration:** Tied to C++ (`colors.cpp`, editor classes), `.ui` files, and QML (`ui/main.qml`, `AccentColorUI.qml`); directly shapes strings shown in System Settings and command-line tools.
- **Risks:** Large number of untranslated/fuzzy entries; old `PO-Revision-Date` (2007) vs 2026 POT implies stale locale, mixed translated/untranslated UI, possible mismatch in nuanced color semantics.
- **Study notes:** Audit placeholder-bearing strings (`%1`), context-heavy preview labels, and deletion/install warnings first; they are user-impacting and easy to regress.

## `sources/desktop/plasma-workspace/po/se/kcm_componentchooser.po`
- **Purpose:** Localization for default-application chooser KCM (browser, mail, terminal, media, map, etc.).
- **Important symbols/config:** Component chooser labels (`Select default …`), MIME-support warning strings, overlay actions (`Open All in %1`, `Force All to Open in %1`).
- **Dependencies/integration:** Bound to component-specific C++ classes under `components/` and QML pages (`ui/main.qml`, `ComponentOverlay.qml`).
- **Risks:** Mostly untranslated; MIME capability warnings and forced association actions may become unclear or misleading in Sami.
- **Study notes:** Verify `%1/%2` substitution strings and `@label/@action` contexts used in MIME-detail overlays.

## `sources/desktop/plasma-workspace/po/se/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM plus `plasma-apply-cursortheme` and launch-feedback dialog.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), `launchfeedbacksettings.kcfg` timeout labels, install/overwrite/restart messages.
- **Dependencies/integration:** Used by C++ KCM/backend logic, CLI apply tool, QML UI (`Delegate.qml`, `LaunchFeedbackDialog.qml`, `main.qml`).
- **Risks:** Partial translation and fuzzy entries; operational messages (theme install/invalid archive/restart required) are largely untranslated.
- **Study notes:** Prioritize actionable error/safety strings and pluralized second(s) text in launch feedback.

## `sources/desktop/plasma-workspace/po/se/kcm_fonts.po`
- **Purpose:** Localization for Fonts KCM (font families, anti-aliasing, hinting, subpixel rendering, DPI controls).
- **Important symbols/config:** `fontssettings.kcfg` and `fontsaasettingsbase.kcfg` keys, rendering option enums in `kxftconfig.cpp`, warnings/tooltips in QML.
- **Dependencies/integration:** Connected to font config backend (`kxftconfig.cpp`) and modern QML UI (`ui/main.qml`, `FontWidget.qml`).
- **Risks:** Critical warnings/tooltips are mostly untranslated; users may misconfigure DPI/hinting without localized guidance.
- **Study notes:** Check terms consistency for technical typography vocabulary (hinting/subpixel/DPI) and preserve `%1 pt` formatting.

## `sources/desktop/plasma-workspace/po/se/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM (install/get-new/remove/select theme archive).
- **Important symbols/config:** `iconssettingsbase.kcfg` (`Theme`), archive install/error flow (`main.cpp`), deletion constraints tooltips.
- **Dependencies/integration:** Used by icon-theme installer logic and QML page (`ui/main.qml`).
- **Risks:** Untranslated install/removal messages reduce usability; archive validation/error details may be opaque.
- **Study notes:** Validate terminology around “theme archive” and deletion restrictions (active vs system-installed).

## `sources/desktop/plasma-workspace/po/se/kcm_style.po`
- **Purpose:** Localization for application style KCM, including Qt style config and GTK theme bridge.
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, icon/menu visibility, toolbar label modes), GTK install/archive errors, style config dialog strings.
- **Dependencies/integration:** C++ style backend (`kcmstyle.cpp`, `gtkpage.cpp`) plus QML (`main.qml`, `GtkStylePage.qml`, `EffectSettingsPopup.qml`).
- **Risks:** Many untranslated controls in mixed Qt/GTK configuration surface; could hinder cross-toolkit styling decisions.
- **Study notes:** Check toolbar label mode terms (“Beside icons”, “Below icon”) and GTK archive file filter text.

## `sources/desktop/plasma-workspace/po/se/kcminit.po`
- **Purpose:** Localization for `KCMInit` startup utility that runs control-module initialization at session start.
- **Important symbols/config:** CLI descriptions/options (`list modules`, `module to run`) and app identity strings.
- **Dependencies/integration:** Used by `main.cpp` for command-line help/status output during startup orchestration.
- **Risks:** Small file but key startup diagnostics remain untranslated.
- **Study notes:** Low volume, high clarity gain; straightforward candidate for full completion.

## `sources/desktop/plasma-workspace/po/se/kfontinst.po`
- **Purpose:** Large localization catalog for KDE Font Installer stack (viewer, printer, KCM, backend jobs, KIO fonts, Unicode preview metadata).
- **Important symbols/config:** Extensive operational strings for install/move/delete/enable/disable, group management, duplicate scan, backend errors, Unicode block/script names, preview types.
- **Dependencies/integration:** Spans many components (`apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/*`, `viewpart/*`), so this PO is central to end-user font workflows.
- **Risks:** Very large untranslated surface; many confirmations/errors/plurals/placeholders (`%1`, `%2`, HTML-formatted messages) create high regression risk if inconsistent.
- **Study notes:** Prioritize safety-critical dialogs, backend failure messages, and plural forms; then normalize terminology across “Personal/System/All”, “Enable/Disable”, and Unicode taxonomy labels.

## `sources/desktop/plasma-workspace/po/se/kio_applications.po`
- **Purpose:** Localization for `kio_applications` KIO worker strings (applications/programs virtual folder).
- **Important symbols/config:** Root labels (“Applications”, “Programs”) and unknown-folder error.
- **Dependencies/integration:** Used by `kio_applications.cpp` when exposing app entries through KIO URLs.
- **Risks:** Minimal scope but untranslated error path affects troubleshooting.
- **Study notes:** Quick-win file; tiny catalog suitable for full coverage validation.

## `sources/desktop/plasma-workspace/po/se/klipper.po`
- **Purpose:** Localization for Klipper clipboard manager UI, settings, history actions, regex-command actions, and QML applet pages.
- **Important symbols/config:** `klipper.kcfg` behavior toggles (history size, sync selection/clipboard, ignore images, action popups), action-editor command placeholders (`%s`, `%0..%9`), menu/shortcut labels.
- **Dependencies/integration:** Crosses C++ core (`klipper.cpp`, dialogs, history model) and QML (`ClipboardMenu.qml`, `BarcodePage.qml`, delegates).
- **Risks:** Many untranslated explanatory tooltips and destructive confirmations; misunderstanding could cause privacy/data-loss issues (history clear/remove starred).
- **Study notes:** Focus on semantic accuracy for selection-vs-clipboard model and action-command docs; ensure regex/help links remain clear.

## `sources/desktop/plasma-workspace/po/se/krdb.po`
- **Purpose:** Localization of `krdb` generated-header string for X resource database export.
- **Important symbols/config:** Single template line with `%1` version/date insertion.
- **Dependencies/integration:** Used in `krdb.cpp` when writing resource output comments.
- **Risks:** Very low functional risk; mainly cosmetic provenance header.
- **Study notes:** Confirm placeholder preservation and newline structure.

## `sources/desktop/plasma-workspace/po/se/krunner.po`
- **Purpose:** Localization for KRunner executable and search UI.
- **Important symbols/config:** CLI switches (`--clipboard query`, `--daemon/background`, plugin filtering/listing), QML commands (`Configure`, `Pin`, recent query management).
- **Dependencies/integration:** `main.cpp` help/output + `qml/RunCommand.qml` interaction strings.
- **Risks:** Mostly untranslated operational text limits discoverability of advanced CLI/plugin features.
- **Study notes:** Verify plugin-related placeholders and search placeholder contexts (`Search '%1'…` vs generic search).

## `sources/desktop/plasma-workspace/po/se/ksmserver.po`
- **Purpose:** Localization for session manager (`ksmserver`) startup/logout/session-restore diagnostics.
- **Important symbols/config:** Access checks, startup failure blocks, XSMP description, restore/remote/lock-mode options, resource-exhaustion notifications.
- **Dependencies/integration:** Used by `main.cpp`, `logout.cpp`, `server.cpp` during session lifecycle and failure reporting.
- **Risks:** Untranslated failure notices degrade debuggability for startup/session-restore problems.
- **Study notes:** High-value to localize multiline failure text and resource exhaustion messages with app lists.

## `sources/desktop/plasma-workspace/po/se/libkworkspace.po`
- **Purpose:** Localization for `libkworkspace` display-manager/session-location labels.
- **Important symbols/config:** Session formatting strings (`%1: TTY login`, `X login on %1`, `%1 (%2)`).
- **Dependencies/integration:** Used by `kdisplaymanager.cpp` when presenting active/unused login sessions.
- **Risks:** Minor but user-visible in session/account displays; placeholder order must stay correct.
- **Study notes:** Check locale style for “TTY”, “Unused”, and host/location phrasing.

## `sources/desktop/plasma-workspace/po/se/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for Analog Clock applet config and tooltip text.
- **Important symbols/config:** Appearance/general options (`Show seconds hand`, `Show time zone`) and combined time/date tooltip.
- **Dependencies/integration:** QML-only applet strings (`config*.qml`, `main.qml`).
- **Risks:** Small file but mostly untranslated; tooltip `%1/%2` must remain precise.
- **Study notes:** Straightforward completion candidate with low ambiguity.

## `sources/desktop/plasma-workspace/po/se/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for Device Notifier applet actions, status/errors, and device lists.
- **Important symbols/config:** Mount/eject/remove/repair action labels, authorization and busy-device errors, transfer-in-progress warnings, filtering sections (removable/non-removable/all).
- **Dependencies/integration:** C++ actions/status (`actions/*`, `messageinfo.cpp`) plus QML presentation (`DeviceItem.qml`, `FullRepresentation.qml`, `main.qml`).
- **Risks:** Safety-critical messaging largely untranslated; ambiguous phrasing could lead to unsafe unplug/eject behavior.
- **Study notes:** Prioritize short status verbs (“Accessing…”, “Removing…”, “Repairing…”) and auth/error diagnostics.

## `sources/desktop/plasma-workspace/po/se/soliduiserver.po`
- **Purpose:** Localization for Solid UI server password prompt when accessing protected devices/resources.
- **Important symbols/config:** Single prompt template with `%1` resource name.
- **Dependencies/integration:** Emitted from `soliduiserver.cpp` authentication flow.
- **Risks:** Tiny scope; correctness of security prompt wording is important for trust and clarity.
- **Study notes:** Verify quote/resource interpolation and imperative tone consistency with other auth prompts.

