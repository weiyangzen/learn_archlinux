# Research: sources/desktop/qtbase/doc/global/tools-doc-front-page/images/platform-and-toolchain.png

Source group: `group-013407-53eeae2fce0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/doc/global/tools-doc-front-page/images/api-reference.png`
- Purpose: Optional large front-page icon for an API/reference category.
- Important symbols/configuration: PNG, `76x80`, `8-bit RGBA`, non-interlaced.
- Dependencies: Meant for QDoc `\inlineimage` usage (typically under `icons/...` in consuming docs).
- Integration role: Not referenced by current template file [tool-name.qdoc](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/doc/global/tools-doc-front-page/tool-name.qdoc).
- Risks: Taller-than-75 assets can break row visual balance in fixed-layout tables.
- Study notes: Good candidate when replacing `TUTORIALS` with `REFERENCE` (as suggested in [README.md](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/doc/global/tools-doc-front-page/README.md)).

### `sources/desktop/qtbase/doc/global/tools-doc-front-page/images/app-development.png`
- Purpose: Optional large icon for app-development topic buckets.
- Important symbols/configuration: PNG, `130x75`, `8-bit RGBA`, non-interlaced.
- Dependencies: QDoc inline image path in downstream tool docs.
- Integration role: Not used in this template by default.
- Risks: Very wide aspect ratio can create uneven perceived spacing vs 75x75 icons.
- Study notes: Best for custom top-row cards with short headings.

### `sources/desktop/qtbase/doc/global/tools-doc-front-page/images/build-32x32.png`
- Purpose: Small icon for “ALL TOPICS” category cards.
- Important symbols/configuration: PNG, `32x32`, `8-bit RGBA`, non-interlaced.
- Dependencies: Referenced by `\inlineimage icons/build-32x32.png`.
- Integration role: Used directly in [tool-name.qdoc:59](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/doc/global/tools-doc-front-page/tool-name.qdoc:59).
- Risks: Replacing with non-32px art will misalign the icon row.
- Study notes: Serves as one of three default category anchors in the lower table.

### `sources/desktop/qtbase/doc/global/tools-doc-front-page/images/demo-32x32.png`
- Purpose: Small icon for demo/how-to category.
- Important symbols/configuration: PNG, `32x32`, `8-bit RGBA`, non-interlaced.
- Dependencies: Referenced via QDoc `\inlineimage`.
- Integration role: Used in [tool-name.qdoc:58](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/doc/global/tools-doc-front-page/tool-name.qdoc:58).
- Risks: Style mismatch if replaced with flat/non-alpha icon compared with sibling assets.
- Study notes: Part of the default lower-row triad.

### `sources/desktop/qtbase/doc/global/tools-doc-front-page/images/folder-32x32.png`
- Purpose: Optional small icon for grouped/topic-index sections.
- Important symbols/configuration: PNG, `32x32`, `8-bit RGBA`, non-interlaced.
- Dependencies: Only consumed if manually referenced in a QDoc page.
- Integration role: Not referenced by template defaults.
- Risks: Unused-asset drift (can become stale with icon style updates).
- Study notes: Useful if “ALL TOPICS” is reorganized as navigation by folder/category.

### `sources/desktop/qtbase/doc/global/tools-doc-front-page/images/getting-started.png`
- Purpose: Primary top-row card icon for “GETTING STARTED”.
- Important symbols/configuration: PNG, `75x75`, `8-bit RGBA`, non-interlaced.
- Dependencies: QDoc `\inlineimage icons/getting-started.png`.
- Integration role: Used in [tool-name.qdoc:21](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/doc/global/tools-doc-front-page/tool-name.qdoc:21).
- Risks: Any size change can visibly unbalance the 3-column hero row.
- Study notes: This and other top-row defaults are the UX baseline from template guidance.

