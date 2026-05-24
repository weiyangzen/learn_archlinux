# Research: sources/desktop/qtbase/doc/global/template/images/Qt-footer_shadow.png

Source group: `group-013403-b99d19e19deb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/doc/global/template/images/Qt-dark_gradient.png`
- **Purpose:** 1x150 vertical RGBA gradient strip asset.
- **Key config/symbols:** PNG, Adobe XMP metadata (`Photoshop CS6`), tiny tiling-style dimension.
- **Dependencies/integration:** No direct references found in `qtbase/doc/global` CSS or qdocconf packaging lists.
- **Risks/study notes:** Likely legacy/unused in current offline template path; safe candidate for usage audit before deletion.

## `sources/desktop/qtbase/doc/global/template/images/Qt-footer-bg.jpg`
- **Purpose:** 100x100 JPEG footer background tile candidate.
- **Key config/symbols:** JPEG + EXIF/XMP (`Photoshop CS6`).
- **Dependencies/integration:** No direct references found in current `doc/global` template CSS/config.
- **Risks/study notes:** Legacy asset risk; confirm older template variants before pruning.

## `sources/desktop/qtbase/doc/global/template/images/Qt-footer_shadow.png`
- **Purpose:** 5000x18 RGBA horizontal shadow strip for footer-like separators.
- **Key config/symbols:** Very wide PNG; Adobe XMP metadata.
- **Dependencies/integration:** No direct references in current checked CSS/qdocconf.
- **Risks/study notes:** Large width implies historical full-page chrome usage; likely dead unless referenced by older HTML templates.

## `sources/desktop/qtbase/doc/global/template/images/Qt-gradient.png`
- **Purpose:** 1x150 RGBA gradient strip.
- **Key config/symbols:** PNG, Adobe XMP metadata.
- **Dependencies/integration:** No direct usage hits in current `doc/global` styles/config.
- **Risks/study notes:** Appears redundant with `Qt-dark_gradient.png`; potential duplicate legacy gradient.

## `sources/desktop/qtbase/doc/global/template/images/Qt-header-bg.jpg`
- **Purpose:** 195x195 JPEG header background tile candidate.
- **Key config/symbols:** JPEG + EXIF/XMP (`Photoshop CS6`).
- **Dependencies/integration:** No direct references found in active template CSS/qdocconf.
- **Risks/study notes:** Likely from earlier visual theme pass; verify historical branches if cleanup is planned.

## `sources/desktop/qtbase/doc/global/template/images/Qt-logo.png`
- **Purpose:** 74x88 RGBA Qt logo asset.
- **Key config/symbols:** PNG with XMP metadata.
- **Dependencies/integration:** No direct reference in current `doc/global` template configs/styles.
- **Risks/study notes:** Coexists with `logo.png`; likely superseded branding asset.

## `sources/desktop/qtbase/doc/global/template/images/arrow.png`
- **Purpose:** 44x24 RGBA arrow graphic.
- **Key config/symbols:** PNG + XMP metadata.
- **Dependencies/integration:** No `doc/global` usage hit for this exact filename.
- **Risks/study notes:** Looks duplicative vs `arrow_bc.png`; unused asset risk.

## `sources/desktop/qtbase/doc/global/template/images/arrow_bc.png`
- **Purpose:** Breadcrumb/navigation separator arrow.
- **Key config/symbols:** Used as background in `.navigationbar li a, .navigationbar td a`.
- **Dependencies/integration:** Referenced by `offline.css`, `offline-dark.css`, and included via `HTML.extraimages` + `qhp.extraFiles` in `html-config.qdocconf`.
- **Risks/study notes:** Core offline nav dependency; breaking/removing impacts breadcrumb rendering and packaged docs.

## `sources/desktop/qtbase/doc/global/template/images/arrow_down.png`
- **Purpose:** 10x5 small down-arrow glyph.
- **Key config/symbols:** RGB PNG.
- **Dependencies/integration:** No current `doc/global` references.
- **Risks/study notes:** Likely legacy icon for collapsible UI; validate before removal.

## `sources/desktop/qtbase/doc/global/template/images/bg_l.png`
- **Purpose:** 215x1 horizontal background strip.
- **Key config/symbols:** Thin RGB tiling asset.
- **Dependencies/integration:** No current `doc/global` reference hits.
- **Risks/study notes:** Typical old CSS-slice artifact; likely dormant.

