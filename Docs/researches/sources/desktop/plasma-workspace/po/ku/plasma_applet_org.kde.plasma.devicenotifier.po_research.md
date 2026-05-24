# Research: sources/desktop/plasma-workspace/po/ku/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-012888-883fc8c163b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/ku/kcm_autostart.po`
- **Purpose:** Kurdish localization for Plasma Autostart KCM (apps/scripts at login/logout, systemd unit state/actions).
- **Important symbols/config:** Strings tied to `autostartmodel.cpp`, `unit.cpp`, `ui/main.qml`, `ui/entry.qml`; includes status labels (`Running`, `Failed`, `Starting`) and file validation errors.
- **Dependencies/integration:** Loaded via KDE i18n for Autostart UI and backend error surfaces.
- **Risks:** Many empty `msgstr`, multiple `fuzzy` entries, and very old PO revision date vs new POT date; high chance of English fallback/mistranslation in new UI flows.
- **Study notes:** Good candidate to compare with current English POT and prioritize untranslated operational/error text first.

### `sources/desktop/plasma-workspace/po/ku/kcm_colors.po`
- **Purpose:** Kurdish localization for Color Scheme KCM, color-scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** KConfig keys (`colorScheme`, `accentColor`, wallpaper accent toggle), editor UI labels/tooltips, scheme install/import/export messages, filtering (`All/Light/Dark schemes`), accent-source options.
- **Dependencies/integration:** Bridges C++ KCM/editor code, Qt Designer `.ui`, QML, and command-line helper text.
- **Risks:** Large surface with many fuzzy/untranslated strings; accessibility/tooltip quality may degrade; older translations may not reflect newer accent-color features.
- **Study notes:** Validate terminology consistency for “accent”, “scheme”, “disabled/inactive effects”, and command-line error wording.

### `sources/desktop/plasma-workspace/po/ku/kcm_componentchooser.po`
- **Purpose:** Localization for default-app chooser KCM (browser, mail, calendar, terminal, media, file manager, map, etc.).
- **Important symbols/config:** Category labels (`Internet`, `Multimedia`, `Documents`, `Utilities`), “Other…”, mismatch warning/details flow in QML.
- **Dependencies/integration:** Used by component chooser model/classes and QML overlays for MIME/application association guidance.
- **Risks:** Many new strings untranslated; user-facing warnings about unsupported MIME types may appear in English.
- **Study notes:** Review wording around “default” vs “preferred” and “configure manually” for clarity.

### `sources/desktop/plasma-workspace/po/ku/kcm_cursortheme.po`
- **Purpose:** Localization for cursor theme KCM and launch-feedback dialog, plus `plasma-apply-cursortheme` CLI.
- **Important symbols/config:** KConfig entries for cursor theme/size and launch feedback timeout; install/download/overwrite/error strings; feedback modes (`None`, `Static`, `Blinking`, `Bouncing`).
- **Dependencies/integration:** Connected to KCM C++, QML dialogs, xcursor theme metadata display.
- **Risks:** Untranslated operational messages (restart requirement, invalid archive/theme issues) can hurt troubleshooting.
- **Study notes:** Prioritize action/error strings and singular/plural second formatting correctness.

### `sources/desktop/plasma-workspace/po/ku/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and `plasma-apply-desktoptheme` CLI.
- **Important symbols/config:** Current style name setting, install/remove/edit/get-new flows, filters (`All/Light/Dark/Color scheme compatible`).
- **Dependencies/integration:** Used by style KCM backend (`kcm.cpp`), QML list/deletion constraints, CLI helper.
- **Risks:** New strings largely untranslated; removal constraint messages may partially fallback.
- **Study notes:** Keep “theme” vs “Plasma style” terminology consistent.

### `sources/desktop/plasma-workspace/po/ku/kcm_fonts.po`
- **Purpose:** Localization for fonts KCM (font roles, anti-aliasing, subpixel, hinting, DPI guidance).
- **Important symbols/config:** KConfig keys (`font`, `fixed`, `menuFont`, `activeFont`, `forceFontDPI`), render option enums (`RGB/BGR`, hinting levels), strong UX warnings/tooltips.
- **Dependencies/integration:** Tied to `kxftconfig.cpp` and QML settings UI with policy/help text.
- **Risks:** Many technical strings untranslated; misuse risk if warnings/tooltips not localized.
- **Study notes:** Validate technical rendering vocabulary and unit strings (`pt`, DPI, ranges).

