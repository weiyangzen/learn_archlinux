# Research: sources/desktop/plasma-workspace/po/vi/kcm_componentchooser.po

Source group: `group-013095-de845502b2fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/vi/freespacenotifier.po`
- **Purpose:** Vietnamese localization for Plasma free-space notifier (warning text, actions, settings labels).
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification`; action strings like “Open in Filelight”, “Configure Warning…”.
- **Dependencies:** Bound to `freespacenotifier.cpp`, `.kcfg`, and prefs `.ui`; uses KDE i18n format placeholders (`%1`, `%2`, `%3`).
- **Integration role:** Drives user-facing low-disk warning and config dialog text in the notifier/KCM flow.
- **Risks/study notes:** Multiple `fuzzy`/empty entries and old `PO-Revision-Date` (2021) vs newer POT suggest partial drift; validate placeholder and punctuation consistency in warning sentences.

## `sources/desktop/plasma-workspace/po/vi/kcm_autostart.po`
- **Purpose:** Vietnamese strings for Autostart KCM (apps/scripts/systemd units, logs, add/remove actions).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp`; runtime state labels in `unit.cpp` (`Running`, `Failed`, etc.); QML action/accessibility contexts.
- **Dependencies:** `autostartmodel.cpp`, `unit.cpp`, `ui/*.qml`; systemd/journal-related wording indicates backend status exposure.
- **Integration role:** Localizes both setup UI and operational state/log feedback for autostart entries.
- **Risks/study notes:** Many untranslated `msgstr ""` and `fuzzy` segments; this can cause mixed-language UI, especially new systemd status/log surfaces.

