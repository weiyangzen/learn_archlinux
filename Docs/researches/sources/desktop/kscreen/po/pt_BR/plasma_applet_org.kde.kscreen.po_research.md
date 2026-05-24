# Research: sources/desktop/kscreen/po/pt_BR/plasma_applet_org.kde.kscreen.po

Source group: `group-010862-4539684196c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kscreen/po/pt_BR/hdrcalibrator.po`
- **Purpose:** Brazilian Portuguese localization for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`), including wizard navigation, luminance guidance, and accessibility labels.
- **Important symbols/config:** `%1` interpolation (notably `%1cd/m²`), `msgctxt` for semantic UI roles (`@title:window`, `@action:button`, accessibility descriptions), and retained obsolete entries (`#~`) showing wording/history changes.
- **Dependencies:** Source strings from QML/C++ HDR calibrator UI; gettext PO tooling (`Plural-Forms`, metadata headers, Lokalize generator).
- **Integration role:** User-facing text layer for HDR setup UX in Plasma/KScreen; directly impacts clarity of calibration instructions and button actions.
- **Risks:** Placeholder/units formatting sensitivity (`%1cd/m²`), quote style consistency around `“100%”`, and potential drift (`POT` is newer than `PO-Revision`), which can leave new strings untranslated.
- **Study notes:** Compare active vs `#~` obsolete strings to track HDR UX evolution (e.g., “maximum average brightness” wording changes) and validate accessibility text parity with button behavior.

### FILE: `sources/desktop/kscreen/po/pt_BR/kcm_kscreen.po`
- **Purpose:** Main pt_BR localization for the KScreen display settings module (KCM), covering layout, scaling, HDR/EDR, color pipeline, brightness, rotation, and error states.
- **Important symbols/config:** Extensive `msgctxt` usage for UI semantics; many `%1/%2/%3/%4` substitutions; plural handling (`msgid_plural`); markup-aware strings (`<nl/>`); accelerator markers (`&Keep`, `&Revert`).
- **Dependencies:** `kcm.cpp`, `output_model.cpp`, and multiple QML views (`ui/main.qml`, `ui/OutputPanel.qml`, etc.); KDE i18n formatting conventions (`kde-format`, `kde-kuit-format`).
- **Integration role:** Primary translation surface for display configuration workflows; affects safety prompts (revert timer), capability discoverability, and advanced display tuning explanations.
- **Risks:** High interpolation/formatting complexity (NBSP variants, quotes, percent/unit rendering), performance-sensitive option wording (color accuracy vs efficiency), and legacy commented strings that may confuse maintenance if behavior changes.
- **Study notes:** This file is a good map of current KScreen feature scope (HDR calibration gating, dock color-depth fallback, DDC/CI, adaptive sync, ambient light adaptation); use it to infer UI feature flags and backend constraints without code execution.

### FILE: `sources/desktop/kscreen/po/pt_BR/kscreen_common.po`
- **Purpose:** Shared/common pt_BR strings for generic screen-switch actions and built-in display naming.
- **Important symbols/config:** Compact action vocabulary from `osdaction.cpp` (external only, built-in only, mirror, extend left/right, unchanged) plus `utils.cpp` label (`Built-in Screen`).
- **Dependencies:** Common KScreen action logic used by OSD/switch flows; gettext metadata and plural rules (though no active pluralized entries here).
- **Integration role:** Canonical base wording reused across display-switch UI entry points; keeps action naming consistent system-wide.
- **Risks:** `PO-Revision` predates `POT-Creation-Date`, indicating likely unsynced catalog state; obsolete/fuzzy historical entries suggest prior terminology churn.
- **Study notes:** Treat this file as a normalization layer for action labels; check against OSD/applet catalogs to avoid divergent translations for identical actions.

### FILE: `sources/desktop/kscreen/po/pt_BR/kscreen_osd.po`
- **Purpose:** pt_BR localization for the KScreen OSD component.
- **Important symbols/config:** Single tooltip string in `qml/OsdSelector.qml` (`@info:tooltip`) guiding users to detailed display configuration.
- **Dependencies:** OSD QML selector UI; KDE translation metadata/tooling.
- **Integration role:** Minimal but important bridge from quick OSD interaction to full settings UI.
- **Risks:** Very small catalog can be overlooked during updates; any upstream string change can silently drop localization coverage.
- **Study notes:** Use as a sentinel file when auditing OSD localization completeness because scope is tiny and easy to diff over releases.

### FILE: `sources/desktop/kscreen/po/pt_BR/plasma_applet_org.kde.kscreen.po`
- **Purpose:** pt_BR localization for the Plasma KScreen applet (tray/popup), especially presentation mode and quick display actions.
- **Important symbols/config:** Pluralized enforcement messaging with reordered placeholders (`%2` app name + `%1` count), contextual strings for reasons, and action entry to open full display settings.
- **Dependencies:** `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`; applet runtime that reports presentation-mode inhibitors.
- **Integration role:** User communication layer for presentation-mode state and quick layout constraints (e.g., requiring multiple displays).
- **Risks:** `PO-Revision` is older than `POT-Creation-Date`, so untranslated/new strings are possible; plural/placeholder ordering must remain exact to avoid incorrect inhibitor messages.
- **Study notes:** Valuable for understanding applet-level policy messaging (who enforces presentation mode, why, and when layout changes are allowed).