### `sources/desktop/plasma-workspace/po/ku/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM install/manage/remove flows.
- **Important symbols/config:** Current icon theme setting, archive validation/install progress, remove constraints for active/system themes.
- **Dependencies/integration:** Used in icon KCM C++ and QML.
- **Risks:** Some critical errors translated, many new UI labels not; mixed-language UX likely.
- **Study notes:** Confirm wording for “install from file” vs “get new” actions and progress messages.

### `sources/desktop/plasma-workspace/po/ku/kcm_style.po`
- **Purpose:** Localization for widget style KCM and GTK theme bridge UI.
- **Important symbols/config:** `widgetStyle`, icons-on-buttons/menus, toolbar label style options, GTK theme archive handling and preview/configure actions.
- **Dependencies/integration:** Used by style backend C++, preview `.ui`, and QML pages/popups.
- **Risks:** New GNOME/GTK integration strings mostly untranslated; could obscure cross-toolkit styling controls.
- **Study notes:** Align label style terms (`Text only`, `Beside icons`, `Below icon`) with other KDE modules.

### `sources/desktop/plasma-workspace/po/ku/kcminit.po`
- **Purpose:** Localization for `kcminit` startup initializer utility.
- **Important symbols/config:** App description, options to list startup modules and run specific config module.
- **Dependencies/integration:** CLI/session startup plumbing; minimal UI scope.
- **Risks:** Small file, mostly translated; low risk.
- **Study notes:** Verify consistency of startup terminology with session manager strings.

### `sources/desktop/plasma-workspace/po/ku/kfontinst.po`
- **Purpose:** Large localization set for font installer/manager/viewer/printer and KIO font backend.
- **Important symbols/config:** Personal vs system install prompts, duplicate scan/delete, group management, enable/disable/move/export flows, backend/daemon error taxonomy, Unicode block/script labels.
- **Dependencies/integration:** Spans apps (`Installer`, `Viewer`, `Printer`), KCM (`KCmFontInst`), KIO slave (`KioFonts`), font engine/lib/viewpart.
- **Risks:** Very broad and operationally sensitive; untranslated error/authorization/backend messages can block supportability.
- **Study notes:** High-priority localization target; verify plural forms and destructive-action confirmations carefully.

### `sources/desktop/plasma-workspace/po/ku/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO namespace labels.
- **Important symbols/config:** “Applications”, “Programs”, unknown application folder error.
- **Dependencies/integration:** Used by KIO applications protocol UI strings.
- **Risks:** Minimal.
- **Study notes:** Keep “Applications/Programs” distinction consistent with shell/file manager menus.

### `sources/desktop/plasma-workspace/po/ku/klipper.po`
- **Purpose:** Localization for Klipper clipboard manager (history, actions, QR, editing, popup behavior).
- **Important symbols/config:** KConfig keys for history retention, selection/clipboard sync, image/text capture policy, action popup timeout, max items, action-command dialogs with regex matching and output handling.
- **Dependencies/integration:** C++ config/actions/history model + QML applet pages/delegates.
- **Risks:** Extensive new UX text; untranslated policy/tooltips can cause user confusion and wrong clipboard behavior assumptions.
- **Study notes:** Prioritize settings explanatory text and destructive prompts (`clear history`, starred removal).

### `sources/desktop/plasma-workspace/po/ku/krdb.po`
- **Purpose:** Localization for `krdb` generated X resource header comment.
- **Important symbols/config:** Template header line `# created by KDE Plasma, %1`.
- **Dependencies/integration:** Written into generated resource files.
- **Risks:** Very low functional impact.
- **Study notes:** Mostly maintenance/no-op for runtime UX.

### `sources/desktop/plasma-workspace/po/ku/ksmserver.po`
- **Purpose:** Localization for Plasma session manager (startup checks, logout/session lifecycle, restoration/resource issues).
- **Important symbols/config:** Startup read/write access errors, inability to start Plasma, command-line options (restore, remote, locked mode), resource exhaustion notifications.
- **Dependencies/integration:** Core session manager backend and notifications.
- **Risks:** Critical-path messages partly untranslated; impacts diagnosability of session-start failures.
- **Study notes:** Prioritize startup failure and resource exhaustion strings.

