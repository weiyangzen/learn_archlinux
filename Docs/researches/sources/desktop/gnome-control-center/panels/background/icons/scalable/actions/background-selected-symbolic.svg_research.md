# Research: sources/desktop/gnome-control-center/panels/background/icons/scalable/actions/background-selected-symbolic.svg

Source group: `group-010024-3261a66ff3ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/panels/background/icons/scalable/actions/background-selected-symbolic.svg`

- **Purpose**: Symbolic “selected background” action icon (checkmark) for GNOME Control Center background panel.
- **Important symbols/configuration**:
  - Root `<svg>` is `16x16`.
  - Custom `gpa:*` metadata indicates Grappa/GTK animation-capable asset:
    - `gpa:version='1'`
    - `gpa:keywords='select wallpaper background'`
    - Path has `gpa:transition-type='animate'`, `gpa:transition-duration='200ms'`.
  - Single `<path>` draws a checkmark, with animated stroke-width hints: `gpa:stroke-width='1 3 4'`.
  - Theming hooks via class and color indirection:
    - `class='foreground-stroke transparent-fill'`
    - `gpa:stroke='foreground'`
- **Dependencies**:
  - SVG rendering in GTK/GNOME UI.
  - Grappa (`xmlns:gpa='https://www.gtk.org/grappa'`) for transition metadata interpretation.
  - Symbolic icon CSS/theme pipeline for `foreground` stroke resolution.
- **Integration role**:
  - Likely shown as overlay/indicator when a wallpaper/background item is selected.
  - Fits GNOME symbolic icon style (monochrome, theme-adaptive stroke).
- **Risks**:
  - Non-standard `gpa:*` attributes may be ignored by generic SVG tools; optimization/minification could strip them.
  - Hardcoded `stroke='rgb(0,0,0)'` coexists with `gpa:stroke='foreground'`; fallback/theming precedence must stay consistent.
  - Small-size (`16px`) stroke animation can look jagged if scaling or antialiasing differs across renderers.
- **Study notes**:
  - Compare with other `*-symbolic.svg` assets to confirm how `gpa` metadata is consumed at runtime.
  - Verify whether exported icon build step preserves unknown namespaces/attributes.

## `sources/desktop/gnome-control-center/panels/background/icons/scalable/actions/slideshow-symbolic.svg`

- **Purpose**: Symbolic slideshow action/status icon for the background panel.
- **Important symbols/configuration**:
  - Root `<svg>` is `16x16`, standard SVG namespace only.
  - Single compound `<path>` includes:
    - Outer and inner circles (badge/ring shape).
    - Checkmark-like mark inside (suggesting enabled/confirmed slideshow).
  - Fixed fill style: `style="fill:#000"`.
- **Dependencies**:
  - Standard SVG renderer; no custom namespace metadata.
  - GNOME icon theming stack (but file itself uses fixed black fill, not explicit symbolic classes).
- **Integration role**:
  - Used in slideshow-related action UI in background settings (toggle/select slideshow mode).
  - Serves as compact monochrome indicator consistent with symbolic icon dimensions.
- **Risks**:
  - `fill:#000` may reduce theme adaptability if recoloring relies on CSS classes rather than post-processing.
  - Minified one-line path is harder to maintain/edit manually.
  - Complex combined path can be error-prone for future modifications (small geometric changes affect multiple subshapes).
- **Study notes**:
  - Check build/install pipeline for symbolic icon recoloring; confirm fixed black is expected.
  - If theme issues appear, consider aligning with class-based symbolic conventions used by other GNOME icons.

