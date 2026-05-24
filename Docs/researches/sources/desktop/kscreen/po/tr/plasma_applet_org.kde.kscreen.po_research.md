# Research: sources/desktop/kscreen/po/tr/plasma_applet_org.kde.kscreen.po

Source group: `group-010875-e5b4b2a3abd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kscreen/po/tr/hdrcalibrator.po`
- **Purpose:** Turkish localization catalog for the KScreen HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`), including wizard actions, accessibility descriptions, luminance guidance, and Windows-HDR compatibility text.
- **Important symbols/config:** Standard PO header; `Plural-Forms: nplurals=2; plural=(n > 1);`; rich `msgctxt` usage (`@title:window`, `@action:button`, accessibility contexts); `%1` placeholder appears in luminance limits (`%1cd/m²`).
- **Dependencies:** KDE i18n/gettext PO pipeline, QML string extraction, runtime KScreen localization loader.
- **Integration role:** Provides user-facing strings for HDR calibration UX; directly affects clarity/safety of brightness calibration steps.
- **Risks:** Placeholder/spacing consistency (`%1cd/m²` vs `%1 cd/m²`), possible metadata typo variants in translator address, and obsolete entries indicate recently changed source text that may need periodic sync checks.
- **Study notes:** Verify runtime rendering of `%1` + unit formatting in Turkish and validate accessibility text coverage for each wizard button state.

### `sources/desktop/kscreen/po/tr/kcm_kscreen.po`
- **Purpose:** Main Turkish translation file for the KScreen KCM (Display Settings), covering output arrangement, scaling, HDR/EDR, color management, refresh/overscan, tearing, brightness, and fallback/error messaging.
- **Important symbols/config:** Very broad `msgctxt` use for UI semantics; plural handling for countdown revert text; many formatted tokens (`%1`, `%1 × %2`, `%1%`, `%3:%4`), KUIT markup (`<nl/>`) tooltips, and model-derived labels from `output_model.cpp`.
- **Dependencies:** KCM backend (`kcm.cpp`, `output_model.cpp`), multiple QML components (`ui/*.qml`), KDE formatting/KUIT, gettext tooling.
- **Integration role:** Core locale surface for Plasma display configuration; translation quality directly impacts correctness of advanced display controls and user decision-making.
- **Risks:** Several percent-format translations show `%%1` for source `%1%` (high placeholder-order/format risk), one apparent acronym typo in translation text (`DCC/CI` vs `DDC/CI`), and high string volume raises regression risk when upstream UI evolves.
- **Study notes:** Prioritize placeholder QA (especially `%1%`), validate KUIT tooltip rendering, and run msgfmt/l10n checks for format-token mismatches.

### `sources/desktop/kscreen/po/tr/kscreen_common.po`
- **Purpose:** Shared Turkish strings for common KScreen actions (external/internal only, mirror, extend left/right, unchanged) and generic output naming (`Built-in Screen`).
- **Important symbols/config:** Compact PO with stable action verbs; header uses same Turkish plural rule.
- **Dependencies:** `osdaction.cpp` and `utils.cpp` shared by OSD/picker flows.
- **Integration role:** Supplies canonical wording reused across display-switch actions, helping maintain terminology consistency across modules.
- **Risks:** Small file but high visibility; any wording ambiguity affects quick-switch UX. Metadata includes minor translator-address inconsistency variant.
- **Study notes:** Compare these action labels with OSD/applet wording to keep command vocabulary consistent (“mirror”, “extend”, “built-in”).

### `sources/desktop/kscreen/po/tr/kscreen_osd.po`
- **Purpose:** Turkish localization for KScreen OSD-specific UI text (currently tooltip-level content in snippet).
- **Important symbols/config:** Minimal catalog; single contextual tooltip entry (`@info:tooltip`) tied to `qml/OsdSelector.qml`.
- **Dependencies:** QML OSD selector component and KDE localization runtime.
- **Integration role:** Bridges quick OSD interaction to deeper KCM settings via explanatory tooltip.
- **Risks:** Very low coverage file means missing/new strings can become noticeable quickly if upstream expands OSD UI.
- **Study notes:** Monitor POT updates for newly added OSD actions; this file may need frequent small syncs.

### `sources/desktop/kscreen/po/tr/plasma_applet_org.kde.kscreen.po`
- **Purpose:** Turkish strings for the Plasma KScreen applet, especially presentation mode state/reason messaging and entry points to display settings/layout.
- **Important symbols/config:** Applet/QML-focused messages; pluralized enforcement notice with `%1/%2` placeholders; legacy metadata shows older revision date.
- **Dependencies:** `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`, Plasma applet localization.
- **Integration role:** User-facing quick-control layer for display/session behavior (presentation mode) outside full KCM.
- **Risks:** `PO-Revision-Date` (2023-12-09) lags far behind `POT-Creation-Date` (2026-05-04), suggesting potential stale/missing translations; plural sentence punctuation in translation appears malformed (`,.`), which may ship visibly.
- **Study notes:** Run completeness/fuzzy audit against current POT and review plural strings for grammar/punctuation polish in live applet contexts.

