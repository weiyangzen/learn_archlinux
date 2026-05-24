# Research: sources/desktop/kscreen/po/uk/plasma_applet_org.kde.kscreen.po

Source group: `group-010876-c46e21405fe2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/po/uk/hdrcalibrator.po`

- **Purpose**: Ukrainian localization for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`) in KScreen/Plasma display settings.
- **Important symbols/config**:
  - PO header metadata: `POT-Creation-Date: 2026-05-07`, `PO-Revision-Date: 2026-02-24`, Ukrainian plural rule (`nplurals=4`).
  - UI strings for calibration wizard controls: `Next`, `Cancel`, `Done`, accessibility descriptions, luminance labels (`%1cd/m²`), and Windows HDR compatibility checkbox.
  - Contains obsolete entries (`#~`) indicating prior wording/feature naming.
- **Dependencies**:
  - Runtime string lookup via KDE i18n (`kde-format`) from QML/C++ source locations.
  - Placeholder substitution (`%1`) must match source formatting.
- **Integration role**:
  - Provides localized text for HDR setup UX and safety guidance (brightness limits, calibration completion).
  - Supports accessibility text in button descriptions.
- **Risks**:
  - Unit formatting inconsistency risk (`%1cd/m²` vs translated `%1 кд/м²` spacing).
  - Subtle mistranslation in technical wording can mislead calibration decisions.
  - Obsolete entries may confuse maintainers if not periodically cleaned.
- **Study notes**:
  - Track changes to HDR flow strings in `Main.qml` to keep translations semantically aligned.
  - Verify technical terms: “luminance”, “paper white”, “average brightness” consistency across related PO files.

## `sources/desktop/kscreen/po/uk/kcm_kscreen.po`

- **Purpose**: Main Ukrainian localization for KScreen KCM (Display Configuration module), covering both backend errors (`kcm.cpp`, `output_model.cpp`) and extensive QML UI.
- **Important symbols/config**:
  - Header is current (`POT-Creation-Date: 2026-05-08`, `PO-Revision-Date: 2026-05-08`).
  - Core UI domains present: screen identification, apply/revert timer with plural forms, arrangement editing, orientation, resolution/refresh, HDR/EDR, ICC profiles, scaling, adaptive sync, overscan, RGB range, brightness, DDC/CI, tearing.
  - Pluralized entries (`msgid_plural`) and many context-qualified strings (`msgctxt`) reduce ambiguity.
  - Obsolete block (`#~`) captures historical feature text and deprecated tooltips.
- **Dependencies**:
  - KDE i18n/QML extraction pipeline; exact placeholder/token preservation (`%1`, `%2`, `%3`, `%4`, `%1%`).
  - Correct Ukrainian plural logic is critical for countdown and app-count messages.
- **Integration role**:
  - Primary localization surface for display management UX in Plasma settings.
  - Bridges low-level display capabilities (driver limits/dock behavior) to user-facing explanations.
- **Risks**:
  - High churn area: display/HDR features evolve quickly; stale translations can desync with semantics.
  - Technical tooltip mistranslations can cause wrong user choices (performance vs color accuracy).
  - Non-breaking space formatting in geometry strings can regress if editors normalize whitespace.
- **Study notes**:
  - Prioritize review of HDR/color-management strings and warnings after each POT update.
  - Validate msgctxt-sensitive duplicates (“None”, “Automatic”, “%1%”) for consistent domain-specific meaning.

## `sources/desktop/kscreen/po/uk/kscreen_common.po`

- **Purpose**: Shared Ukrainian strings for common KScreen actions, especially OSD action labels and generic display naming.
- **Important symbols/config**:
  - Compact set from `osdaction.cpp` and `utils.cpp`: external-only, built-in-only, mirror, extend left/right, unchanged, built-in screen label.
  - Header dates: `POT-Creation-Date: 2025-11-17`, `PO-Revision-Date: 2025-06-14`.
  - Contains obsolete legacy action names (`Switch to laptop screen`, `Unify outputs`).
- **Dependencies**:
  - Consumed by components reusing shared action vocabulary (OSD/shortcut flows).
- **Integration role**:
  - Ensures consistent terminology across modules for layout-switch actions.
- **Risks**:
  - Directional wording (“left/right of built-in”) must match compositor behavior and UI diagrams.
  - If shared terms drift from KCM wording, users may see inconsistent action names.
- **Study notes**:
  - Cross-check with `kcm_kscreen.po` and OSD files for terminology parity (mirror/replicate/extend).

## `sources/desktop/kscreen/po/uk/kscreen_osd.po`

- **Purpose**: Ukrainian localization for KScreen on-screen display component, currently minimal.
- **Important symbols/config**:
  - Single tooltip string from `qml/OsdSelector.qml:108`: “Configure displays in more detail”.
  - Header dates aligned with late 2025 POT/revision.
- **Dependencies**:
  - OSD QML component and KDE i18n runtime.
- **Integration role**:
  - Provides the bridge text from quick OSD to full display settings.
- **Risks**:
  - Small file but high-visibility entry; awkward phrasing directly affects discoverability.
- **Study notes**:
  - Monitor for future OSD feature expansion; this file may grow and need terminology sync with KCM labels.

## `sources/desktop/kscreen/po/uk/plasma_applet_org.kde.kscreen.po`

- **Purpose**: Ukrainian localization for Plasma KScreen applet (tray/widget), especially presentation mode and quick layout selection.
- **Important symbols/config**:
  - Strings from `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`.
  - Includes pluralized enforcement message for “N other applications”.
  - Header indicates **staleness**: `POT-Creation-Date: 2026-05-04` vs `PO-Revision-Date: 2021-11-10`.
- **Dependencies**:
  - Plasma applet QML + KDE i18n plural/context handling.
- **Integration role**:
  - User-facing quick controls outside System Settings: presentation mode toggle/status and shortcut to full display config.
- **Risks**:
  - Likely untranslated/newly changed source strings due very old revision date.
  - Presentation-mode enforcement messages are semantically sensitive; plural/case errors degrade clarity.
- **Study notes**:
  - High-priority candidate for translation refresh against current POT.
  - Compare terminology with KCM (“Configure Display Settings…”, layout wording) for consistent UX across entry points.