### `sources/desktop/qtbase/doc/global/tools-doc-front-page/images/ide.png`
- Purpose: Optional large icon for IDE-oriented topic clusters.
- Important symbols/configuration: PNG, `97x75`, `8-bit RGBA`, non-interlaced.
- Dependencies: Inline QDoc image usage in downstream docs.
- Integration role: Not used in current template.
- Risks: Width differs from sibling defaults; can shift visual rhythm in fixed table cells.
- Study notes: Candidate for tool-specific front pages (Qt Creator-like docs).

### `sources/desktop/qtbase/doc/global/tools-doc-front-page/images/installation.png`
- Purpose: Primary top-row card icon for “INSTALLATION”.
- Important symbols/configuration: PNG, `97x75`, `8-bit RGBA`, non-interlaced.
- Dependencies: QDoc `\inlineimage icons/installation.png`.
- Integration role: Used in [tool-name.qdoc:20](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/doc/global/tools-doc-front-page/tool-name.qdoc:20).
- Risks: README says “copy images to images folder” while template path uses `icons/...`; path convention mismatch can cause missing assets.
- Study notes: Verify consuming project folder layout (`icons/` vs `images/`) during integration.

### `sources/desktop/qtbase/doc/global/tools-doc-front-page/images/paste_general-32x32.png`
- Purpose: Optional small icon (clipboard/paste semantics) for topic cards.
- Important symbols/configuration: PNG, `32x32`, `8-bit RGBA`, non-interlaced.
- Dependencies: Manual `\inlineimage` wiring in QDoc.
- Integration role: Not referenced by default template.
- Risks: Semantic ambiguity; may confuse users if used without matching label text.
- Study notes: Keep for specialized docs where paste/import workflows are first-class.

### `sources/desktop/qtbase/doc/global/tools-doc-front-page/images/platform-and-toolchain.png`
- Purpose: Optional large icon for platform/toolchain documentation sections.
- Important symbols/configuration: PNG, `121x75`, `8-bit RGBA`, non-interlaced.
- Dependencies: QDoc inline image reference in customized pages.
- Integration role: Not used in `tool-name.qdoc`.
- Risks: Wide format can dominate adjacent cards if mixed with narrower art.
- Study notes: Good fit when top row includes environment/setup instead of tutorials.

### `sources/desktop/qtbase/doc/global/tools-doc-front-page/images/settings-32x32.png`
- Purpose: Small icon for configuration/settings topic category.
- Important symbols/configuration: PNG, `32x32`, `8-bit RGBA`, non-interlaced.
- Dependencies: Referenced by QDoc inline image macro.
- Integration role: Used in [tool-name.qdoc:60](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/doc/global/tools-doc-front-page/tool-name.qdoc:60).
- Risks: If replaced with inconsistent line weight, bottom-row icon cohesion drops.
- Study notes: Third default anchor icon in “ALL TOPICS” section.

### `sources/desktop/qtbase/doc/global/tools-doc-front-page/images/tutorials.png`
- Purpose: Primary top-row card icon for “TUTORIALS”.
- Important symbols/configuration: PNG, `91x75`, `8-bit RGBA`, non-interlaced.
- Dependencies: QDoc `\inlineimage icons/tutorials.png`.
- Integration role: Used in [tool-name.qdoc:22](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/doc/global/tools-doc-front-page/tool-name.qdoc:22).
- Risks: If tutorials are replaced by reference content but icon is not changed, UX labeling drifts.
- Study notes: README explicitly allows replacing tutorials with other topic types.

### `sources/desktop/qtbase/doc/global/tools-doc-front-page/images/web-32x32.png`
- Purpose: Optional small icon for web-related topic groups.
- Important symbols/configuration: PNG, `32x32`, `8-bit gray+alpha` (not RGBA), non-interlaced.
- Dependencies: Manual QDoc inline image usage.
- Integration role: Not referenced by template defaults.
- Risks: Different color model from other 32x32 icons can render with inconsistent tone after automated processing.
- Study notes: If visual inconsistency appears, normalize to RGBA during asset refresh.