## `sources/desktop/plasma-workspace/po/vi/kcm_colors.po`
- **Purpose:** Localization for color-scheme KCM, color editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`; extensive color-set vocabulary (`View`, `Selection`, `Tooltip`, etc.).
- **Dependencies:** `colors.cpp`, editor C++/UI files, `plasma-apply-colorscheme.cpp`, QML list/filter/remove actions.
- **Integration role:** Covers install/import/edit/delete flows, preview semantics, and CLI status/errors for applying themes/accent color.
- **Risks/study notes:** Large surface area with some `fuzzy`/empty newer strings; ensure term consistency for “accent”, “scheme”, and destructive-action tooltips.

## `sources/desktop/plasma-workspace/po/vi/kcm_componentchooser.po`
- **Purpose:** Localization for Default Applications KCM (browser, mail, terminal, media apps, map, archive manager).
- **Important symbols/config:** Component chooser prompts per app type; MIME mismatch/detail overlay strings (“Open All in %1”, “Force All…”).
- **Dependencies:** `components/componentchooser*.cpp`, `applicationmodel.cpp`, `ui/*.qml`.
- **Integration role:** Bridges chooser model output with warning overlays about MIME support compatibility.
- **Risks/study notes:** Several new categories/details still untranslated; watch clarity of “force” semantics to avoid user misconfiguration.

## `sources/desktop/plasma-workspace/po/vi/kcm_cursortheme.po`
- **Purpose:** Vietnamese localization for pointer-theme KCM and `plasma-apply-cursortheme` CLI.
- **Important symbols/config:** `cursorTheme`/`cursorSize` labels renamed to pointer terminology; launch feedback options (`None`, `Static`, `Bouncing`).
- **Dependencies:** `kcmcursortheme.cpp`, `plasma-apply-cursortheme.cpp`, launch-feedback `.kcfg`, QML pages.
- **Integration role:** Localizes install/remove/apply flows and restart guidance for pointer theme changes.
- **Risks/study notes:** Terminology migration (cursor→pointer) is incomplete (`fuzzy` marks); check consistency across settings and user guidance.

## `sources/desktop/plasma-workspace/po/vi/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and apply CLI.
- **Important symbols/config:** `desktopthemesettings.kcfg` key `name`; filter labels (all/light/dark/color-scheme-compatible), remove constraints.
- **Dependencies:** `kcm.cpp`, `plasma-apply-desktoptheme.cpp`, `ui/main.qml`.
- **Integration role:** Supports install/delete/apply/list theme workflows in GUI and command line.
- **Risks/study notes:** Old PO revision (2021) with newer POT; some new UI strings remain blank/fuzzy.

## `sources/desktop/plasma-workspace/po/vi/kcm_feedback.po`
- **Purpose:** User Feedback KCM localization (privacy messaging, data visibility, central disable notice).
- **Important symbols/config:** Privacy explanatory text and link prompt; “View sent data” and module labeling.
- **Dependencies:** `ui/main.qml`, KDE KUIT markup (`<nl/>`, links).
- **Integration role:** Presents consent/context text for telemetry settings in System Settings.
- **Risks/study notes:** Sensitive/legal wording changed over time; verify translated nuance and link/action clarity.

## `sources/desktop/plasma-workspace/po/vi/kcm_fonts.po`
- **Purpose:** Localization for Fonts KCM (font families, AA, subpixel rendering, hinting, forced DPI).
- **Important symbols/config:** `fontssettings.kcfg` entries (`font`, `fixed`, `menuFont`, etc.), `forceFontDPI` on X11; subpixel/hinting enum names.
- **Dependencies:** `kxftconfig.cpp`, QML UI (`FontWidget.qml`, `main.qml`), KUIT explanatory tooltips.
- **Integration role:** Localizes both controls and technical guidance/warnings for typography rendering behavior.
- **Risks/study notes:** New warnings and display-font detection strings include untranslated/fuzzy entries; high UX impact if mixed language around advanced options.

## `sources/desktop/plasma-workspace/po/vi/kcm_icons.po`
- **Purpose:** Localization for Icon Theme KCM (install/get/remove/open theme files).
- **Important symbols/config:** `iconssettingsbase.kcfg` key `Theme`; install progress/error messages in `main.cpp`.
- **Dependencies:** Backend installer logic in `main.cpp`, front-end actions in `ui/main.qml`.
- **Integration role:** Provides user feedback during icon-theme archive validation and install/remove constraints.
- **Risks/study notes:** Some modern tooltip strings are untranslated; delete-prevention reasons should be reviewed for clarity.

## `sources/desktop/plasma-workspace/po/vi/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM and `lnftool` CLI, including day/night theme switching.
- **Important symbols/config:** `lookAndFeelPackage`, `defaultLightLookAndFeel`, `defaultDarkLookAndFeel`, automatic switching/idle interval options.
- **Dependencies:** `lookandfeelsettings.kcfg`, `tool/lnftool.cpp`, many QML dialogs (snapshot, delete confirm, selector, options).
- **Integration role:** Central text layer for applying global theme bundles and optional layout/appearance subsets.
- **Risks/study notes:** Large recent feature additions (save current theme, day/night cycle) have many untranslated strings; potential usability drop in Vietnamese locale.

## `sources/desktop/plasma-workspace/po/vi/kcm_nightlight.po`
- **Purpose:** Localization for Night Light KCM (mode scheduling and color temperature controls).
- **Important symbols/config:** Switching modes (`Always off/on`, `Sunrise and sunset`), day/night temperature sliders in Kelvin.
- **Dependencies:** `ui/main.qml`, `ui/DayNightView.qml`.
- **Integration role:** Communicates schedule transitions and live filter semantics.
- **Risks/study notes:** Several new context-tagged strings are fuzzy; ensure distinctions between “day light temperature” and “night light temperature” remain clear.

## `sources/desktop/plasma-workspace/po/vi/kcm_notifications.po`
- **Purpose:** Localization for Notifications KCM (Do Not Disturb policy, popup behavior, app/system source settings).
- **Important symbols/config:** Toggle action, per-app event config, timeout/position, history/badges/progress options.
- **Dependencies:** `kcm.cpp`, `sourcesmodel.cpp`, multiple QML pages (`ApplicationConfiguration`, `SourcesPage`, `PopupPositionDialog`).
- **Integration role:** Localizes global notification policy and per-source/event customization surfaces.
- **Risks/study notes:** Important action labels/tooltips partially untranslated/fuzzy; verify consistency for DND auto-enable conditions and per-event wording.

## `sources/desktop/plasma-workspace/po/vi/kcm_regionandlang.po`
- **Purpose:** Localization for Region & Language KCM (language order, locale formats, binary size dialects, package generation feedback).
- **Important symbols/config:** Option groups (`Language`, `Numbers`, `Time`, `Currency`, etc.), binary dialect labels (IEC/JEDEC/SI), locale-generation errors.
- **Dependencies:** Multiple backend models (`optionsmodel.cpp`, `localelistmodel.cpp`, `localegeneratorubuntu.cpp`, helper binaries), QML pages.
- **Integration role:** Connects locale selection UX with OS-level generation/install workflows and formatting previews.
- **Risks/study notes:** Many new strings empty/fuzzy (especially data-size dialect and “system does not include…” states); errors include command outputs (`%1 %2`) that require placeholder safety.

## `sources/desktop/plasma-workspace/po/vi/kcm_style.po`
- **Purpose:** Localization for Application Style KCM and GTK theme integration page.
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label style settings.
- **Dependencies:** `kcmstyle.cpp`, `gtkpage.cpp`, `stylepreview.ui`, QML popups/pages.
- **Integration role:** Supplies text for Qt style selection plus GTK theme install/preview/configuration.
- **Risks/study notes:** Mostly mature; check newer contextual titles/tooltips with fuzzy marks for consistency.

## `sources/desktop/plasma-workspace/po/vi/kcm_users.po`
- **Purpose:** Localization for Users KCM (account creation/edit/deletion, avatar, password, fingerprint enrollment).
- **Important symbols/config:** Fingerprint status/error matrix, account-type constraints, deletion safety dialogs, KWallet password prompt.
- **Dependencies:** `fingerprintmodel.cpp`, `user.cpp`, `usermodel.cpp`, many QML dialog pages.
- **Integration role:** Critical UX strings for authentication/account management and biometric setup flow.
- **Risks/study notes:** Security-sensitive phrasing and new warnings include fuzzy/untranslated lines; validate precision for destructive actions and logged-in-user constraints.

## `sources/desktop/plasma-workspace/po/vi/kcminit.po`
- **Purpose:** Localization for `kcminit` startup utility CLI.
- **Important symbols/config:** Startup module listing and specific module-run argument text.
- **Dependencies:** `main.cpp` only; primarily command-line output.
- **Integration role:** Minimal translation layer for initialization diagnostics/help.
- **Risks/study notes:** Very small surface; low risk beyond stale revision date.

## `sources/desktop/plasma-workspace/po/vi/kfontinst.po`
- **Purpose:** Extensive localization for KDE Font Installer ecosystem (KCM, viewer, printer, KIO slave, backend jobs, Unicode previews).
- **Important symbols/config:** Personal/system install scopes; enable/disable/move/delete flows; duplicate scan; preview modes; script/block names.
- **Dependencies:** Wide C++ set (`apps/*`, `kcmfontinst/*`, `kio/*`, `lib/*`, `viewpart/*`) plus FontConfig/KIO backend interactions.
- **Integration role:** Full text coverage for font lifecycle management and diagnostics across UI + service layers.
- **Risks/study notes:** Very large and old translation base; terminology consistency across technical terms (hinting, families, scripts) should be audited; many legacy strings may not match current UX wording.

## `sources/desktop/plasma-workspace/po/vi/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO virtual directory labels/errors.
- **Important symbols/config:** Root labels (“Applications”, “Programs”), unknown-folder error.
- **Dependencies:** `kio_applications.cpp`.
- **Integration role:** Affects file-manager/navigation display of application entries.
- **Risks/study notes:** Very old PO metadata (2011); likely translation style drift versus current KDE terminology.

## `sources/desktop/plasma-workspace/po/vi/kio_desktop.po`
- **Purpose:** Localization for `desktop:/` KIO label.
- **Important symbols/config:** “Desktop Folder” string.
- **Dependencies:** `kio_desktop.cpp`.
- **Integration role:** Names desktop virtual folder in file-navigation contexts.
- **Risks/study notes:** Tiny file, low complexity; mainly maintain consistency with broader desktop terminology.

