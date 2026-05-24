# Research: sources/desktop/plasma-workspace/po/ug/kcm_componentchooser.po

Source group: `group-013073-8d5033d83789`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/ug/freespacenotifier.po`
- **Purpose:** Uyghur localization for Plasma low-disk-space notifier UI, settings, and notification text.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification`; placeholders `%1/%2/%3`; units (`MiB`, `%`).
- **Dependencies:** Strings map to `freespacenotifier.cpp`, `module.cpp`, `freespacenotifier.kcfg`, and prefs `.ui`.
- **Integration role:** Supports user warnings and quick actions (open Filelight/file manager, configure threshold).
- **Risks:** Placeholder/unit spacing must stay exact; notification phrasing is safety-critical; obsolete strings show behavior history.
- **Study notes:** Verify `%`/`MiB` formatting and action wording consistency with current notifier behavior.

## `sources/desktop/plasma-workspace/po/ug/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM (apps/scripts, runtime status, logs, and entry actions).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp`; `Start/Stop`; categories (Applications/Login/Pre-startup/Logout); systemd unit statuses.
- **Dependencies:** `autostartmodel.cpp`, `unit.cpp`, `ui/main.qml`, `ui/entry.qml`.
- **Integration role:** Frontend text for managing startup entries and interacting with systemd-backed units.
- **Risks:** `%1` path substitutions and status labels must remain unambiguous; log-loading failure text affects troubleshooting.
- **Study notes:** Check terminology consistency between “autostart”, “login script”, and “logout script”.

## `sources/desktop/plasma-workspace/po/ug/kcm_colors.po`
- **Purpose:** Localization for Plasma color scheme management, editor UI, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper`; many preview-role labels.
- **Dependencies:** `colors.cpp`, editor sources/UI, `plasma-apply-colorscheme.cpp`, `ui/main.qml`, `ui/AccentColorUI.qml`.
- **Integration role:** Central text layer for selecting/installing/removing/editing color schemes and accent behavior.
- **Risks:** Contains fuzzy/untranslated entries (notably some delete/read-only messages), risking English fallback; markup/link/tooltips need exact preservation.
- **Study notes:** Prioritize QA of delete-protection tooltips and new accent-color flows.

## `sources/desktop/plasma-workspace/po/ug/kcm_componentchooser.po`
- **Purpose:** Localization for default application chooser (browser, mail, calendar, phone, media, docs, utilities, map).
- **Important symbols/config:** Component chooser classes (`componentchooser*.cpp`), MIME support warning/detail overlay, “Other…” selection.
- **Dependencies:** `applicationmodel.cpp`, component chooser backends, `ui/main.qml`, `ui/ComponentOverlay.qml`.
- **Integration role:** User-facing text for default handler assignment and MIME compatibility warnings.
- **Risks:** Fuzzy/empty calendar-related translations can leak English; warning copy must not understate unsupported MIME types.
- **Study notes:** Validate calendar/phone naming consistency across categories and warning dialogs.

## `sources/desktop/plasma-workspace/po/ug/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme selection/install/remove plus launch-feedback settings and CLI apply tool.
- **Important symbols/config:** `cursorTheme`/`cursorSize` settings (wording migrated to pointer), `plasma-apply-cursortheme` options (theme, size, list).
- **Dependencies:** `kcmcursortheme.cpp`, `plasma-apply-cursortheme.cpp`, launch feedback `.kcfg`, `ui/*.qml`, `xcursor/xcursortheme.cpp`.
- **Integration role:** Controls pointer theme UX and startup animation feedback text.
- **Risks:** Multiple fuzzy strings from “cursor”→“pointer” migration; quote style changes and delete-protection tooltips may be inconsistent.
- **Study notes:** Audit all fuzzy entries and confirm pointer terminology is uniform across KCM + CLI messages.

## `sources/desktop/plasma-workspace/po/ug/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) installation, filtering, editing, removal, and CLI application.
- **Important symbols/config:** `desktopthemesettings.kcfg` (`name`), theme filters (light/dark/color-scheme-compatible), follow-color-scheme option.
- **Dependencies:** `kcm.cpp`, `plasma-apply-desktoptheme.cpp`, `ui/main.qml`.
- **Integration role:** Text interface for selecting current Plasma style and enforcing removal constraints.
- **Risks:** Fuzzy/untranslated delete-tooltip entries may fallback to English; `%1` theme substitution accuracy is important in CLI feedback.
- **Study notes:** Verify removal guard messages align with actual permission/system-theme checks.

