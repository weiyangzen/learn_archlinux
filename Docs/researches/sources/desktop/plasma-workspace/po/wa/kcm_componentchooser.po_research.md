# Research: sources/desktop/plasma-workspace/po/wa/kcm_componentchooser.po

Source group: `group-013097-e692fd3b0260`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/wa/freespacenotifier.po`
- **Purpose:** Walloon localization for Plasma’s low-disk-space notifier UI, settings, and warning messages.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (from `freespacenotifier.kcfg`), plus actions like “Open in Filelight”, “Open in File Manager”, “Configure Warning…”.
- **Dependencies:** Tied to notifier/backend code in `freespacenotifier.cpp`, `module.cpp`, `.kcfg`, and `.ui` files.
- **Integration role:** Supplies user-visible strings for disk-threshold preferences and partition-specific warning notifications (root/home/other partition).
- **Risks:** Many empty/fuzzy translations; `PO-Revision-Date` is very old (2010) vs recent POT date, so user-facing Walloon coverage is likely incomplete or outdated.
- **Study notes:** Observe transition from older wording (“Open File Manager”, “Configure Warning”) to newer labels and dual-threshold logic (MiB + percentage).

### `sources/desktop/plasma-workspace/po/wa/kcm_autostart.po`
- **Purpose:** Walloon translation for the Session Autostart KCM (apps/scripts/systemd units).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp` (absolute URL, exists, file, readable), unit states in `unit.cpp` (Running/Starting/Failed), and QML actions (`Add New`, Login/Logout scripts, start/stop, logs).
- **Dependencies:** Autostart model + QML frontend + systemd/journal integration implied by start/stop unit controls and log refresh.
- **Integration role:** Localizes UI for creating/removing autostart entries and inspecting runtime status.
- **Risks:** Heavy untranslated surface (many `msgstr ""`) and fuzzy carryovers from legacy KDE wording; status/logging strings are especially important for diagnostics.
- **Study notes:** Module reflects newer architecture: script buckets (login/pre-startup/logout) plus systemd unit control in the same UI.

### `sources/desktop/plasma-workspace/po/wa/kcm_colors.po`
- **Purpose:** Localization for color-scheme management, editor, and CLI apply tool.
- **Important symbols/config:** `colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper`; CLI strings from `plasma-apply-colorscheme.cpp`; editor dialogs and preview labels.
- **Dependencies:** KCM UI (`ui/main.qml`), editor subtool (`editor/*`), config (`colorssettings.kcfg`), import/install flows in `colors.cpp`.
- **Integration role:** Central i18n for selecting, previewing, editing, installing, and applying schemes/accent color.
- **Risks:** Very large mixed-age catalog; many fuzzy/empty entries can produce partial English UI. Accent-color and wallpaper-derived behavior are newer and likely undertranslated.
- **Study notes:** Includes both interactive KCM and command-line workflow (`list`, `apply theme`, `apply accent`), useful for automation docs.

### `sources/desktop/plasma-workspace/po/wa/kcm_componentchooser.po`
- **Purpose:** Translation for default-app chooser (browser, mail, calendar, media, terminal, etc.).
- **Important symbols/config:** Per-component chooser labels (`Select default ...`), MIME support warning/overlay messaging, “Open All in %1” and “Force All to Open in %1”.
- **Dependencies:** Component chooser backends (`components/componentchooser*.cpp`) and QML UI (`ui/main.qml`, `ComponentOverlay.qml`).
- **Integration role:** Localizes default application assignment and MIME compatibility diagnostics.
- **Risks:** Many new strings untranslated; fuzzy old translations may not match modern category names and semantics.
- **Study notes:** Not just picker UI; also exposes mismatch handling when selected app does not advertise required MIME types.

### `sources/desktop/plasma-workspace/po/wa/kcm_cursortheme.po`
- **Purpose:** Walloon localization for pointer theme KCM and launch-feedback settings.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, launch feedback timeout keys, install/remove theme flows, CLI `plasma-apply-cursortheme` messages.
- **Dependencies:** Theme installer backend, QML UI, xcursor theme handling (`xcursortheme.cpp`), launch feedback dialog.
- **Integration role:** Covers both pointer theme lifecycle and startup animation feedback options.
- **Risks:** Some messaging still uses older icon-theme wording in places (fuzzy artifacts), and many untranslated modern strings.
- **Study notes:** Restart-session requirement is explicitly surfaced in multiple messages; size availability fallback is also user-visible.

### `sources/desktop/plasma-workspace/po/wa/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) management.
- **Important symbols/config:** Current style key (`desktopthemesettings.kcfg` name), install/remove/apply feedback, CLI `plasma-apply-desktoptheme`, filtering (`All/Light/Dark/Color scheme compatible`).
- **Dependencies:** KCM backend (`kcm.cpp`), QML main page, CLI helper.
- **Integration role:** Provides strings for selecting/applying/removing Plasma styles and installing from archive/KDE Store.
- **Risks:** Old translation base (2011) with many modern untranslated strings; potential mixed terminology (“theme”, “Plasma style”).
- **Study notes:** Includes “Follows color scheme” behavior hint, indicating style/color-scheme interaction surfaced at UI level.

