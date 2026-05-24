# Research: sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/kwin-rules-main-n-akregator.png

Source group: `group-011142-e202d4fab782`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/kopete-chat-attribute.png`
- **Purpose:** Russian-localized screenshot asset for KWin/KControl “window-specific” docs, likely illustrating a Kopete chat-window attribute setting.
- **Important symbols/config:** PNG structure present (`IHDR`, `pHYs`, `IDAT`, `IEND`); raster image, binary-only content.
- **Dependencies:** Referenced by nearby localized doc sources (likely DocBook/XML in same `po/ru/docs/.../windowspecific` tree); requires image-capable doc viewer/export pipeline.
- **Integration role:** Visual evidence/example in the RU manual flow for rule/attribute selection.
- **Risks:** Not text-searchable; accessibility loss without alt text in caller docs; screenshot can drift from actual UI; binary diffs are noisy.
- **Study notes:** Confirm exact caller files and captions; verify checksum and loadability; check if screenshot still matches current KWin/Kopete UI.

## `sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/kopete-chat-info.png`
- **Purpose:** Screenshot for “chat info” state/context in Kopete-related window rules documentation.
- **Important symbols/config:** Valid PNG chunk sequence observed; binary image payload only.
- **Dependencies:** Same localized documentation pipeline and cross-file references by filename.
- **Integration role:** Supports explanatory steps where “info” panel/state is shown.
- **Risks:** Localization mismatch if UI strings changed; stale visual guidance; impossible to review semantics in plain-text diffs.
- **Study notes:** Map this filename to its exact doc paragraph; verify image dimensions/render quality in generated docs.

## `sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/kopete-info.png`
- **Purpose:** General Kopete info screenshot used in RU window-specific docs.
- **Important symbols/config:** PNG with standard core chunks; encoded pixels in `IDAT`.
- **Dependencies:** Document source references and packaging/install rules for KDE docs.
- **Integration role:** Context screenshot for Kopete window identification/rule creation workflow.
- **Risks:** If file renamed/removed, broken doc image links; if outdated UI, user confusion.
- **Study notes:** Check for duplicate/near-duplicate assets (`kopete-chat-info` vs `kopete-info`) and possible consolidation.

## `sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/kwin-detect-window.png`
- **Purpose:** Screenshot likely showing KWin “Detect Window Properties” dialog/action.
- **Important symbols/config:** PNG binary asset with expected chunk markers.
- **Dependencies:** Referenced from window-rules help text; depends on doc generator preserving relative image paths.
- **Integration role:** Key visual for teaching property capture during rule setup.
- **Risks:** High UX impact if stale, because “detect” dialogs are procedural; any corruption immediately breaks an important doc step.
- **Study notes:** Prioritize validation of this image in rendered output and confirm workflow still matches current KWin UI.

## `sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/kwin-kopete-rules.png`
- **Purpose:** Screenshot likely of KWin rules applied to Kopete window class/type.
- **Important symbols/config:** PNG raster; no embedded text semantics visible in source.
- **Dependencies:** Same RU docs path; likely co-used with `kwin-rule-editor.png` and `kwin-rules-main*.png`.
- **Integration role:** Bridges app-specific example (Kopete) with KWin rule system.
- **Risks:** Example may become obsolete if Kopete identifiers/classes changed.
- **Study notes:** Verify that rule fields shown in screenshot still exist and names align with translated text.

## `sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/kwin-rule-editor.png`
- **Purpose:** Screenshot of KWin rule editor UI.
- **Important symbols/config:** PNG file with full chunk lifecycle (`IHDR`..`IEND`).
- **Dependencies:** Core image in tutorial-like sections; likely referenced multiple times.
- **Integration role:** Primary visual anchor for editing/adding per-window rules.
- **Risks:** This is likely the most critical screenshot for correctness; stale controls/tabs can invalidate instructions.
- **Study notes:** Check whether this should be refreshed for current KDE/KWin version; compare with current editor layout.

## `sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/kwin-rules-main-n-akregator.png`
- **Purpose:** Main rules-page screenshot with Akregator example (per filename).
- **Important symbols/config:** PNG binary; no machine-readable UI text in repository.
- **Dependencies:** Linked by localized page discussing main rules list and app example.
- **Integration role:** Demonstrates rule listing/selection state with a concrete app.
- **Risks:** App naming/version drift (Akregator UI/class names) can desync with instructions.
- **Study notes:** Confirm whether Akregator is still the intended example app in the source text.

## `sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/kwin-rules-main.png`
- **Purpose:** Main KWin rules screen screenshot (generic, non-app-specific).
- **Important symbols/config:** PNG with normal chunk markers and binary image stream.
- **Dependencies:** Broadly reused by window-rules documentation sections.
- **Integration role:** Baseline screenshot for navigation/orientation in the rules module.
- **Risks:** Any UI redesign makes this screenshot misleading; binary-only asset blocks text-level review.
- **Study notes:** Use as reference point when auditing all related screenshots for consistency and recency.