### `sources/desktop/plasma-workspace/po/ku/libkworkspace.po`
- **Purpose:** Localization for display/session listing text in workspace lib.
- **Important symbols/config:** TTY/X login labels, remote host/session formatting patterns.
- **Dependencies/integration:** Used in session/user display contexts.
- **Risks:** Low-medium; formatting placeholders must remain correct.
- **Study notes:** Validate context-sensitive fragments (`user: …`, `… host`) for natural Kurdish output.

### `sources/desktop/plasma-workspace/po/ku/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for analog clock applet config and tooltip.
- **Important symbols/config:** Appearance page, seconds hand toggle, time zone toggle, tooltip sentence with current time/date placeholders.
- **Dependencies/integration:** QML config + applet runtime tooltip.
- **Risks:** Small scope; a few untranslated labels.
- **Study notes:** Ensure concise wording due to limited panel space.

### `sources/desktop/plasma-workspace/po/ku/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for device notifier applet actions/status/errors.
- **Important symbols/config:** Mount/open/eject/safe-remove/check/repair actions; authorization and busy-device errors; device sections (removable/non-removable/all); popup preference.
- **Dependencies/integration:** C++ action/message layers + QML device list and controls.
- **Risks:** Safety-critical messaging (remove/eject/transfer in progress) partly untranslated; potential data-loss risk from misunderstood prompts.
- **Study notes:** High-priority for action labels and blocking-error text.

### `sources/desktop/plasma-workspace/po/ku/plasma_runner_locations.po`
- **Purpose:** Localization for KRunner “locations” runner.
- **Important symbols/config:** Runner description and actions (`Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`).
- **Dependencies/integration:** KRunner match/action display.
- **Risks:** Low; mostly short action labels.
- **Study notes:** Verify imperative verbs consistency with other runners.

### `sources/desktop/plasma-workspace/po/ku/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for KRunner recent-documents runner.
- **Important symbols/config:** “Open Containing Folder” and runner description for recent-document matching.
- **Dependencies/integration:** KRunner results/actions.
- **Risks:** Minimal.
- **Study notes:** Keep terminology aligned with Dolphin/Files translations.

### `sources/desktop/plasma-workspace/po/ku/plasma_runner_sessions.po`
- **Purpose:** Localization for KRunner session-control commands.
- **Important symbols/config:** Keyword lists for `logout`, `shutdown`, `restart`, `lock`, `save session`, `switch user`; action labels.
- **Dependencies/integration:** KRunner command matching for power/session operations.
- **Risks:** Keyword localization quality directly affects discoverability; mistranslation could reduce command hit rate.
- **Study notes:** Check semicolon-separated keyword formatting and synonyms carefully.

### `sources/desktop/plasma-workspace/po/ku/plasma_runner_shell.po`
- **Purpose:** Localization for shell-command KRunner.
- **Important symbols/config:** “Run in Terminal Window”, runner description, `Run %1`.
- **Dependencies/integration:** KRunner shell execution action text.
- **Risks:** Low.
- **Study notes:** Ensure execution wording is unambiguous and action-oriented.

### `sources/desktop/plasma-workspace/po/ku/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for KRunner web-shortcuts runner.
- **Important symbols/config:** `Search %1 for %2`, duckduckgo bang syntax description, private/incognito search action.
- **Dependencies/integration:** Web shortcut provider + browser invocation actions.
- **Risks:** Some new descriptions untranslated; feature discoverability impact.
- **Study notes:** Confirm consistent terms for private/incognito windows.

### `sources/desktop/plasma-workspace/po/ku/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Localization for image/slideshow wallpaper plugin and wallpaper apply CLI/action plugin.
- **Important symbols/config:** Fill/positioning modes, dynamic wallpaper switching policy (style/day-night), blur/solid background, slideshow ordering/interval/grouping, add/remove sources, CLI `plasma-apply-wallpaperimage` errors/success.
- **Dependencies/integration:** QML config pages, backend plugin, file-item context action, CLI tool.
- **Risks:** Large mixed scope with many untranslated modern strings; configuration complexity increases localization impact.
- **Study notes:** Prioritize dynamic wallpaper and destructive/remove actions; verify time unit plurals.

### `sources/desktop/plasma-workspace/po/ku/soliduiserver.po`
- **Purpose:** Localization for Solid UI server password prompt when accessing protected device/resource.
- **Important symbols/config:** Password-required message template with `%1`.
- **Dependencies/integration:** Device access/auth prompt layer.
- **Risks:** Low but user-critical when triggered.
- **Study notes:** Keep prompt polite and explicit about access requirement.

