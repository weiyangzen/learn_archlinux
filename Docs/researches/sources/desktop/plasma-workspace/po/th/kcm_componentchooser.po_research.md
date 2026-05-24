# Research: sources/desktop/plasma-workspace/po/th/kcm_componentchooser.po

Source group: `group-013052-f49bc411e65e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/th/freespacenotifier.po`
- **Purpose:** Thai localization for Plasma low-disk-space notifier UI, settings, and notification text.
- **Important symbols/config:** Strings reference `freespacenotifier.cpp`, `module.cpp`, `freespacenotifier.kcfg`, and prefs UI labels for thresholds (`minimumSpace`, `minimumSpacePercentage`) and enable toggle.
- **Dependencies:** Free-space notifier module, KConfigXT (`.kcfg`), and settings UI (`.ui`).
- **Integration role:** Provides Thai text for actions like “Open in Filelight/File Manager” and warning messages shown when partitions/home are low on space.
- **Risks:** Multiple entries are `#, fuzzy`; several newer strings have empty/weakly matched translations (`%`, explanatory text), so Thai UX may be partially English or semantically stale.
- **Study notes:** Check interpolation placeholders `%1/%2/%3` and punctuation changes (new semicolon phrasing) for consistency and correctness.

## `sources/desktop/plasma-workspace/po/th/kcm_autostart.po`
- **Purpose:** Thai localization for the Session Autostart KCM (apps/scripts/systemd units).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp`; runtime state labels from `unit.cpp`; major UX strings in `ui/main.qml` and `ui/entry.qml` (add/remove/start/stop/logs/categories).
- **Dependencies:** QML UI, systemd unit status/log integration, autostart model logic.
- **Integration role:** Localizes management of login/logout scripts, applications, and systemd-backed entries.
- **Risks:** Several accessibility/menu strings are fuzzy or empty; old Thai wording uses legacy “แอปพลิเคชั่น” style and may be inconsistent with newer UI conventions.
- **Study notes:** Prioritize accessible-label strings (`@action:inmenu accessible`, menu button titles) because these affect screen-reader quality.

## `sources/desktop/plasma-workspace/po/th/kcm_colors.po`
- **Purpose:** Thai localization for color scheme management, color editor, preview widgets, and CLI apply tool.
- **Important symbols/config:** KCM and editor strings (`colors.cpp`, `editor/*`), settings keys in `colorssettings.kcfg` (`colorScheme`, `accentColor`, wallpaper-derived accent), and `plasma-apply-colorscheme.cpp` CLI messages.
- **Dependencies:** KCM Colors UI/QML, scheme editor dialogs/UI files, command-line theme apply utility.
- **Integration role:** Covers both interactive theme editing and scripting/CLI feedback for applying color/accent settings.
- **Risks:** Very large file with many fuzzy/empty translations; high chance of mixed Thai/English in newer features (accent color modes, install/get-new actions, errors).
- **Study notes:** Verify technical terms (`accent`, `highlighted`, `disabled`, filter labels light/dark/all) and ensure consistency across KCM + editor + CLI.

## `sources/desktop/plasma-workspace/po/th/kcm_componentchooser.po`
- **Purpose:** Thai localization for default-application chooser across categories (Internet, Multimedia, Documents, Utilities, Map).
- **Important symbols/config:** Component chooser class prompts (`componentchooser*.cpp`) and MIME-association detail/override UI in `ui/ComponentOverlay.qml` and `ui/main.qml`.
- **Dependencies:** MIME type association logic, application model, QML category pages.
- **Integration role:** Drives Thai UX for selecting default apps (browser, mail, terminal, file manager, media players, etc.) and handling unsupported MIME claims.
- **Risks:** `PO-Revision-Date` is 2010 while POT is 2026; many new strings are untranslated/empty, so this module is likely substantially outdated in Thai.
- **Study notes:** High-priority refresh target; audit all new “default X” labels and MIME warning flows first.

## `sources/desktop/plasma-workspace/po/th/kcm_cursortheme.po`
- **Purpose:** Thai localization for pointer theme KCM, pointer size, install/remove flows, and launch feedback dialog.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), install/apply errors in `kcmcursortheme.cpp`, CLI tool text in `plasma-apply-cursortheme.cpp`, launch feedback settings labels.
- **Dependencies:** Cursor theme archive handling, Plasma session apply tool, QML UI for theme list and launch feedback options.
- **Integration role:** Localizes both GUI and CLI cursor-theme workflows including restart requirements.
- **Risks:** Some new strings remain empty/fuzzy; potential terminology confusion between “icon theme archive” vs pointer theme archive in translated text.
- **Study notes:** Validate consistency of “pointer theme” wording and pluralized second(s) output.

## `sources/desktop/plasma-workspace/po/th/kcm_desktoptheme.po`
- **Purpose:** Thai localization for Plasma Style (desktop theme) selection/installation/removal and CLI apply tool.
- **Important symbols/config:** `desktopthemesettings.kcfg` key for active style name; install/remove status in `kcm.cpp`; `plasma-apply-desktoptheme.cpp` messages; theme filters and actions in `ui/main.qml`.
- **Dependencies:** KCM theme manager backend, QML list/filter UI, CLI session-theme applier.
- **Integration role:** User-facing Thai strings for managing Plasma styles including “Follows color scheme” behavior.
- **Risks:** Several fuzzy entries and older legacy leftovers; possible mismatch between older “Desktop Theme” wording and newer “Plasma Style” terminology.
- **Study notes:** Normalize terms for active/system-installed/deletable states to avoid destructive-action ambiguity.

## `sources/desktop/plasma-workspace/po/th/kcm_feedback.po`
- **Purpose:** Thai localization for User Feedback privacy/telemetry control page.
- **Important symbols/config:** Central-disable warning, privacy explanation block, “Read more” link text, data preview labels in `ui/main.qml`.
- **Dependencies:** KUserFeedback/Plasma settings UI.
- **Integration role:** Communicates consent scope and transparency for telemetry data sent by Plasma.
- **Risks:** Main explanatory paragraph is fuzzy and appears changed from older version (privacy-policy link moved to separate string); risk of incomplete legal/clarity messaging.
- **Study notes:** Re-review legal/privacy nuance and line-break markup (`<nl/>`) fidelity.

## `sources/desktop/plasma-workspace/po/th/kcm_fonts.po`
- **Purpose:** Thai localization for font configuration KCM: font roles, anti-aliasing, hinting, subpixel rendering, DPI.
- **Important symbols/config:** Font role keys in `fontssettings.kcfg`, X11 DPI key in `fontsaasettingsbase.kcfg`, rendering options from `kxftconfig.cpp`, guidance/warnings in `ui/main.qml`.
- **Dependencies:** Fontconfig/Xft settings backend, QML controls, display scaling guidance.
- **Integration role:** Localizes typography and rendering quality controls with safety/usability warnings.
- **Risks:** Very old Thai translation baseline (`PO-Revision-Date` 2010) vs 2026 template; many modern guidance strings are untranslated/fuzzy.
- **Study notes:** Prioritize warnings/tooltips and accessibility-critical guidance (small-font limits, Display font caution, DPI caveats).

## `sources/desktop/plasma-workspace/po/th/kcm_icons.po`
- **Purpose:** Thai localization for icon theme KCM installation, deletion constraints, and chooser UI.
- **Important symbols/config:** `iconssettingsbase.kcfg` active theme key; install pipeline status in `main.cpp`; UI action/tooltips in `ui/main.qml`.
- **Dependencies:** Theme archive extraction/validation, KCM icon model, QML list and delete guards.
- **Integration role:** Provides Thai UI for theme management and safety messaging for active/system themes.
- **Risks:** Some newer tooltip states are untranslated; punctuation/style inconsistency (ellipsis forms, mixed Thai/English conventions).
- **Study notes:** Check consistency of “theme archive” error semantics and whether multi-theme archive install messaging is clear in Thai.

## `sources/desktop/plasma-workspace/po/th/kcm_regionandlang.po`
- **Purpose:** Thai localization for region/language settings, locale generation, formatting categories, and language package installation feedback.
- **Important symbols/config:** Locale/language models (`localelistmodel.cpp`, `languagelistmodel.cpp`), binary dialect options, installer/helper errors (`localegeneratorubuntu.cpp`, `localegenhelper.cpp`), and configuration UI in `ui/*.qml`.
- **Dependencies:** `localectl`, `locale-gen`, distro package helpers (`check-language-support`), locale data models, QML configuration pages.
- **Integration role:** Central i18n configuration surface for language order and per-category regional formats.
- **Risks:** Some fuzzy strings and technical wording errors can mislead users during package installation/failure states.
- **Study notes:** Validate command/error text accuracy and glossary consistency for locale/region terms; this module has high operational impact.

## `sources/desktop/plasma-workspace/po/th/kcm_soundtheme.po`
- **Purpose:** Thai localization for sound theme selection, installation, and preview.
- **Important symbols/config:** Fallback theme metadata (`FreeDesktop`) and install status strings in `kcm_soundtheme.cpp`; notification sound toggle and preview controls in `ui/main.qml`.
- **Dependencies:** Sound theme archive parser, preview playback path, notification system.
- **Integration role:** User-facing Thai strings for notification sound theming and per-sound demo playback.
- **Risks:** Several status messages are still empty; pluralized install-success message may display untranslated.
- **Study notes:** Check preview failure phrasing and “Based on” inheritance wording for single/plural correctness.

## `sources/desktop/plasma-workspace/po/th/kcm_style.po`
- **Purpose:** Thai localization for application widget style KCM, toolbar/icon behavior, and GTK style bridge.
- **Important symbols/config:** Style apply/load errors in `kcmstyle.cpp`; style keys in `stylesettings.kcfg` (`widgetStyle`, icons/menu/toolbutton labels); GTK page actions in `ui/GtkStylePage.qml`; icon/toolbar options popup.
- **Dependencies:** Qt style plugins, GTK theme integration, QML pages, style config dialogs.
- **Integration role:** Localizes both native Qt style controls and GNOME/GTK theme interoperability panel.
- **Risks:** Some legacy/modern term overlap (“style”, “theme”, “archive”) may confuse users; residual fuzzy entries remain.
- **Study notes:** Ensure consistent Thai wording between “Application Style” and “GNOME/GTK Application Style” to reduce ambiguity.

## `sources/desktop/plasma-workspace/po/th/kcminit.po`
- **Purpose:** Thai localization for `kcminit` startup initialization utility messages.
- **Important symbols/config:** App metadata and CLI option descriptions from `main.cpp` (list startup modules, run specific module).
- **Dependencies:** Control module startup infrastructure.
- **Integration role:** Primarily CLI/help text for startup initialization tooling rather than end-user KCM UI.
- **Risks:** Translation is very old (2008), but string surface is small; likely low functional risk.
- **Study notes:** Keep technical term consistency for “module” and startup verbs.

## `sources/desktop/plasma-workspace/po/th/kded_donationmessage.po`
- **Purpose:** Thai localization for KDE donation notification module.
- **Important symbols/config:** Notification title/body and action buttons in `donationmessage.cpp` (`Donate…`, `No Thanks`).
- **Dependencies:** KDED module and system notification framework.
- **Integration role:** Periodic fundraising prompt localization.
- **Risks:** One fuzzy action label; short CTA strings need careful tone/length for notification buttons.
- **Study notes:** Confirm button brevity and culturally natural phrasing while preserving urgency.

## `sources/desktop/plasma-workspace/po/th/kded_geotimezoned.po`
- **Purpose:** Thai localization for geolocation-based timezone daemon notifications and refresh errors.
- **Important symbols/config:** OSD strings for timezone/clock changes and refresh/invalid-timezone errors from `geotimezonemodule.cpp`.
- **Dependencies:** Geo-timezone detection service, clock/timezone update path, OSD notifications.
- **Integration role:** Communicates automatic timezone updates and operational failure states.
- **Risks:** Short OSD strings are concise but must preserve `%1/%2` placeholder order; mistranslation can invert time/timezone meaning.
- **Study notes:** Verify placeholder ordering and brevity for on-screen-display readability.

