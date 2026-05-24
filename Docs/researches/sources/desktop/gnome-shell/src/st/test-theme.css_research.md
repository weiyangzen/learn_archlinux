# Research: sources/desktop/gnome-shell/src/st/test-theme.css

Source group: `group-010311-03f4f24c7c77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/src/st/st-widget.c`
- **Purpose:** Core `StWidget` implementation (base stylable actor over `ClutterActor`) handling CSS/theme resolution, paint/layout behavior, pseudo-classes, focus navigation, hover tracking, and accessibility wiring.
- **Important symbols/configuration:**  
  - Private state: `StWidgetPrivate` (`theme_node`, style strings, hover/focus flags, transition object, paint-state ring, first/last visible child cache, label actor).  
  - GObject properties: `pseudo-class`, `style-class`, `style`, `track-hover`, `hover`, `can-focus`, `label-actor`.  
  - Signals: `style-changed`, `popup-menu`.  
  - Style lifecycle: `st_widget_style_changed_internal()`, `st_widget_recompute_style()`, `st_widget_ensure_style()`.  
  - Theme-node lifecycle: `st_widget_get_theme_node()`/`st_widget_peek_theme_node()`, with automatic `ltr`/`rtl` pseudo-class append.
  - Paint path: `st_widget_paint_background()`, theme-node transition (`StThemeNodeTransition`) plus cached `StThemeNodePaintState`.
- **Dependencies:** Clutter/COGL/Pango stack, St theme system (`st-theme-context`, `st-theme-node`, transition), texture cache invalidation, ATK accessibility (`ATK_STATE_*`, label relationships).
- **Integration role:** Central foundation for nearly all ST widgets; subclasses inherit sizing/allocation adjustments via theme node, style invalidation propagation to descendants, keyboard/pointer behavior defaults, and ATK state synchronization.
- **Risks/edge cases:**  
  - `st_widget_get_theme_node()` docs say “fatal” when off-stage, but implementation logs `g_critical()` and returns a new node; behavior/documentation mismatch.  
  - Focus navigation for arrow keys assumes no rotations/inconsistent transforms; comments acknowledge unpredictable results otherwise.  
  - `st_describe_actor()` splits class/pseudo strings by comma, while style class APIs use whitespace-separated tokens; debug output can misrepresent multi-class strings.  
  - Hover sync relies on enter/leave counting and can desync around grabs; mitigated by `st_widget_sync_hover()`.
- **Study notes:** Read in this order for comprehension: class/property init → style dirty/propagation path → theme-node construction → paint transition path → focus navigation algorithm → accessibility (`check_pseudo_class`, `check_labels`).

## `sources/desktop/gnome-shell/src/st/st-widget.h`
- **Purpose:** Public API contract for `StWidget` and subclass vfunc/signal surface.
- **Important symbols/configuration:**  
  - `G_DECLARE_DERIVABLE_TYPE (StWidget, …, ClutterActor)` and `StWidgetClass` vfuncs: `navigate_focus`, `get_focus_chain`.  
  - `StDirectionType` enum (`TAB_FORWARD/BACKWARD`, `UP/DOWN/LEFT/RIGHT`).  
  - API groups: style class/pseudo-class mutation/query, inline style, hover tracking, focusability/navigation, label actor linkage, theme access, background painting helper.
  - Include gate enforces inclusion through `<st/st.h>` unless building ST (`ST_H_INSIDE` / `ST_COMPILATION`).
- **Dependencies:** Clutter types, St core types/theme/theme-node headers.
- **Integration role:** Stable interface used by widget subclasses and external ST users; maps directly to implementation semantics in `st-widget.c`.
- **Risks:** API exposes many mutable style-state entry points; callers can trigger frequent style recomputation if abused.
- **Study notes:** Cross-map each declaration to `st-widget.c` to understand default behavior vs overridable behavior (especially navigation/focus chain).

## `sources/desktop/gnome-shell/src/st/st.h.in`
- **Purpose:** Template for generated umbrella header (`st.h`) that wraps all ST includes.
- **Important symbols/configuration:** Defines `ST_H_INSIDE` before `@includes@` expansion, then undefines it.
- **Dependencies:** Build-system substitution for `@includes@`.
- **Integration role:** Enables “only include via `st.h`” policy used by internal headers like `st-widget.h`.
- **Risks:** If generation/include ordering breaks, header inclusion guards in subheaders will fail.
- **Study notes:** Minimal file; main relevance is include-discipline enforcement across the ST public API.

## `sources/desktop/gnome-shell/src/st/test-theme.c`
- **Purpose:** Standalone integration test for CSS/theme parsing and computed style behavior (`StThemeNode` + `StWidget` pseudo-class APIs).
- **Important symbols/configuration:**  
  - Global node fixtures (`group1`, `text1`, `group2`, etc.) built with `st_theme_node_new()`.  
  - Assertion helpers for font, font features, lengths, colors, border/background/text-decoration.  
  - Test cases cover inheritance, selector specificity, shorthand expansion, pseudo-classes, inline style, type selectors (`StBin`, `StButton`).
  - Runtime setup via Mutter test context (`meta_create_test_context`), stage/theme context, explicit font DPI assumptions.
- **Dependencies:** Clutter, Pango, ST theme APIs, Mutter test backend (`meta-test/meta-context-test.h`).
- **Integration role:** Regression guard for theme engine correctness and for `StWidget` pseudo-class mutation methods affecting style resolution.
- **Risks/coverage gaps:**  
  - Custom fail-flag harness instead of `g_test` granular reporting.  
  - `assert_background_image()` only compares when both expected and actual are non-NULL; some NULL/non-NULL mismatch cases may slip through.
- **Study notes:** Pair each `test_*` with corresponding selectors in `test-theme.css` to quickly validate CSS feature support boundaries.

## `sources/desktop/gnome-shell/src/st/test-theme.css`
- **Purpose:** Fixture stylesheet driving `test-theme.c` expectations.
- **Important symbols/configuration:**  
  - Exercises units/conversions (`pt`, `px`, `em`, `in`), inheritance (`inherit`), and reset (`none`).  
  - Specificity/selector types: ID selectors, class selectors, type selectors (`StBin`, `StButton`), child combinator, pseudo-classes (`:hover`, `:visited`, custom `:boxed`).  
  - Shorthands/longhands: `padding`, `margin`, `background`, `font`, `border`, `border-radius`, `font-feature-settings`.
- **Dependencies:** Consumed by `st_theme_new()` in `test-theme.c`; relies on ST/Clutter type names recognized by selector engine.
- **Integration role:** Declarative coverage matrix for theme engine parser + cascade + computed property retrieval.
- **Risks:** Uses relative image URLs (`some-background.png`, `other-background.png`); test intent is path/property resolution rather than rendering, but environment path assumptions still matter.
- **Study notes:** Useful as a compact reference of which CSS subset ST expects to support and how it maps onto `st_theme_node_get_*` APIs.

