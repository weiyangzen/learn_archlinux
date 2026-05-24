# Research: sources/desktop/gtk/demos/widget-factory/icons/scalable/actions/format-indent-less-symbolic-rtl.svg

Source group: `group-010409-6e958ac799ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/demos/widget-factory/icons/scalable/actions/call-start-symbolic.svg`
- **Purpose:** Symbolic “start call” action icon (handset/uplink style) for GTK widget-factory demos.
- **Key symbols/config:** Single `<path>` in a `16x16` canvas; dark fill `#2e3436`; geometry includes rounded-rect and curve-like segments via `d`.
- **Dependencies/integration:** Consumed by GTK icon lookup/theme machinery for action names; likely used where call-initiation UI is demonstrated.
- **Risks/study notes:** Hardcoded fill (not `currentColor`) can reduce theme flexibility; dense path data is hand-edit-unfriendly.

### `sources/desktop/gtk/demos/widget-factory/icons/scalable/actions/call-stop-symbolic.svg`
- **Purpose:** Symbolic “end/stop call” action icon.
- **Key symbols/config:** One complex `<path>` on ~`16x16` canvas (`width="16.006"`); fill `#2e3436`; mirrored diagonal handset/end-call visual.
- **Dependencies/integration:** Part of action icon set matched by GTK naming conventions.
- **Risks/study notes:** Non-integer width may create subtle rasterization differences; hardcoded color limits dynamic recolor behavior.

### `sources/desktop/gtk/demos/widget-factory/icons/scalable/actions/document-new-symbolic.svg`
- **Purpose:** “New document” icon with document outline + plus sign.
- **Key symbols/config:** `<g>` with three paths: doc base, folded-corner shape, and plus glyph; `16x16`; fill `#2e3436`.
- **Dependencies/integration:** Typical `document-new` action mapping in toolbar/menu demos.
- **Risks/study notes:** Multiple paths increase edit complexity; hardcoded palette may diverge from symbolic recolor expectations.

### `sources/desktop/gtk/demos/widget-factory/icons/scalable/actions/format-indent-less-symbolic-rtl.svg`
- **Purpose:** RTL variant for “indent less”.
- **Key symbols/config:** Two-path structure: text lines + directional arrow; fill `#474747`; `16x16`.
- **Dependencies/integration:** Selected in RTL locales to keep semantic direction correct.
- **Risks/study notes:** RTL/LTR pairing correctness is critical; visual regression risk if mirrored counterpart drifts.

### `sources/desktop/gtk/demos/widget-factory/icons/scalable/actions/format-indent-less-symbolic.svg`
- **Purpose:** LTR “indent less”.
- **Key symbols/config:** Three horizontal bars plus right-side arrow-like path; `#474747`, `16x16`.
- **Dependencies/integration:** Formatting action icon in text-edit demos.
- **Risks/study notes:** Must stay semantically opposite to `indent-more`; hardcoded gray may bypass adaptive theming.

### `sources/desktop/gtk/demos/widget-factory/icons/scalable/actions/format-indent-more-symbolic-rtl.svg`
- **Purpose:** RTL variant for “indent more”.
- **Key symbols/config:** Path layout matches LTR-less geometry (direction swapped by naming semantics); `16x16`, `#474747`.
- **Dependencies/integration:** Locale-direction-aware icon substitution.
- **Risks/study notes:** Easy to mislabel because geometry resembles another file; verify mapping by filename semantics, not only shape.

### `sources/desktop/gtk/demos/widget-factory/icons/scalable/actions/format-indent-more-symbolic.svg`
- **Purpose:** LTR “indent more”.
- **Key symbols/config:** Bars + left-side directional path; `16x16`; fill `#474747`.
- **Dependencies/integration:** Formatting action set alongside indent-less icon.
- **Risks/study notes:** Requires consistency with RTL counterpart; shape duplication across files can cause maintenance confusion.

### `sources/desktop/gtk/demos/widget-factory/icons/scalable/actions/format-justify-center-symbolic.svg`
- **Purpose:** Center alignment action icon.
- **Key symbols/config:** Single path encoding three centered lines of varying widths; `16x16`; `#474747`.
- **Dependencies/integration:** Used in text alignment controls.
- **Risks/study notes:** Minimal geometry, low maintenance risk; still hardcoded color.

### `sources/desktop/gtk/demos/widget-factory/icons/scalable/actions/format-justify-fill-symbolic.svg`
- **Purpose:** Full justify action icon.
- **Key symbols/config:** Three equal-width horizontal bars; `16x16`; `#474747`.
- **Dependencies/integration:** Appears in alignment/action groups.
- **Risks/study notes:** Very simple asset; ensure consistency with other justify icons’ stroke weight and spacing.

### `sources/desktop/gtk/demos/widget-factory/icons/scalable/actions/format-justify-left-symbolic.svg`
- **Purpose:** Left alignment action icon.
- **Key symbols/config:** Three bars with left edge aligned and varying lengths; `16x16`; `#474747`.
- **Dependencies/integration:** Text formatting toolbar/icon set.
- **Risks/study notes:** Directional meaning may need RTL swapping at UI level.