## `sources/desktop/qtbase/doc/global/template/images/bg_l_blank.png`
- **Purpose:** 215x1 blank variant strip.
- **Key config/symbols:** RGB PNG.
- **Dependencies/integration:** No direct references found.
- **Risks/study notes:** Probably paired with `bg_l.png` in previous theme states.

## `sources/desktop/qtbase/doc/global/template/images/bg_ll_blank.png`
- **Purpose:** 216x15 left/upper blank panel slice.
- **Key config/symbols:** RGB PNG.
- **Dependencies/integration:** No active style/config references found.
- **Risks/study notes:** Likely legacy layout chrome piece.

## `sources/desktop/qtbase/doc/global/template/images/bg_r.png`
- **Purpose:** 2000x1 right-side/background strip.
- **Key config/symbols:** Long RGB horizontal tile.
- **Dependencies/integration:** No direct current references.
- **Risks/study notes:** Oversized fixed-width strip suggests legacy page-width assumptions.

## `sources/desktop/qtbase/doc/global/template/images/bg_ul_blank.png`
- **Purpose:** 216x15 upper-left blank slice.
- **Key config/symbols:** RGB PNG.
- **Dependencies/integration:** No active references in checked configs/styles.
- **Risks/study notes:** Another likely deprecated sliced-layout artifact.

## `sources/desktop/qtbase/doc/global/template/images/bgrContent.png`
- **Purpose:** TOC/content box top gradient texture.
- **Key config/symbols:** Used in `.toc` background (`background: #FFF url('../images/bgrContent.png') repeat-x`).
- **Dependencies/integration:** Referenced in `offline.css`; included in `html-config.qdocconf` and `qt-html-templates-offline.qdocconf` for copy/pack.
- **Risks/study notes:** Active dependency for offline TOC styling; removing breaks visual header of content box.

## `sources/desktop/qtbase/doc/global/template/images/blu_dot.png`
- **Purpose:** 7x7 RGBA dot icon.
- **Key config/symbols:** Small decorative glyph.
- **Dependencies/integration:** No direct active reference hits.
- **Risks/study notes:** Candidate for dead-asset cleanup.

## `sources/desktop/qtbase/doc/global/template/images/box_bg.png`
- **Purpose:** 1x6 RGB background strip.
- **Key config/symbols:** Narrow tiling element.
- **Dependencies/integration:** No current usage references found.
- **Risks/study notes:** Legacy box decoration asset likely unused.

## `sources/desktop/qtbase/doc/global/template/images/breadcrumb.png`
- **Purpose:** 5x7 breadcrumb marker icon.
- **Key config/symbols:** Small RGB glyph.
- **Dependencies/integration:** No current filename hits in styles/config.
- **Risks/study notes:** May have been replaced by `arrow_bc.png`.

## `sources/desktop/qtbase/doc/global/template/images/btn_next.png`
- **Purpose:** “Next” nav icon.
- **Key config/symbols:** Used by `.naviNextPrevious > a:last-child` background-image.
- **Dependencies/integration:** Referenced in `offline.css` and `offline-dark.css`; copied/packed via `html-config.qdocconf` and `qt-html-templates-offline.qdocconf`.
- **Risks/study notes:** Active navigation dependency in offline docs.

## `sources/desktop/qtbase/doc/global/template/images/btn_prev.png`
- **Purpose:** “Previous” nav icon.
- **Key config/symbols:** Used by `.naviNextPrevious > a:first-child` background-image.
- **Dependencies/integration:** Referenced in `offline.css` and `offline-dark.css`; included in qdoc image/package lists.
- **Risks/study notes:** Active navigation dependency in offline docs.

## `sources/desktop/qtbase/doc/global/template/images/bullet_dn.png`
- **Purpose:** TOC bullet marker.
- **Key config/symbols:** Used as `list-style-image` in `.toc ul li`.
- **Dependencies/integration:** Referenced in `offline.css`; included in both HTML extraimages and qhp/offline pack lists.
- **Risks/study notes:** Active list marker dependency for offline TOC.

## `sources/desktop/qtbase/doc/global/template/images/bullet_gt.png`
- **Purpose:** Small “greater-than” bullet glyph.
- **Key config/symbols:** 5x7 RGB PNG.
- **Dependencies/integration:** No active references detected in current doc/global styles/config.
- **Risks/study notes:** Likely superseded by other list markers.

