# Research: sources/desktop/plasma-workspace/po/hy/plasma_applet_org.kde.plasma.analogclock.po

Source group: `group-012832-5686da138edb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/hy/kcminit.po`

- **Purpose:** Armenian (`hy`) localization catalog for `kcminit` (startup initialization helper for KDE Control Modules).
- **Important symbols/configuration:** PO header metadata; `Plural-Forms: nplurals=4` Armenian rule; source references to `main.cpp` CLI/app-description strings (`KCMInit`, startup module listing, module-to-run option).
- **Dependencies:** GNU gettext PO flow, KDE i18n (`kde-format`), runtime strings emitted by `kcminit` binary.
- **Integration role:** Supplies Armenian UI/CLI text when Plasma/KDE locale is `hy`; directly affects command descriptions and startup module UX text.
- **Risks:** Very old translation revision date (2008) vs recent POT creation (2025) implies drift; multiple empty `msgstr` entries mean fallback to English; obsolete entry indicates removed/changed upstream string set.
- **Study notes:** Good candidate for l10n freshness audit: prioritize untranslated CLI/help strings and verify Armenian wording consistency for startup/module terminology.

## `sources/desktop/plasma-workspace/po/hy/kfontinst.po`

- **Purpose:** Armenian localization for KDE Font Installer stack (`kfontinst`), covering installer, printer, viewer, KCM, KIO backend, and font preview/viewpart components.
- **Important symbols/configuration:** Large PO with many modules (`apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/*`, `viewpart/*`); pluralized entries (`msgid_plural` with Armenian 4-form rule); many UI actions/states (`Install…`, `Enable/Disable`, duplicate scan, move/delete/export group, error dialogs).
- **Dependencies:** KDE/Qt i18n pipeline; fontconfig/font backend daemon semantics exposed by strings; KIO virtual font handling; Unicode block/script enumerations used by font viewer.
- **Integration role:** Central localization surface for font-management UX in Plasma System Settings and related helper apps; affects operational clarity for privileged/system-wide font actions and error handling.
- **Risks:** High untranslated volume (`msgstr ""`) and fuzzy markers; potential UX breakpoints in safety-critical prompts (delete/move/enable/disable confirmation, backend failure messages); old translation timestamp (2008) vs POT 2026 strongly suggests outdated terminology and incomplete coverage.
- **Study notes:** Prioritize translations for destructive/privileged flows and backend error messages first; then complete high-frequency navigation/actions; validate plural forms for `%1 fonts` cases and Unicode/script labels for Armenian users.

## `sources/desktop/plasma-workspace/po/hy/plasma_applet_org.kde.plasma.analogclock.po`

- **Purpose:** Armenian localization for Plasma Analog Clock applet config and tooltip text.
- **Important symbols/configuration:** QML-linked strings from `config.qml`, `configGeneral.qml`, `main.qml`; options include seconds hand and time-zone display; contextual tooltip format (`Current time is %1; Current date is %2`).
- **Dependencies:** Plasma applet QML i18n binding and gettext catalog resolution for locale `hy`.
- **Integration role:** Controls Armenian text in clock appearance/general settings and hover tooltip, impacting one of the most visible desktop widgets.
- **Risks:** Mix of translated, fuzzy, and empty entries; some existing Armenian translations appear semantically off (e.g., “Appearance” translated as “Հայտնվել”); old PO revision date indicates likely stale vocabulary vs modern Plasma wording.
- **Study notes:** Review short/high-visibility labels first (`Appearance`, `Show seconds hand`, `Show time zone`, tooltip sentence) and align tone/style with current Plasma Armenian localization conventions.

## `sources/desktop/plasma-workspace/po/hy/plasma_runner_locations.po`

- **Purpose:** Armenian localization for KRunner “locations” runner (files, directories, URLs, mail targets).
- **Important symbols/configuration:** Strings mapped to `locationrunner.cpp` actions: open target, launch with app, navigate to URL/path, send email; runner description text for query matching.
- **Dependencies:** KRunner plugin framework and KDE i18n (`kde-format`) for action labels shown in runner results.
- **Integration role:** Affects discoverability and action clarity in launcher/search workflows when Armenian locale is active.
- **Risks:** Key strings remain untranslated (runner description, “Launch with %1”, “Send email to %1”), causing mixed-language result lists; old revision date suggests long-term maintenance gap.
- **Study notes:** Translate action verbs consistently with existing Armenian UI conventions (`Open`, `Go to` already localized) and verify placeholders (`%1`) remain grammatically correct in Armenian sentence order.