### `sources/desktop/gtk/demos/widget-factory/icons/scalable/actions/format-justify-right-symbolic.svg`
- **Purpose:** Right alignment action icon.
- **Key symbols/config:** Three bars with right edge emphasis; `16x16`; `#474747`.
- **Dependencies/integration:** Complement to left/center/fill icons.
- **Risks/study notes:** Should be paired with locale-aware behavior; geometric similarity can cause accidental icon mixups.

### `sources/desktop/gtk/demos/widget-factory/icons/scalable/actions/insert-link-symbolic.svg`
- **Purpose:** “Insert link” action icon.
- **Key symbols/config:** `<g>` with multiple paths forming chain/anchor-like motif and central connector; `height="15.982"`; fill `#474747`.
- **Dependencies/integration:** Rich-text/editor action sets in demos.
- **Risks/study notes:** Complex multi-path construction is harder to tweak; mixed style metadata suggests editor-exported SVG clutter.

### `sources/desktop/gtk/demos/widget-factory/icons/scalable/actions/send-to-symbolic.svg`
- **Purpose:** “Send/upload/share” style action icon (upward arrow with container).
- **Key symbols/config:** XML-declared SVG, `viewBox="0 0 16 16"`, one large path, fill `#2e3436`.
- **Dependencies/integration:** Action icon for transfer/send affordances.
- **Risks/study notes:** Verbose numeric path formatting from export tools reduces readability; hardcoded dark fill.

### `sources/desktop/gtk/demos/widget-factory/icons/scalable/actions/star-new-symbolic.svg`
- **Purpose:** “New favorite/star” action icon (star + plus).
- **Key symbols/config:** Single path includes both star outline/fill and plus glyph; `16x16`; fill `#474747`.
- **Dependencies/integration:** Likely used for bookmarking/favoriting creation actions.
- **Risks/study notes:** Combined geometry means editing star or plus independently is difficult.

### `sources/desktop/gtk/demos/widget-factory/icons/scalable/actions/view-continuous-symbolic.svg`
- **Purpose:** Continuous view mode icon.
- **Key symbols/config:** Two-layer look: faded small blocks (`opacity=".35"`) plus strong horizontal bar; `16x16`; fill `#474747`.
- **Dependencies/integration:** View-mode toggle group (continuous/dual/paged).
- **Risks/study notes:** Opacity-based cues can lose clarity on some backgrounds/themes.

### `sources/desktop/gtk/demos/widget-factory/icons/scalable/actions/view-dual-symbolic.svg`
- **Purpose:** Dual-page/split view mode icon.
- **Key symbols/config:** Book-like outer frame path + faint interior content blocks (`opacity=".35"`); `16x16`.
- **Dependencies/integration:** Sibling of continuous/paged icons for mutually exclusive view selection.
- **Risks/study notes:** Most structurally complex of view-mode set; higher risk of pixel-level inconsistencies at small size.

### `sources/desktop/gtk/demos/widget-factory/icons/scalable/actions/view-fullscreen-symbolic.svg`
- **Purpose:** Fullscreen/expand view action icon.
- **Key symbols/config:** Multi-path composition of corner boxes and diagonal expand indicators; `16x16`; fill `#474747`.
- **Dependencies/integration:** Generic window/view control action.
- **Risks/study notes:** Many tiny subpaths can alias at 1x scale; verify crispness under different DPI scales.

### `sources/desktop/gtk/demos/widget-factory/icons/scalable/actions/view-paged-symbolic.svg`
- **Purpose:** Paged view mode icon (stacked pages).
- **Key symbols/config:** Foreground page + background page offset + faint content lines (`opacity=".35"`); `16x16`.
- **Dependencies/integration:** Part of view-mode toggle cluster with dual/continuous.
- **Risks/study notes:** Layer depth relies on subtle geometry/opacity, which may become ambiguous in low-contrast themes.

### `sources/desktop/gtk/demos/widget-factory/icons/scalable/actions/zoom-in-symbolic.svg`
- **Purpose:** Zoom-in action icon.
- **Key symbols/config:** Rounded rectangular frame path plus centered plus sign; `width="15.982"`, `height="16"`, fill `#474747`.
- **Dependencies/integration:** Zoom control set.
- **Risks/study notes:** Slightly non-integer width may affect snapping consistency compared with strict `16x16` assets.

### `sources/desktop/gtk/demos/widget-factory/icons/scalable/actions/zoom-original-symbolic.svg`
- **Purpose:** Reset to original zoom level.
- **Key symbols/config:** Same frame as zoom set; inner glyph resembles “1”/original marker; `15.982x16`; `#474747`.
- **Dependencies/integration:** Complements zoom-in/zoom-out for triad of zoom actions.
- **Risks/study notes:** Semantic meaning of inner glyph may be less obvious than explicit “100%” style iconography.

### `sources/desktop/gtk/demos/widget-factory/icons/scalable/actions/zoom-out-symbolic.svg`
- **Purpose:** Zoom-out action icon.
- **Key symbols/config:** Shared frame + minus bar glyph; `15.982x16`; fill `#474747`.
- **Dependencies/integration:** Standard zoom action group.
- **Risks/study notes:** Keep visual metrics aligned with zoom-in/original to avoid uneven toolbar appearance.

