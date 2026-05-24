# Research: sources/desktop/plasma-workspace/po/bs/kcm_componentchooser.po

Source group: `group-012721-eb626d1c6fe7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/bs/freespacenotifier.po`
- **Purpose:** Bosnian localization for Plasma’s low-disk-space notifier UI, settings, and notifications.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (from `freespacenotifier.kcfg`), actions like “Open in Filelight/File Manager”, and partition-specific warning templates with `%1/%2/%3`.
- **Dependencies:** `freespacenotifier.cpp`, `module.cpp`, `freespacenotifier_prefs_base.ui`, KDE i18n (`kde-format`), plural rules for Bosnian.
- **Integration role:** Supplies translated strings for notifier popup, KCM settings page, and threshold explanation text.
- **Risks:** Many `fuzzy` and empty `msgstr` entries; punctuation changed to ellipsis (`…`) in source may desync old translations; warning text placeholders must remain exact.
- **Study notes:** Verify all `%`/MiB messaging consistency and confirm new partition-specific warnings are fully translated.

### `sources/desktop/plasma-workspace/po/bs/kcm_autostart.po`
- **Purpose:** Bosnian localization for the Autostart KCM (apps/scripts/systemd unit status and control).
- **Important symbols/config:** Validation errors (`absolute url`, existence/readability), unit states (`Running`, `Failed`, etc.), QML actions (`Add New`, login/logout scripts, logs refresh).
- **Dependencies:** `autostartmodel.cpp`, `unit.cpp`, `ui/main.qml`, `ui/entry.qml`; systemd-oriented status/log strings.
- **Integration role:** Text layer for managing startup entries, script selection dialogs, and runtime state presentation.
- **Risks:** Large number of untranslated/fuzzy strings; changed terminology (URL vs path) may cause semantic mismatch; operational labels (Start/Stop) must be precise.
- **Study notes:** Prioritize translating action labels and error strings first since they directly affect usability.

