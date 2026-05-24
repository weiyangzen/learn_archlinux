# Research: sources/desktop/plasma-workspace/po/fa/kcm_componentchooser.po

Source group: `group-012797-86b0efcb88a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/fa/freespacenotifier.po`

- **Purpose**: Persian localization for Plasma free-space warning UI (notifications, actions, and settings labels).
- **Important symbols/config**:
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
  - Strings tied to `freespacenotifier.cpp`, `module.cpp`, `.kcfg`, and `freespacenotifier_prefs_base.ui`.
  - Key runtime messages include `%1/%2/%3` placeholders for partition name, MiB, and percent.
- **Dependencies**: KDE i18n pipeline (`kde-format`), KConfig (`minimumSpace`, `minimumSpacePercentage`, `enableNotification`), and UI/QML/Qt widgets.
- **Integration role**: Supplies localized text for low-disk-space detection module and its config UI.
- **Risks**:
  - Multiple `fuzzy` and empty `msgstr` entries; newer UX strings likely not fully translated.
  - Old `PO-Revision-Date` (2016) vs recent POT date implies drift.
  - Placeholder accuracy is critical in warning strings.
- **Study notes**: Prioritize untranslated/fuzzy entries related to actions (“Open in Filelight”, “Configure Warning…”) and threshold explanation text.

---

## `sources/desktop/plasma-workspace/po/fa/kcm_autostart.po`

- **Purpose**: Persian localization for Autostart KCM, including app/script startup management and systemd unit status/log UI.
- **Important symbols/config**:
  - Validation/error strings from `autostartmodel.cpp` (`absolute url`, existence/readability checks).
  - Runtime unit states from `unit.cpp` (`Running`, `Starting`, `Failed`, etc.).
  - UI actions in `ui/main.qml` and `ui/entry.qml` (`Add New`, `Login Script…`, `Remove entry`, log refresh).
- **Dependencies**: systemd unit management, journal/log retrieval, KDE KCM/QML frontend.
- **Integration role**: Localizes both configuration-time and runtime-status surfaces for user autostart items.
- **Risks**:
  - Many missing translations and fuzzy carry-overs from older KDE wording.
  - Terminology shifted from older KDE session concepts to modern Plasma/systemd model; legacy wording may mislead.
- **Study notes**: Review strings with accessibility contexts (`@action`, `@label`) and log/error flows for completeness.

---

## `sources/desktop/plasma-workspace/po/fa/kcm_colors.po`

- **Purpose**: Persian localization for Color Scheme KCM, editor dialogs, preview widgets, and CLI tool `plasma-apply-colorscheme`.
- **Important symbols/config**:
  - `colorssettings.kcfg` keys: `colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper`.
  - Extensive preview/editor vocabulary in `editor/*.ui`, `scmeditor*.cpp`.
  - CLI feedback strings for scheme apply/list/error paths.
- **Dependencies**: KConfig, color scheme file handling (`*.colors`), editor utilities, Plasma session apply tool.
- **Integration role**: Translates both interactive UI and command-line status/error output for theme/color operations.
- **Risks**:
  - Very old translation base (2007) with major feature expansion (accent color, wallpaper-derived accent, new filters).
  - High volume of fuzzy/untranslated strings; inconsistent modern terminology likely.
  - UX-critical warnings (contrast, read-only scheme, overwrite confirmation) may be missing.
- **Study notes**: Segment work by module: installer/errors, accent-color UX, editor tabs/options, CLI messages.

---

## `sources/desktop/plasma-workspace/po/fa/kcm_componentchooser.po`

- **Purpose**: Persian localization for default application/component chooser (browser, email, terminal, PDF viewer, etc.).
- **Important symbols/config**:
  - Component selectors in `components/componentchooser*.cpp`.
  - MIME-support mismatch diagnostics in `ui/main.qml` + `ComponentOverlay.qml`.
  - Actions like “Open All in %1” / “Force All to Open in %1”.
- **Dependencies**: MIME association system, desktop entry metadata, Plasma KCM QML.
- **Integration role**: Localizes default-app assignment workflow and compatibility warnings.
- **Risks**:
  - Newer MIME capability diagnostics likely untranslated.
  - Some legacy translations were KDE-era; modern labels (“Map”, “Phone Numbers”) may be inconsistent.
- **Study notes**: Verify `%1/%2` placeholder fidelity in MIME warning/detail messages.

---

## `sources/desktop/plasma-workspace/po/fa/kcm_cursortheme.po`

- **Purpose**: Persian localization for pointer theme KCM, install/remove flows, launch feedback settings, and `plasma-apply-cursortheme`.
- **Important symbols/config**:
  - `cursorthemesettings.kcfg`: `cursorTheme`, `cursorSize`.
  - Launch feedback settings (`cursorTimeout`, `taskbarTimeout`) and QML labels.
  - CLI strings for listing/applying themes and size fallback.
- **Dependencies**: icon/cursor theme archives, Plasma session apply utility, launch feedback subsystem.
- **Integration role**: Covers pointer theme management end-to-end (UI + CLI).
- **Risks**:
  - Message inconsistency (“icon theme archive” text in cursor context) may reflect source-level wording reuse and can confuse translators.
  - Restart-required notices must be precise; currently fuzzy in places.
- **Study notes**: Focus on archive validation/install errors and delete constraints (active/system-installed theme protections).

---

## `sources/desktop/plasma-workspace/po/fa/kcm_desktoptheme.po`

- **Purpose**: Persian localization for Plasma Style (desktop theme) KCM and `plasma-apply-desktoptheme`.
- **Important symbols/config**:
  - `desktopthemesettings.kcfg`: current style name.
  - Install/remove/apply/list messages across `kcm.cpp` and CLI tool.
  - UI filters: all/light/dark/color-scheme-compatible themes.
