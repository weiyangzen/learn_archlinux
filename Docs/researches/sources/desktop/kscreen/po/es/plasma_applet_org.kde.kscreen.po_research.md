# Research: sources/desktop/kscreen/po/es/plasma_applet_org.kde.kscreen.po

Source group: `group-010835-2c9e6c30719b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kscreen/po/es/hdrcalibrator.po`
- **Purpose:** Spanish localization catalog for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`), covering wizard navigation, accessibility text, and luminance guidance.
- **Important symbols/configuration:** Standard PO header metadata (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Plural-Forms: nplurals=2; plural=n != 1;`), translator identity, and `kde-format`/`msgctxt` usage for UI-context-safe translation.
- **Dependencies:** KDE i18n/gettext toolchain, runtime string lookup from QML/C++ sources, and placeholder substitution for `%1` numeric luminance values.
- **Integration role:** Supplies locale `es` strings for HDR onboarding/calibration UX in KScreen; includes both visible labels and accessible descriptions.
- **Risks:** Placeholder formatting must remain exact (`%1cd/m²`); context-sensitive strings (especially Windows calibration compatibility text) are easy to mistranslate semantically; accessibility strings can drift from button behavior.
- **Study notes:** Track source references (`Main.qml` line anchors) when upstream UI text changes; validate long instructional strings for line-wrap and terminology consistency (`luminancia`, `brillo`, `HDR`).

### `sources/desktop/kscreen/po/es/kcm_kscreen.po`
- **Purpose:** Main Spanish localization for the KScreen KCM (display settings module), spanning backend errors (`kcm.cpp`, `output_model.cpp`) and large QML UI surface.
- **Important symbols/configuration:** Rich `msgctxt` usage (`@label`, `@info`, `@option:check`, etc.), pluralized entries, keyboard accelerators (`&Keep`, `&Revert`, `Enable &HDR`), and many `%1` placeholder-driven dynamic labels.
- **Dependencies:** KCM backend state/errors, output model formatting, and multiple QML views (`OutputPanel.qml`, `Panel.qml`, `Orientation.qml`, etc.); gettext plural/placeholder logic is critical.
- **Integration role:** This is the core Spanish text layer for display arrangement, HDR/EDR, ICC profiles, scaling, refresh rates, adaptive sync/backlight, brightness/DDC-CI, and X11 behavior messaging.
- **Risks:** One plural entry appears inverted/grammatically wrong for Spanish singular case (`Will revert ... %1 second(s)` has `msgstr[0]` as plural wording); any `%1`/`%2` mistakes would break runtime formatting; accelerator collisions are possible in dense forms.
- **Study notes:** Prioritize QA on pluralized and parameterized strings; verify technical terms stay consistent across related controls (`color accuracy`, `bits per color`, `adaptive sync`, `overscan`).

### `sources/desktop/kscreen/po/es/kscreen_common.po`
- **Purpose:** Shared Spanish catalog for common KScreen actions (especially quick display-layout choices and built-in screen naming).
- **Important symbols/configuration:** Small PO with action-oriented strings mapped from `osdaction.cpp` and `utils.cpp`.
- **Dependencies:** Common code paths used by OSD/action selection logic.
- **Integration role:** Provides consistent localized labels for preset display behaviors (external-only, built-in-only, mirror, extend left/right, unchanged).
- **Risks:** Because this is shared/common, minor wording changes can affect multiple UI entry points simultaneously.
- **Study notes:** Keep terminology aligned with KCM and OSD catalogs (`pantalla integrada`, `duplicar`, `extender`).

### `sources/desktop/kscreen/po/es/kscreen_osd.po`
- **Purpose:** Spanish localization for KScreen OSD component, currently containing tooltip text for deeper configuration entry.
- **Important symbols/configuration:** Minimal PO metadata plus one `msgctxt "@info:tooltip"` string from `qml/OsdSelector.qml`.
- **Dependencies:** OSD QML component runtime localization loading.
- **Integration role:** Bridges quick OSD interaction to full display settings workflow via localized guidance.
- **Risks:** Single-string catalog means any regression is highly visible and has no nearby context redundancy.
- **Study notes:** Check consistency with equivalent “configure displays” wording in applet/KCM catalogs.

### `sources/desktop/kscreen/po/es/plasma_applet_org.kde.kscreen.po`
- **Purpose:** Spanish localization for the Plasma display applet (presentation mode controls and quick screen layout UI).
- **Important symbols/configuration:** Applet/QML-focused strings, pluralized enforcement messages with `%1/%2`, and standard PO header metadata.
- **Dependencies:** Plasma applet QML (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`) plus presentation-mode state from external apps/system.
- **Integration role:** User-facing quick controls for presentation mode and shortcut into full display configuration.
- **Risks:** `PO-Revision-Date` predates `POT-Creation-Date` (possible stale translation drift); one plural translation appears grammatically inconsistent for singular (`%1 aplicación ... están`); source English singular itself is awkward, increasing translation ambiguity.
- **Study notes:** Re-audit plural entries tied to enforcement counts/apps; confirm strings still match current applet behavior and any newly added source msgids since the newer POT.