### `sources/desktop/plasma-workspace/po/bs/kcm_colors.po`
- **Purpose:** Bosnian localization for color-scheme KCM, color-scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`, tint/contrast options, CLI messages for apply/list/invalid color.
- **Dependencies:** Multiple UI and code surfaces (`colors.cpp`, `editor/*.cpp`, `editor/*.ui`, `ui/main.qml`, `plasma-apply-colorscheme.cpp`).
- **Integration role:** Covers both GUI editing workflow and command-line theme application feedback.
- **Risks:** Very broad surface area with many new strings still empty/fuzzy; technical tooltip text is long and error-prone; color-role terminology must remain internally consistent.
- **Study notes:** Audit placeholder fidelity (`%1`, `%2`) and ensure newer accent-color/wallpaper options have clear Bosnian wording.

### `sources/desktop/plasma-workspace/po/bs/kcm_componentchooser.po`
- **Purpose:** Bosnian localization for default-application chooser (browser, mail, file manager, terminal, media, map, etc.).
- **Important symbols/config:** Component prompts (`Select default ...`), MIME capability warnings, “Open All in %1”/force-open actions, category labels (Internet/Multimedia/Documents/Utilities).
- **Dependencies:** `components/componentchooser*.cpp`, `ui/main.qml`, `ui/ComponentOverlay.qml`.
- **Integration role:** Human-facing text for default app assignment and MIME compatibility diagnostics.
- **Risks:** Many fuzzy/empty entries, especially detail and warning flows; MIME-related guidance can become confusing if partially translated.
- **Study notes:** Validate consistency between category labels and per-component labels; test `%1/%2` MIME warning readability.

### `sources/desktop/plasma-workspace/po/bs/kcm_cursortheme.po`
- **Purpose:** Bosnian localization for pointer theme KCM and `plasma-apply-cursortheme` CLI.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, install/remove prompts, restart-session warnings, launch feedback dialog options and timeouts.
- **Dependencies:** `kcmcursortheme.cpp`, `plasma-apply-cursortheme.cpp`, `launchfeedbacksettings.kcfg`, `ui/*.qml`, `xcursor/xcursortheme.cpp`.
- **Integration role:** Provides text for pointer theme management plus launch-feedback behavior settings.
- **Risks:** Some wording appears to mix “icon theme” vs “pointer theme”; several empty strings remain; restart requirement messaging is critical and must be clear.
- **Study notes:** Focus on terminology cleanup (pointer/cursor/icon) and plural forms for seconds.

### `sources/desktop/plasma-workspace/po/bs/kcm_desktoptheme.po`
- **Purpose:** Bosnian localization for Plasma Style (desktop theme) KCM and CLI apply tool.
- **Important symbols/config:** `name` in `desktopthemesettings.kcfg`, install/remove status, theme listing/apply messages, filter labels (all/light/dark/color-scheme compatible).
- **Dependencies:** `kcm.cpp`, `plasma-apply-desktoptheme.cpp`, `ui/main.qml`.
- **Integration role:** Translates theme browsing, installation, deletion constraints, and command-line feedback.
- **Risks:** Several fuzzy/new strings not translated; “Plasma style” vs “theme” naming can drift.
- **Study notes:** Check destructive-action tooltips (“cannot delete active/system-installed”) for clarity and consistency with other KCMs.

### `sources/desktop/plasma-workspace/po/bs/kcm_fonts.po`
- **Purpose:** Bosnian localization for Fonts KCM (font roles, anti-aliasing, hinting, subpixel rendering, DPI forcing).
- **Important symbols/config:** `forceFontDPI` (X11), `font/fixed/smallestReadableFont/toolBarFont/menuFont/activeFont`; subpixel/hinting option labels (`Vendor default`, `RGB`, `Full`, etc.).
- **Dependencies:** `fontssettings.kcfg`, `fontsaasettingsbase.kcfg`, `kxftconfig.cpp`, `ui/main.qml`, `ui/FontWidget.qml`.
- **Integration role:** Primary text for font role selection and rendering-quality configuration.
- **Risks:** Complex explanatory tooltips are mostly untranslated; incorrect rendering terminology can mislead users; minimum-size safeguards (4pt) require accurate translation.
- **Study notes:** Review all advice text about scaling vs DPI to avoid conflicting guidance.

### `sources/desktop/plasma-workspace/po/bs/kcm_icons.po`
- **Purpose:** Bosnian localization for icon theme KCM.
- **Important symbols/config:** `Theme` key, install-from-file/get-new/remove tooltips, archive validation/install progress messages.
- **Dependencies:** `iconssettingsbase.kcfg`, `main.cpp`, `ui/main.qml`.
- **Integration role:** User-facing strings for icon theme discovery, installation, and deletion constraints.
- **Risks:** Several new UI strings are untranslated; one typo-like Bosnian translation exists (“Ovaa datoteka...”).
- **Study notes:** Ensure consistency with other appearance modules’ wording for install/remove dialogs.

### `sources/desktop/plasma-workspace/po/bs/kcm_lookandfeel.po`
- **Purpose:** Bosnian localization for Global Theme (Look-and-Feel) KCM and `lnftool`.
- **Important symbols/config:** `lookAndFeelPackage`, light/dark alternates, automatic switching by time/idle, idle interval, snapshot/save-current-theme workflow.
- **Dependencies:** `lookandfeelsettings.kcfg`, `tool/lnftool.cpp`, extensive `ui/*.qml` (day/night, selector, options, deletion, snapshot).
- **Integration role:** Central text layer for applying full theme bundles and day/night automation.
- **Risks:** Many untranslated strings in new workflows (day/night, snapshot, granular apply options); potential user confusion around destructive layout reset warnings.
- **Study notes:** Validate policy text for “desktop layout will delete current panels/widgets” because it is high-impact UX copy.

### `sources/desktop/plasma-workspace/po/bs/kcm_style.po`
- **Purpose:** Bosnian localization for Application Style KCM (Qt widget style, GTK theme bridge, toolbar/menu icon options).
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, `toolButtonStyle`, `toolButtonStyleOtherToolbars`; GTK archive validation.
- **Dependencies:** `kcmstyle.cpp`, `gtkpage.cpp`, `stylesettings.kcfg`, `ui/main.qml`, `ui/GtkStylePage.qml`, `ui/EffectSettingsPopup.qml`.
- **Integration role:** Text for styling controls across Qt and GNOME/GTK theming integration.
- **Risks:** Fuzzy entries around key labels (“Below icon”, etc.); errors in style application must be clearly translated to avoid silent failure confusion.
- **Study notes:** Check terminology harmonization between “style”, “theme”, and “application style” across Qt/GTK sections.

### `sources/desktop/plasma-workspace/po/bs/kcminit.po`
- **Purpose:** Bosnian localization for `kcminit` startup initialization tool.
- **Important symbols/config:** CLI descriptions for listing startup modules and running a specific module.
- **Dependencies:** `main.cpp` only (small, CLI-focused catalog).
- **Integration role:** Translates command-line help/identity for control-module startup initialization.
- **Risks:** Low functional risk due to small scope; mostly legacy wording.
- **Study notes:** Ensure terminology (“configuration module”, “startup”) stays aligned with current Plasma startup docs.

### `sources/desktop/plasma-workspace/po/bs/kfontinst.po`
- **Purpose:** Bosnian localization for full font-management stack: installer, printer, viewer, KCM, backend/KIO errors.
- **Important symbols/config:** install scope choice (personal/system), duplicate scan flows, enable/disable/move/delete operations, filter criteria, Unicode block/script names, preview modes.
- **Dependencies:** Wide code surface (`apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/*`, `viewpart/*`), heavy placeholder/plural usage.
- **Integration role:** End-user and admin text for virtually all font lifecycle operations and diagnostics.
- **Risks:** Very high complexity; many confirmation/error strings where mistranslation can cause destructive mistakes; heavy plural logic in Bosnian must remain correct.
- **Study notes:** Prioritize critical action dialogs and backend error mapping first, then consistency-check Unicode/script terminology.

### `sources/desktop/plasma-workspace/po/bs/kio_applications.po`
- **Purpose:** Bosnian localization for `applications:/` KIO virtual directory.
- **Important symbols/config:** Root labels (“Applications”, “Programs”) and unknown-folder error.
- **Dependencies:** `kio_applications.cpp`.
- **Integration role:** Provides localized names/messages in virtual app browser paths.
- **Risks:** Minimal scope; low risk.
- **Study notes:** Confirm label choice matches current Plasma menu vocabulary for Bosnian users.

