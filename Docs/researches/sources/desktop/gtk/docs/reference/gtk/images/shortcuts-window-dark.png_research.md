# Research: sources/desktop/gtk/docs/reference/gtk/images/shortcuts-window-dark.png

Source group: `group-010434-2a5b08a8420a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/rich-list.png`
- **Purpose:** Binary PNG doc asset for the “rich-list” widget/state example in GTK reference images.
- **Notable data:** Includes EXIF payload + ICC/profile chunks, so it likely came from a full screenshot/export workflow rather than minimal icon export.
- **Integration/Risks:** Used as rendered output in docs; risk is drift from current widget behavior/theme if `.ui`/CSS changes but PNG is not regenerated.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/right-center.png`
- **Purpose:** PNG asset for “right-center” visual state (likely alignment/slider positioning demo image).
- **Notable data:** Contains GIMP comment metadata (`Created with GIMP`).
- **Integration/Risks:** Static screenshot in docs; risk of stale visual semantics vs current GTK rendering.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/right-end.png`
- **Purpose:** PNG asset for “right-end” visual state in docs.
- **Notable data:** Also carries GIMP comment metadata.
- **Integration/Risks:** Paired with other `right-*` assets; mismatch risk if one state is regenerated and others are not.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/right-start.png`
- **Purpose:** PNG asset for “right-start” visual state.
- **Notable data:** GIMP-origin metadata present.
- **Integration/Risks:** Works as part of a state sequence (`start/center/end`); consistency risk across sequence.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/scales-dark.png`
- **Purpose:** Dark-theme screenshot for scales widget example.
- **Notable data:** Standard PNG with color profile chunks.
- **Integration/Risks:** Must stay aligned with `scales.ui` and dark theme rendering.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/scales.png`
- **Purpose:** Light/default-theme screenshot for scales widget example.
- **Notable data:** Companion to `scales-dark.png`.
- **Integration/Risks:** Dark/light pair should be regenerated together to avoid style drift.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/scales.ui`
- **Purpose:** GTK Builder source for the scales demo screenshot.
- **Important symbols/config:** `GtkWindow` (undecorated, non-resizable), nested `GtkBox`, two `GtkScale` widgets (horizontal + vertical), each with `GtkAdjustment` (`0..100`, value `50`), caption label.
- **Dependencies/role:** Depends on GTK widgets + style classes (`nobackground`, `shadow`, `background`, `frame`) from CSS; feeds screenshot generation.
- **Risks/study:** Fixed `width-request/height-request` can age poorly across theme/font/DPI changes.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/scrollbar-dark.png`
- **Purpose:** Dark-theme screenshot for scrollbar example.
- **Integration/Risks:** Companion to `scrollbar.ui` and `scrollbar.png`; risk of stale style parity.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/scrollbar.png`
- **Purpose:** Light/default-theme screenshot for scrollbar example.
- **Integration/Risks:** Should track the same UI geometry and margins as dark variant.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/scrollbar.ui`
- **Purpose:** GTK Builder source for scrollbar demo.
- **Important symbols/config:** Window `280x120`, centered vertical box, one `GtkScrollbar` (`hexpand=1`, width request `200`, side margins `10`), label `Scrollbar`.
- **Dependencies/role:** Uses shared style classes; produces docs screenshot.
- **Risks/study:** If default `GtkScrollbar` behavior changes, screenshot may no longer represent intended state.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/scrolledwindow-dark.png`
- **Purpose:** Dark-theme screenshot for `GtkScrolledWindow` example.
- **Integration/Risks:** Paired with `scrolledwindow.png`; must match `scrolledwindow.ui` policy settings.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/scrolledwindow.png`
- **Purpose:** Light/default screenshot for `GtkScrolledWindow` example.
- **Integration/Risks:** Visual should reflect forced vertical scrollbar and no horizontal scrollbar.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/scrolledwindow.ui`
- **Purpose:** GTK Builder source for scrolled-window demo.
- **Important symbols/config:** `GtkScrolledWindow` with `hscrollbar-policy=never`, `vscrollbar-policy=always`, `overlay-scrolling=0`, inner centered `GtkLabel` (`ScrolledWindow`).
- **Dependencies/role:** Uses GTK scroll policies + frame style class for docs render.
- **Risks/study:** Scrollbar policy behavior may differ by toolkit version/theme.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/search-bar-dark.png`
- **Purpose:** Dark-theme screenshot for `GtkSearchBar` example.
- **Integration/Risks:** Companion image to `search-bar.ui`; should match search-mode/close-button state.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/search-bar.png`
- **Purpose:** Light/default screenshot for `GtkSearchBar` example.
- **Integration/Risks:** Keep synchronized with dark variant and widget state config.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/search-bar.ui`
- **Purpose:** GTK Builder source for search bar demo.
- **Important symbols/config:** `GtkSearchBar` with `search-mode-enabled=1`, `show-close-button=1`, child `GtkSearchEntry` text `Search Bar`, plus a `GtkTextView`.
- **Dependencies/role:** Demonstrates search bar + content area relationship for docs.
- **Risks/study:** Hardcoded entry text is demo-friendly but may look odd under localization.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/search-entry-dark.png`
- **Purpose:** Dark-theme screenshot for standalone `GtkSearchEntry`.
- **Integration/Risks:** Paired with `search-entry.ui` and light variant.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/search-entry.png`
- **Purpose:** Light/default screenshot for standalone `GtkSearchEntry`.
- **Integration/Risks:** Must reflect placeholder and margins from UI source.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/search-entry.ui`
- **Purpose:** GTK Builder source for search-entry demo.
- **Important symbols/config:** Single `GtkSearchEntry` with `placeholder-text="Search…"`, centered vertically, margins `10`, full horizontal expand/fill.
- **Dependencies/role:** Uses shared frame/shadow/background container styles.
- **Risks/study:** Ellipsis glyph and placeholder rendering may vary by font stack/theme.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/separator-dark.png`
- **Purpose:** Dark-theme screenshot for separator demo.
- **Integration/Risks:** Companion to `separator.ui`; needs to show horizontal + vertical separators clearly.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/separator.png`
- **Purpose:** Light/default screenshot for separator demo.
- **Integration/Risks:** Pair coherence with dark version is important for docs.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/separator.ui`
- **Purpose:** GTK Builder source for separator demo.
- **Important symbols/config:** Nested boxes; one horizontal `GtkSeparator` (`width-request=100`) and one vertical (`height-request=100`), label `Horizontal and Vertical Separators`.
- **Dependencies/role:** Styled with frame/shadow/background classes.
- **Risks/study:** Separator contrast can be theme-sensitive, especially dark mode.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/shortcuts-window-dark.png`
- **Purpose:** Dark-theme screenshot of `GtkShortcutsWindow` example.
- **Integration/Risks:** Companion to `shortcuts-window.ui`; text-heavy screenshot can go stale if shortcuts change.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/shortcuts-window.png`
- **Purpose:** Light/default screenshot of `GtkShortcutsWindow` example.
- **Integration/Risks:** Must mirror dark version content and structure.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/shortcuts-window.ui`
- **Purpose:** GTK Builder source for shortcuts overlay window.
- **Important symbols/config:** Root `GtkShortcutsWindow` (`id="shortcuts-boxes"`, `modal=1`), one `GtkShortcutsSection` (`section-name=shortcuts`, `max-height=12`), multiple `GtkShortcutsGroup` views (`overview`, `wizard`, `display`), many `GtkShortcutsShortcut` entries with accelerators and RTL/LTR direction variants.
- **Dependencies/role:** Canonical source of keyboard shortcut docs screenshot and behavior example.
- **Risks/study:** Shortcut strings are user-facing and translatable; content can diverge from real app bindings.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/sidebar-dark.png`
- **Purpose:** Dark-theme screenshot for `GtkStackSidebar` + `GtkStack` example.
- **Integration/Risks:** Must reflect current page titles and stack structure from UI file.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/sidebar.png`
- **Purpose:** Light/default screenshot for sidebar stack example.
- **Integration/Risks:** Keep synchronized with dark variant and stack page naming.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/sidebar.ui`
- **Purpose:** GTK Builder source for sidebar demo.
- **Important symbols/config:** Horizontal container with `GtkStackSidebar` bound to `GtkStack id="stack"`, pages `page1` (`GtkLabel "Sidebar"`) and `page2` (`GtkTextView`, cursor hidden), stack size requests `120x120`.
- **Dependencies/role:** Demonstrates sidebar-driven stack navigation in docs.
- **Risks/study:** If page titles/names change, screenshot semantics may break.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/slices.png`
- **Purpose:** Standalone PNG illustration asset (not tied to a `.ui` in this set).
- **Notable data:** Small static graphic dimensions; likely conceptual/diagrammatic doc figure.
- **Integration/Risks:** Higher risk of becoming unexplained/orphaned if no nearby source template.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/sliders.png`
- **Purpose:** Small standalone PNG screenshot/illustration for sliders.
- **Notable data:** `gnome-screenshot` software metadata present.
- **Integration/Risks:** Manual-capture provenance suggests harder reproducibility.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/spinbutton-dark.png`
- **Purpose:** Dark-theme screenshot for `GtkSpinButton`.
- **Integration/Risks:** Should stay aligned with adjustment values in UI source.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/spinbutton.png`
- **Purpose:** Light/default screenshot for `GtkSpinButton`.
- **Integration/Risks:** Pair maintenance with dark variant.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/spinbutton.ui`
- **Purpose:** GTK Builder source for spinbutton demo.
- **Important symbols/config:** One centered `GtkSpinButton` using `GtkAdjustment` (`lower=0`, `upper=100`, `value=0`), label `Spin Button`.
- **Dependencies/role:** Minimal demonstration widget rendered into docs assets.
- **Risks/study:** Default increment/page values implicit; toolkit defaults may vary over time.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/spinner-dark.png`
- **Purpose:** Dark-theme screenshot for `GtkSpinner`.
- **Integration/Risks:** Should reflect active spinning state from UI source.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/spinner.png`
- **Purpose:** Light/default screenshot for `GtkSpinner`.
- **Integration/Risks:** Keep synchronized with dark version and spinner state.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/spinner.ui`
- **Purpose:** GTK Builder source for spinner demo.
- **Important symbols/config:** Centered `GtkSpinner` with `spinning=1`, label `Spinner`.
- **Dependencies/role:** Used to produce docs screenshot proving active animation state.
- **Risks/study:** Static PNG cannot convey animation; could mislead without context.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/stack-dark.png`
- **Purpose:** Dark-theme screenshot for `GtkStack` + `GtkStackSwitcher` example.
- **Integration/Risks:** Must reflect page titles/content from stack UI.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/stack.png`
- **Purpose:** Light/default screenshot for stack example.
- **Integration/Risks:** Paired asset; should be regenerated alongside dark.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/stack.ui`
- **Purpose:** GTK Builder source for stack demo.
- **Important symbols/config:** Vertical layout with `GtkStackSwitcher` bound to `GtkStack id="stack"`; two pages (`page1`, `page2`) each with `GtkTextView cursor-visible=0`; bottom label `Stack`.
- **Dependencies/role:** Demonstrates stack switching API in docs.
- **Risks/study:** Duplicated textview pages provide little semantic contrast; could reduce screenshot clarity.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/stackswitcher-dark.png`
- **Purpose:** Dark-theme screenshot for stack-switcher-focused demo.
- **Integration/Risks:** Should match `stackswitcher.ui` naming and layout.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/stackswitcher.png`
- **Purpose:** Light/default screenshot for stack-switcher-focused demo.
- **Integration/Risks:** Pair parity with dark version is required.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/stackswitcher.ui`
- **Purpose:** GTK Builder source for stack switcher demo.
- **Important symbols/config:** Same structural pattern as `stack.ui`, with label `Stack Switcher`.
- **Dependencies/role:** Explicitly documents the switcher control appearance/behavior.
- **Risks/study:** High overlap with `stack.ui` can cause maintenance duplication.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/statusbar-dark.png`
- **Purpose:** Dark-theme screenshot for status bar demo.
- **Integration/Risks:** Should match inner label text and alignment from UI source.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/statusbar.png`
- **Purpose:** Light/default screenshot for status bar demo.
- **Integration/Risks:** Pair should remain synchronized with dark variant.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/statusbar.ui`
- **Purpose:** GTK Builder source for statusbar demo.
- **Important symbols/config:** Vertical box with top label `Status Bar`; `GtkStatusbar` expanded and aligned at end with child label `Hold on…` (`halign=start`).
- **Dependencies/role:** Demonstrates status bar placement and message text in docs.
- **Risks/study:** Child label insertion in statusbar is demo-specific and may differ from typical push/pop API usage.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/style.css`
- **Purpose:** Shared CSS helpers for these screenshot UIs.
- **Important symbols/config:** `.nobackground { background:none; }`, `.shadow { box-shadow + margin:20px; }`, `.black { background:black; }`, `.small-button { min-size 16x16; padding:0; }`.
- **Dependencies/role:** Referenced by many `.ui` files via style classes (`nobackground`, `shadow`, etc.).
- **Risks/study:** Box-shadow and fixed margins can produce clipping/spacing issues under DPI/scaling changes.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/svg-renderer1.svg`
- **Purpose:** SVG animation test/demo asset (animated circular stroke).
- **Important symbols/config:** `<circle id='circle'>` with `pathLength='1'`; two `<animate>` elements controlling `stroke-dasharray` and `stroke-dashoffset` (`dur='600ms'`, `repeatCount='indefinite'`), including id `gpa:animation:circle-stroke-dasharray`.
- **Dependencies/role:** Likely used to validate GTK SVG renderer animation support.
- **Risks/study:** Renderer differences around SMIL animation support/timing precision.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/svg-renderer2.svg`
- **Purpose:** SVG animation/color-transition demo on a path.
- **Important symbols/config:** Single star-like `<path id='path1'>` with `pathLength='1'`; `<animate attributeName='stroke'>` from black to magenta over `3000ms`, `fill='freeze'`.
- **Dependencies/role:** Exercises renderer handling of animated stroke color.
- **Risks/study:** `fill='freeze'` and color interpolation can vary across renderers/versions.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/switch-dark.png`
- **Purpose:** Dark-theme screenshot for switch widget example.
- **Integration/Risks:** Should correspond to switch demo states in `switch.ui`.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/switch.png`
- **Purpose:** Light/default screenshot for switch widget example.
- **Integration/Risks:** Keep in sync with dark counterpart and state setup.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/switch.ui`
- **Purpose:** GTK Builder source for switch demo.
- **Important symbols/config:** Centered `GtkSwitch` with `active=1`; label `Switch`.
- **Dependencies/role:** Baseline switch appearance for docs.
- **Risks/study:** Only one state shown; may not communicate interaction semantics fully.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/switch-state-dark.png`
- **Purpose:** Dark-theme screenshot for explicit switch state combinations.
- **Integration/Risks:** Should match dual-switch config in `switch-state.ui`.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/switch-state.png`
- **Purpose:** Light/default screenshot for explicit switch state combinations.
- **Integration/Risks:** Must stay paired with dark variant and UI configuration.

## FILE: `sources/desktop/gtk/docs/reference/gtk/images/switch-state.ui`
- **Purpose:** GTK Builder source demonstrating separate `active` vs `state` values.
- **Important symbols/config:** Two `GtkSwitch` controls: first `active=1,state=0`, second `active=0,state=1`.
- **Dependencies/role:** Useful docs case for asynchronous/pending switch semantics.
- **Risks/study:** Non-intuitive combo can confuse readers without explanatory caption.

