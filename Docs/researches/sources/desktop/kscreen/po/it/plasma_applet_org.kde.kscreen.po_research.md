# Research: sources/desktop/kscreen/po/it/plasma_applet_org.kde.kscreen.po

Source group: `group-010849-a8994da38b54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/po/it/hdrcalibrator.po`

**Purpose**
- Italian localization for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`) in KScreen.
- Covers wizard navigation, accessibility descriptions, luminance guidance, and Windows-HDR compatibility option text.

**Important symbols/configuration**
- Standard PO header fields: `POT-Creation-Date`, `PO-Revision-Date`, `Plural-Forms`, `X-Generator`.
- Placeholder-bearing strings such as `%1cd/m²` must preserve formatting exactly.
- Uses context markers (`msgctxt`) for UI semantics (`@title:window`, `@action:button`, accessibility descriptions).

**Dependencies**
- Bound to source string keys in `Main.qml` and `hdrcalibrator.cpp`.
- Depends on KDE i18n tooling behavior (`kde-format`, Lokalize workflow).

**Integration role**
- Provides runtime Italian UI text for HDR calibration and associated explanatory/tooltip content.
- Includes old obsolete entries (`#~`) that document historical wording changes.

**Risks**
- Placeholder/unit coupling risk (`%1cd/m²`) if translators alter spacing/token shape.
- Potential mistranslation nuance in brightness guidance can mislead user calibration behavior.
- Obsolete strings may cause confusion during maintenance if mistaken for active entries.

**Study notes**
- Compare active vs obsolete luminance terms (“maximum average brightness” vs “maximum brightness”) to track product terminology evolution.
- Verify accessibility strings remain aligned with button actions across wizard pages.

---

## `sources/desktop/kscreen/po/it/kcm_kscreen.po`

**Purpose**
- Main Italian localization catalog for the KScreen KCM (display configuration module), spanning backend errors, output model labels, and full QML settings UI.

**Important symbols/configuration**
- Extensive use of contexts for disambiguation (`@label`, `@info:tooltip`, `@item:inlistbox`, etc.).
- Pluralized confirmation countdown (`msgid_plural`) for revert timer.
- Heavy placeholder usage: `%1`, `%2`, `%3:%4`, `%1%`, and rich text markers (`<nl/>`) in KUIT-formatted tooltips.
- Contains many modern display features: HDR/EDR, ICC profile handling, adaptive sync/backlight, DDC/CI, color resolution limits, X11 scaling mode, tearing option.

**Dependencies**
- Maps to multiple implementation files: `kcm.cpp`, `output_model.cpp`, and many QML components under `ui/`.
- Depends on KDE formatting/rendering rules for KUIT and contextualized strings.

**Integration role**
- Supplies nearly all end-user Italian text for monitor setup, apply/revert workflow, capability explanations, and advanced color/brightness controls.
- Acts as translation layer for both stateful warnings and hardware-capability-dependent UI messaging.

**Risks**
- High placeholder density increases breakage risk if tokens/order are altered.
- Terminology consistency risk across closely related concepts (HDR vs EDR, color accuracy vs efficiency, global vs per-output scale).
- One visible semantic issue: Italian tooltip for sRGB intensity says “contenuti non sRGB,” which may conflict with source meaning (“sRGB content”).
- Very old `PO-Revision` drift in some historic entries (obsolete block) can hide outdated terminology patterns.

**Study notes**
- Prioritize QA on strings with technical consequences (HDR calibration gating, dock-induced 8-bit automatic reduction, X11 scaling caveats).
- Validate punctuation/ellipsis style consistency (`…` vs `...`) and capitalization across action labels.
- Review obsolete block for migration history but exclude from active UX validation scope.

---

## `sources/desktop/kscreen/po/it/kscreen_common.po`

**Purpose**
- Shared Italian strings for common KScreen actions, mainly OSD display-layout choices and built-in screen naming.

**Important symbols/configuration**
- Compact set of action labels from `osdaction.cpp` and a device label from `utils.cpp`.
- Includes obsolete and fuzzy historical entries at the end.

**Dependencies**
- Consumed by common OSD/action code paths rather than full KCM UI.
- Tied to exact source keys in core helper/action files.

**Integration role**
- Provides canonical wording for quick display-switching actions (external-only, built-in-only, mirror, extend left/right, unchanged).

**Risks**
- Action wording ambiguity can affect quick-switch usability if phrasing is unclear.
- Presence of fuzzy obsolete entries indicates previous unresolved translation quality in older strings.

**Study notes**
- Ensure directional wording (“left/right of built-in screen”) matches actual compositor layout behavior.
- Keep “Built-in Screen” translation consistent with KCM and applet catalogs.

---

## `sources/desktop/kscreen/po/it/kscreen_osd.po`

**Purpose**
- Italian localization for the standalone OSD module snippet shown here.

**Important symbols/configuration**
- Contains one tooltip string from `qml/OsdSelector.qml`.
- Standard PO metadata with recent revision close to POT date.

**Dependencies**
- Depends on OSD QML component using this tooltip key.

**Integration role**
- Adds discoverability text guiding users to open detailed display settings.

**Risks**
- Minimal technical risk due to single-string scope.
- If phrasing diverges from KCM naming, discoverability coherence can suffer.

**Study notes**
- Cross-check wording against KCM entry points (“Configure Display Settings…”) for consistency in user mental model.

---

## `sources/desktop/kscreen/po/it/plasma_applet_org.kde.kscreen.po`

**Purpose**
- Italian localization for the Plasma KScreen applet: presentation mode status/toggles and quick screen layout selection.

**Important symbols/configuration**
- Includes pluralized enforcement message with reordered placeholders (`%2` + `%1`) in context-aware string.
- Strings tied to `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`.
- Metadata shows old revision date (`2021-11-30`) versus newer POT date (`2026-05-04`), suggesting lag.

**Dependencies**
- Integrated with Plasma applet UI and presentation-mode state providers (including app-enforced reasons).

**Integration role**
- User-facing text for quick access actions from panel applet and presentation-mode behavior explanation.

**Risks**
- Stale translation risk due to large POT/PO date gap; likely missing newer msgids not shown in this partial.
- Plural/context strings are sensitive to placeholder ordering; errors could produce awkward enforcement notices.
- Minor grammatical/style quality issues can reduce clarity in critical power-management messaging.

**Study notes**
- Run update/merge check against current template to identify untranslated or fuzzy new entries.
- Verify consistency of “presentation mode” phrasing across singular/plural/enforced-by-app variants.