## `sources/desktop/qtbase/doc/global/template/images/bullet_sq.png`
- **Purpose:** Square bullet marker asset.
- **Key config/symbols:** 6x6 RGB PNG.
- **Dependencies/integration:** Packaged via `html-config.qdocconf` and `qt-html-templates-offline.qdocconf`, but no direct CSS usage hit in current `offline.css`.
- **Risks/study notes:** “Packaged-but-not-obviously-used” state; possibly consumed by generated HTML or alternate CSS variants.

## `sources/desktop/qtbase/doc/global/template/images/bullet_up.png`
- **Purpose:** Upward bullet/triangle glyph.
- **Key config/symbols:** 7x8 indexed-color PNG.
- **Dependencies/integration:** No active references found.
- **Risks/study notes:** Likely legacy icon for collapsible states.

## `sources/desktop/qtbase/doc/global/template/images/feedbackground.png`
- **Purpose:** 100x100 RGBA background tile.
- **Key config/symbols:** Texture-like repeat candidate.
- **Dependencies/integration:** No current `doc/global` usage hits.
- **Risks/study notes:** Appears dormant.

## `sources/desktop/qtbase/doc/global/template/images/header_bg.png`
- **Purpose:** 1x3 RGB header strip.
- **Key config/symbols:** Minimal tiling background piece.
- **Dependencies/integration:** No active usage references found.
- **Risks/study notes:** Likely old header skin fragment.

## `sources/desktop/qtbase/doc/global/template/images/home.png`
- **Purpose:** Home icon for navbar first item.
- **Key config/symbols:** Used in `.navigationbar .first` background.
- **Dependencies/integration:** Referenced by `offline.css`/`offline-dark.css`; included in `html-config.qdocconf` copy + qhp package lists.
- **Risks/study notes:** Active navigation affordance; removal breaks home icon.

## `sources/desktop/qtbase/doc/global/template/images/horBar.png`
- **Purpose:** 770x1 horizontal bar texture.
- **Key config/symbols:** Contains embedded ICC profile metadata.
- **Dependencies/integration:** No active reference hits in current template CSS/config.
- **Risks/study notes:** Metadata-heavy for tiny strip; likely legacy and potentially over-specified.

## `sources/desktop/qtbase/doc/global/template/images/ico_out.png`
- **Purpose:** External-link indicator icon.
- **Key config/symbols:** Used in `a[href*="http://"]::before`, `ftp`, `https`.
- **Dependencies/integration:** Referenced by both offline styles; included in `html-config.qdocconf` and offline qdocconf package lists.
- **Risks/study notes:** Active UX cue; important for distinguishing external links in offline docs.

## `sources/desktop/qtbase/doc/global/template/images/logo.png`
- **Purpose:** Main template logo image (174x71).
- **Key config/symbols:** Explicitly listed in `HTML.extraimages` and `qhp.extraFiles`.
- **Dependencies/integration:** Packaged/copied for docs; no direct hit in current checked CSS selectors.
- **Risks/study notes:** May be injected via HTML template/header macros rather than CSS; treat as active packaging dependency.

## `sources/desktop/qtbase/doc/global/template/images/page.png`
- **Purpose:** 2000x105 RGBA page background/header band candidate.
- **Key config/symbols:** Large-width raster likely for full-width chrome.
- **Dependencies/integration:** No direct references found in current styles/config.
- **Risks/study notes:** Size/perf overhead if retained unused; likely legacy theme artifact.

## `sources/desktop/qtbase/doc/global/template/images/page_bg.png`
- **Purpose:** 1x104 vertical page background strip.
- **Key config/symbols:** RGB tiling slice.
- **Dependencies/integration:** No active usage hits.
- **Risks/study notes:** Probably paired with legacy page skin assets (`page.png`, bg strips).

## `sources/desktop/qtbase/doc/global/template/images/spinner.gif`
- **Purpose:** 16x16 animated loading spinner.
- **Key config/symbols:** GIF89a with multiple frames/palette animation.
- **Dependencies/integration:** No active references found in current template CSS/config.
- **Risks/study notes:** Potentially unused in static offline docs; verify JS/template references before cleanup.

## `sources/desktop/qtbase/doc/global/template/images/sprites-combined.png`
- **Purpose:** 1000x800 RGBA sprite sheet.
- **Key config/symbols:** Large combined sprite atlas.
- **Dependencies/integration:** No direct references found in checked `doc/global` CSS/qdocconf.
- **Risks/study notes:** Highest dead-weight risk in this set if truly unused; confirm no runtime template/script sprite-coordinate usage before removal.

