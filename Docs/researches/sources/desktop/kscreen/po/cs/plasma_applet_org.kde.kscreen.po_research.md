# Research: sources/desktop/kscreen/po/cs/plasma_applet_org.kde.kscreen.po

Source group: `group-010829-c44c6267d26f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kscreen/po/cs/hdrcalibrator.po`
- **Purpose:** Czech localization catalog for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`) in KScreen.
- **Important symbols/config:**
  - Standard PO header fields plus `Plural-Forms: nplurals=3` for Czech.
  - UI/action strings for wizard flow: `Next`, `Cancel`, `Done`, calibration guidance, luminance labels (`%1cd/m²`), Windows-HDR compatibility toggle.
  - Several `msgstr` entries are still empty, especially newer HDR guidance/accessibility text.
- **Dependencies:** KDE i18n pipeline (`kde-format`), gettext PO tooling, QML/C++ source identifiers and placeholder formatting (`%1`).
- **Integration role:** Provides runtime Czech text for HDR calibration UI; impacts usability and accessibility descriptions in Plasma display settings.
- **Risks:**
  - Untranslated strings fallback to English, creating mixed-language UX.
  - Placeholder or unit formatting (`%1cd/m²`) must stay exact; translation mistakes can break rendering/meaning.
  - Accessibility descriptions left untranslated reduce non-visual UX quality.
- **Study notes:** Cross-check with `Main.qml` around referenced lines for context-sensitive wording and ensure all empty `msgstr` are intentional vs backlog.

### `sources/desktop/kscreen/po/cs/kcm_kscreen.po`
- **Purpose:** Main Czech translation catalog for the KScreen KCM (System Settings display module), covering core display configuration UI and errors.
- **Important symbols/config:**
  - Broad surface area: `kcm.cpp`, `output_model.cpp`, and many QML files (`ui/main.qml`, `ui/OutputPanel.qml`, etc.).
  - Contains critical operational strings: apply/revert flows, validation errors, display arrangement, HDR/EDR, ICC profiles, scaling, refresh/adaptive sync, brightness/DDC/CI.
  - Includes pluralized revert countdown and many `%1` placeholders; multiple tooltip/help strings remain untranslated.
  - Has obsolete entry (`#~`) indicating historical message churn.
- **Dependencies:** KScreen backend state/model, Plasma QML components, gettext plural rules and placeholder substitution, KUIT markup (`<nl/>`).
- **Integration role:** Primary localization layer for display management UX; directly affects user safety prompts (revert timer), advanced display features, and discoverability of settings.
- **Risks:**
  - Empty `msgstr` for new/technical explanations can confuse Czech users in advanced HDR/color workflows.
  - Translator lag: `PO-Revision-Date` (2025-12-19) vs `POT-Creation-Date` (2026-05-08) implies partially updated catalog.
  - Terminology consistency risk across related controls (HDR, color resolution, scaling modes) if mixed translated/untranslated.
  - Markup-sensitive strings (`<nl/>`) must preserve structure to avoid UI formatting issues.
- **Study notes:** Prioritize untranslated high-impact tooltips and warnings; verify Czech terminology consistency across `OutputPanel.qml`, `Panel.qml`, and `ColorProfileSelector.qml`.

### `sources/desktop/kscreen/po/cs/kscreen_common.po`
- **Purpose:** Shared/common Czech strings used by KScreen components (OSD actions, utility labels).
- **Important symbols/config:**
  - OSD action labels from `osdaction.cpp` (external only, built-in only, mirror, extend left/right, unchanged).
  - Utility label `Built-in Screen` from `utils.cpp`.
  - Several core action strings currently untranslated.
- **Dependencies:** Shared code paths in KScreen common library; gettext catalog loading by multiple consumers.
- **Integration role:** Supplies baseline wording reused across OSD/selection flows; consistency here propagates to multiple interfaces.
- **Risks:**
  - Missing translations in common catalog can leak English into multiple UIs.
  - Older revision date (2024-08-20) vs POT (2025-11-17) suggests stale coverage.
- **Study notes:** Treat this file as a high-leverage localization target because one fix can improve several dependent UIs.

### `sources/desktop/kscreen/po/cs/kscreen_osd.po`
- **Purpose:** Czech localization for KScreen OSD-specific QML text.
- **Important symbols/config:**
  - Contains a single tooltip string from `qml/OsdSelector.qml`: “Configure displays in more detail” (already translated).
  - Modern PO metadata aligned with 2026 revision.
- **Dependencies:** OSD QML selector component and KDE i18n runtime.
- **Integration role:** Adds contextual guidance in quick OSD display selector, linking quick actions to full configuration.
- **Risks:** Minimal technical risk due to tiny scope; risk is mainly drift if source string changes and single-entry file is overlooked.
- **Study notes:** Low maintenance burden; verify this file when OSD selector UX changes.

### `sources/desktop/kscreen/po/cs/plasma_applet_org.kde.kscreen.po`
- **Purpose:** Czech translations for the Plasma KScreen applet (panel widget), especially presentation mode and quick display actions.
- **Important symbols/config:**
  - Strings from `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`.
  - Includes pluralized enforcement message with Czech plural branches; some branches remain empty.
  - Contains user-facing power-management explanation and multi-display eligibility warning, with untranslated entries.
- **Dependencies:** Plasma applet QML, presentation-mode state providers (apps enforcing mode), gettext plural handling.
- **Integration role:** Localizes quick-access display/presentation controls in panel applet, complementing full KCM.
- **Risks:**
  - Very stale translation timestamp (`PO-Revision-Date: 2021-11-11`) vs POT 2026 indicates significant untranslated drift.
  - Empty plural `msgstr` entries can produce poor or fallback output in enforcement status text.
  - Mixed-language panel UX likely, especially around newer behaviors.
- **Study notes:** Highest localization debt among these files; prioritize completing empty entries and validating plural forms in live applet scenarios.