## `sources/desktop/plasma-workspace/po/ug/kcm_fonts.po`
- **Purpose:** Localization for global font roles and rendering settings (AA, subpixel, hinting, DPI).
- **Important symbols/config:** Font role keys (`font`, `fixed`, `smallestReadableFont`, `toolBarFont`, `menuFont`, `activeFont`), `forceFontDPI` on X11, subpixel/hint enums.
- **Dependencies:** `fontssettings.kcfg`, `fontsaasettingsbase.kcfg`, `kxftconfig.cpp`, `ui/main.qml`, `ui/FontWidget.qml`.
- **Integration role:** Governs user guidance and option labels for readable/system-consistent typography.
- **Risks:** Long technical tooltips include markup and nuanced guidance; incorrect translation can mislead scaling/DPI decisions.
- **Study notes:** Recheck all `%1 pt`, `<link>`, and `<emphasis>` segments for safe formatting and clarity.

## `sources/desktop/plasma-workspace/po/ug/kcm_icons.po`
- **Purpose:** Localization for icon theme installation and selection.
- **Important symbols/config:** Current theme key (`Theme`), archive install/reporting messages, delete-protection tooltips.
- **Dependencies:** `iconssettingsbase.kcfg`, `main.cpp`, `ui/main.qml`.
- **Integration role:** User-facing text for icon theme management workflows.
- **Risks:** Fuzzy/untranslated delete-related tooltips can produce mixed-language UI; archive-validity errors should stay precise.
- **Study notes:** Validate translation completeness for active/system-installed deletion restrictions.

## `sources/desktop/plasma-workspace/po/ug/kcm_style.po`
- **Purpose:** Localization for Qt application style KCM, icon/menu toolbar display preferences, and GTK theme bridge.
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, `toolButtonStyle`, `toolButtonStyleOtherToolbars`.
- **Dependencies:** `kcmstyle.cpp`, `gtkpage.cpp`, `styleconfdialog.cpp`, `stylesettings.kcfg`, `ui/main.qml`, `ui/GtkStylePage.qml`, `ui/EffectSettingsPopup.qml`.
- **Integration role:** Text layer for cross-toolkit visual consistency settings.
- **Risks:** `%1` style names and archive-format validation strings must be exact; terminology drift between Qt/GTK style concepts is easy.
- **Study notes:** Compare wording with `kcm_icons`/toolbar settings to avoid overlapping but inconsistent terminology.

## `sources/desktop/plasma-workspace/po/ug/kcminit.po`
- **Purpose:** Localization for `kcminit` command-line startup initializer for control modules.
- **Important symbols/config:** CLI descriptions for listing startup modules and selecting module to run.
- **Dependencies:** `main.cpp` only.
- **Integration role:** Startup-time utility/help text, mostly developer/admin facing.
- **Risks:** Small file but high visibility in CLI help; mistranslating module/init semantics harms diagnostics.
- **Study notes:** Confirm command descriptions reflect current startup/module behavior.

## `sources/desktop/plasma-workspace/po/ug/kfontinst.po`
- **Purpose:** Large localization surface for font installer/manager/viewer/printer, backend job runner, KIO font protocol, and Unicode preview metadata.
- **Important symbols/config:** Personal vs System install scope; enable/disable/move/delete flows; backend error mapping; script/block names; preview modes.
- **Dependencies:** `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/Fc*`, `viewpart/*`.
- **Integration role:** End-to-end font lifecycle UI and operational messaging, including destructive actions and backend failures.
- **Risks:** Highest risk in this group due many placeholders, HTML-rich prompts, and destructive confirmations; mistranslation can cause user mistakes.
- **Study notes:** Focus review on confirmation dialogs, backend error strings, and Unicode/script naming consistency.

## `sources/desktop/plasma-workspace/po/ug/kio_applications.po`
- **Purpose:** Localization for KIO `applications:/` virtual folder labels and unknown-folder error.
- **Important symbols/config:** “Applications” / “Programs” root labels; “Unknown application folder” error.
- **Dependencies:** `kio_applications.cpp`.
- **Integration role:** Affects how app categories appear in file dialogs and KIO navigation surfaces.
- **Risks:** Minimal technical risk, but naming consistency matters because two similar labels are exposed.
- **Study notes:** Verify where each label is used (title vs description) to keep UX coherent.