### `sources/desktop/plasma-workspace/po/wa/kcm_fonts.po`
- **Purpose:** Localization for font configuration KCM (font roles + rendering pipeline options).
- **Important symbols/config:** Font role keys (`font`, `fixed`, `smallestReadableFont`, `toolBarFont`, `menuFont`, `activeFont`), AA/subpixel/hinting/DPI labels and warnings.
- **Dependencies:** Core logic in `kxftconfig.cpp`; QML interface in `ui/main.qml`; kcfg for persistent settings.
- **Integration role:** User-facing language for typography choices and rasterization controls.
- **Risks:** Incorrect tuning has UX impact; untranslated explanatory tooltips reduce safe usage of DPI/subpixel options.
- **Study notes:** Modern guidance steers users toward global scale rather than extreme font sizes or forced DPI.

### `sources/desktop/plasma-workspace/po/wa/kcm_icons.po`
- **Purpose:** Localization for icon theme selection/installation/removal.
- **Important symbols/config:** Current theme key (`iconssettingsbase.kcfg` `Theme`), archive validation/install messages, install progress strings.
- **Dependencies:** Backend in `main.cpp`, QML UI (`ui/main.qml`), theme archive handling.
- **Integration role:** Localizes icon-theme lifecycle management and guardrails (cannot remove active/system theme).
- **Risks:** Mixed legacy vocabulary and untranslated new strings; user may see partial localization during install errors.
- **Study notes:** Older advanced icon-effect configuration appears as obsolete entries, reflecting simplification in current UI.

### `sources/desktop/plasma-workspace/po/wa/kcm_style.po`
- **Purpose:** Translation for application widget style KCM, including GTK style bridge and toolbar/icon options.
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label styles; GTK theme archive install/preview strings.
- **Dependencies:** C++ backend (`kcmstyle.cpp`, `gtkpage.cpp`), QML pages (`main.qml`, `GtkStylePage.qml`, `EffectSettingsPopup.qml`).
- **Integration role:** Provides localized controls for Qt style selection plus GNOME/GTK theme harmonization.
- **Risks:** Fuzzy legacy entries and empty modern strings can confuse option semantics (e.g., toolbar label modes).
- **Study notes:** Contains explicit error path for failed style application and per-style configuration dialog load failure.

### `sources/desktop/plasma-workspace/po/wa/kcminit.po`
- **Purpose:** Localization for `KCMInit` startup utility CLI.
- **Important symbols/config:** Program description, startup module listing option, specific module execution option.
- **Dependencies:** `main.cpp` command-line interface for Control Module initialization.
- **Integration role:** Minimal but important for startup diagnostics and scripted invocation.
- **Risks:** Small file, but old translation date; any CLI option changes may lag.
- **Study notes:** Scope is narrow: initialization orchestration, not a user-facing settings panel.

### `sources/desktop/plasma-workspace/po/wa/kfontinst.po`
- **Purpose:** Large localization catalog for KDE font installer/manager/viewer/printer stack.
- **Important symbols/config:** Install location choice (personal/system), duplicate scanning, enable/disable/move/delete workflows, backend job states/errors, font metadata classes, Unicode block/script labels.
- **Dependencies:** Multiple components (`apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/Fc*`, `viewpart/*`), including backend daemon and KIO font protocol.
- **Integration role:** End-to-end i18n for font lifecycle operations, previews, grouping, filtering, and printing.
- **Risks:** High complexity + many confirmations/errors; translation gaps can affect destructive actions (delete/move/disable) and troubleshooting.
- **Study notes:** Includes rich technical vocabulary (font weights/widths/slants, Unicode categories), useful for cross-checking terminology consistency.

### `sources/desktop/plasma-workspace/po/wa/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO slave labels and errors.
- **Important symbols/config:** Root labels (“Applications”, “Programs”) and unknown-folder error.
- **Dependencies:** `kio_applications.cpp` protocol implementation.
- **Integration role:** Provides names/error text when browsing virtual application entries.
- **Risks:** Very small file; risk is mostly stale phrasing, low functional impact.
- **Study notes:** Straightforward protocol-level i18n with minimal surface.

### `sources/desktop/plasma-workspace/po/wa/klipper.po`
- **Purpose:** Translation for Klipper clipboard manager UI, settings, history model, action system, and QML popup.
- **Important symbols/config:** History size, selection/clipboard sync behavior, text/non-text save policy, action popup timing, regex-based actions/commands, QR code and edit flows, starred history items.
- **Dependencies:** `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.cpp`, QML pages under `declarative/qml`, and `klipper.kcfg`.
- **Integration role:** Core localization for clipboard UX and automation triggers (pattern-match actions).
- **Risks:** Very high user-facing density; untranslated/fuzzy strings can degrade comprehension of privacy/history behavior and command execution semantics.
- **Study notes:** Module now distinguishes selection vs clipboard precisely and adds modern features (QR export, star filtering, richer action-menu controls).

### `sources/desktop/plasma-workspace/po/wa/krdb.po`
- **Purpose:** Localization for `krdb` generated resource/header text.
- **Important symbols/config:** Header template `# created by KDE Plasma, %1`.
- **Dependencies:** `krdb.cpp` output generation.
- **Integration role:** Mainly affects generated file comments, useful for provenance/debug context.
- **Risks:** Minimal functional risk; mostly cosmetic metadata text.
- **Study notes:** Reflects branding update from older KDE wording to explicit “KDE Plasma”.