- **Dependencies**: Plasma theme packages (`*.zip`, `*.tar.gz`, `*.tar.bz2`), session theme apply logic.
- **Integration role**: User-facing language for style selection, installation, and cleanup.
- **Risks**:
  - Old PO revision with many empty/fuzzy current strings.
  - Potential terminology mismatch between “Theme”, “Plasma Style”, and legacy “desktop theme”.
- **Study notes**: Normalize terminology consistently across tooltips, buttons, and error output.

---

## `sources/desktop/plasma-workspace/po/fa/kcm_fonts.po`

- **Purpose**: Persian localization for font configuration KCM (font roles, anti-aliasing, hinting, subpixel rendering, DPI).
- **Important symbols/config**:
  - `fontsaasettingsbase.kcfg`: `forceFontDPI` (X11-specific note).
  - `fontssettings.kcfg`: role-specific fonts (`font`, `fixed`, `smallestReadableFont`, `toolBarFont`, `menuFont`, `activeFont`).
  - Enumerations in `kxftconfig.cpp` for subpixel/hinting modes.
- **Dependencies**: Qt/KDE font settings backend, rendering stack differences (X11 emphasis), KCM QML UI.
- **Integration role**: Localizes configuration guidance and guardrails for readable/usable font settings.
- **Risks**:
  - Strong warning/help text is long and nuanced; partial translation can cause misconfiguration.
  - Very old translation base vs many newer usability messages (global scale guidance, display-font warning).
- **Study notes**: Audit all tooltip-rich strings first; they carry critical behavior guidance.

---

## `sources/desktop/plasma-workspace/po/fa/kcm_icons.po`

- **Purpose**: Persian localization for icon theme KCM (install/get/remove/open theme flows).
- **Important symbols/config**:
  - `iconssettingsbase.kcfg`: active icon theme name.
  - Install pipeline messages in `main.cpp` (temp file, download, archive validation, partial success).
  - Delete constraints in QML (active/system-installed protections).
- **Dependencies**: icon theme archives and installer backend.
- **Integration role**: Text layer for icon theme lifecycle management.
- **Risks**:
  - Several modern strings are untranslated; action labels may appear mixed-language.
  - Old legacy strings retained in obsolete block; may indicate conceptual drift from current UI.
- **Study notes**: Validate consistency between progress strings (“Installing …”) and completion/error states.

---

## `sources/desktop/plasma-workspace/po/fa/kcm_style.po`

- **Purpose**: Persian localization for application style KCM, including GTK style integration and icon/toolbar display options.
- **Important symbols/config**:
  - `stylesettings.kcfg`: `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label policies.
  - GTK archive validation (`gtkpage.cpp`) and style apply errors.
  - QML pages for GTK theme install/preview/get-new and toolbar/icon behavior.
- **Dependencies**: Qt style plugins, optional GTK theming bridge, KCM frontend.
- **Integration role**: Bridges style settings across Qt/Plasma and GTK app appearance.
- **Risks**:
  - Older Persian terminology (“KDE”) may conflict with current “Plasma/GNOME/GTK” wording.
  - If GTK strings remain untranslated, mixed UX appears in a highly visible settings page.
- **Study notes**: Check option semantics around toolbar labels (“None/Text/Beside/Below”) for exactness.

---

## `sources/desktop/plasma-workspace/po/fa/kcminit.po`

- **Purpose**: Persian localization for `KCMInit` CLI utility that runs startup initialization for control modules.
- **Important symbols/config**:
  - Program identity/help strings in `main.cpp` (`List modules...`, `Configuration module to run`).
- **Dependencies**: KCM startup init execution path; command-line usage/help.
- **Integration role**: Minimal but foundational startup utility localization.
- **Risks**:
  - Typo-like translation issue in description (“اجرا میکنپ”) suggests quality/accuracy gap.
  - Mostly static, but incorrect help text can confuse troubleshooting.
- **Study notes**: Low volume file; quick high-confidence cleanup candidate.

---

## `sources/desktop/plasma-workspace/po/fa/kfontinst.po`

- **Purpose**: Large Persian localization surface for KDE Font Installer/Manager stack (install, print, preview, groups, filtering, backend/KIO errors).
- **Important symbols/config**:
  - User-scope choice strings (personal vs system-wide install).
  - Operational states from `JobRunner` (install/move/enable/disable/update/remove).
  - KIO error semantics from `kio/KioFonts.cpp` (permissions, invalid font, duplicate, backend failures).
  - Unicode/script/block labels in `UnicodeBlocks.h` and `UnicodeScripts.h`.
- **Dependencies**: Fontconfig stack, KIO fonts backend, system daemon, font viewer/print tools, group management UI.
- **Integration role**: Core localization for a complex module spanning GUI, backend operations, and low-level font metadata.
- **Risks**:
  - Very high string volume + many fuzzy/legacy entries increases inconsistency risk.
  - Security/permission/auth messages must be exact; mistranslation impacts user decisions.
  - Plural handling appears partly modernized; verify both plural forms in Persian outputs.
- **Study notes**: Triage by severity: backend errors and destructive-action confirmations first, then workflow labels, then long Unicode taxonomy lists.

---

## `sources/desktop/plasma-workspace/po/fa/kio_applications.po`

- **Purpose**: Persian localization for `kio_applications` virtual directory labels/errors.
- **Important symbols/config**:
  - Top-level labels: “Applications” / “Programs”.
  - Error string: unknown application folder.
- **Dependencies**: KIO worker for applications namespace.
- **Integration role**: Provides localized names/errors in file-manager style navigation of app entries.
- **Risks**:
  - Small file, low risk; mostly complete.
- **Study notes**: Verify consistency of “Applications/Programs” with other Plasma locations for terminology uniformity.

