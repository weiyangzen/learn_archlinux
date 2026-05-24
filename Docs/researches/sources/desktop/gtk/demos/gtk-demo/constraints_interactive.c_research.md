# Research: sources/desktop/gtk/demos/gtk-demo/constraints_interactive.c

Source group: `group-010374-ec5d4d4d4b07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/demos/gtk-demo/constraints_builder.c`
- **Purpose:** Demo entrypoint for constraint layouts authored in Builder `.ui` XML instead of C code.
- **Important symbols/config:** `ConstraintsGrid` custom `GtkWidget` type; `constraints_grid_dispose()` unparents all children; `do_constraints_builder()` lazy-creates/toggles singleton window from `/constraints_builder/constraints_builder.ui`.
- **Dependencies:** GTK4 (`GtkBuilder`, `GtkConstraintLayout` via UI), GLib type system (`g_type_ensure`, weak pointer lifecycle).
- **Integration role:** Registers custom widget type so Builder can instantiate `<object class="ConstraintsGrid">`; bridges demo launcher to UI resource.
- **Risks:** If `g_type_ensure()` is removed, Builder object creation may fail for unknown type; singleton toggle pattern is stateful and easy to misuse in non-demo code.
- **Study notes:** Good reference for “UI-defined constraints + minimal C scaffolding”.

### `sources/desktop/gtk/demos/gtk-demo/constraints_builder.ui`
- **Purpose:** Declarative constraint system showcase with multiple chain/spacing patterns.
- **Important symbols/config:** `GtkConstraintLayout` with many `<guide>` and `<constraint>` entries; demonstrates spread chain, spread-inside, weighted widths (`multiplier=2/3`), packed chain, packed-with-bias (guide ratio `4:1`), and vertical barriers (`barrier1..4`).
- **Dependencies:** GTK Builder XML schema + `GtkConstraintLayout` parser; IDs (`button1..15`, guides/barriers) are critical for graph consistency.
- **Integration role:** Core of the builder demo; encodes layout behavior entirely in resource XML.
- **Risks:** Constraint graphs are brittle: missing/renamed IDs or over-constrained relations can cause unsatisfiable layout; hard to maintain manually at this size.
- **Study notes:** Useful catalog of practical constraint idioms in GTK XML form.

### `sources/desktop/gtk/demos/gtk-demo/constraints_interactive.c`
- **Purpose:** Demonstrates runtime mutation of constraints during pointer drag.
- **Important symbols/config:** `InteractiveGrid` stores `button1..3`, `GtkConstraintGuide *guide`, active `GtkConstraint *constraint`; `drag_cb()` removes old guide-position constraint and adds a new constant-left constraint based on drag offset; layout manager class set to `GTK_TYPE_CONSTRAINT_LAYOUT`.
- **Dependencies:** GTK gestures (`GtkGestureDrag`), constraint APIs (`gtk_constraint_new*`, add/remove constraint).
- **Integration role:** Shows dynamic, user-driven re-layout instead of static constraint setup.
- **Risks:** Frequent add/remove on drag events may allocate heavily; no clamp on guide position, so extreme drags may create awkward geometry.
- **Study notes:** Key pattern is “keep mutable constraint handle, replace it on interaction”.

### `sources/desktop/gtk/demos/gtk-demo/constraints_vfl.c`
- **Purpose:** Demonstrates Visual Format Language (VFL) as compact syntax for constraints.
- **Important symbols/config:** `vfl[]` lines for horizontal/vertical relations; `gtk_constraint_layout_add_constraints_from_description()` with spacing parameters (`8, 8`) and object-name bindings (`"button1"`, etc.); parse errors logged via `GError`.
- **Dependencies:** GTK constraint/VFL parser and object mapping from symbolic names to widgets.
- **Integration role:** Alternative to manual `gtk_constraint_new()` calls; educational equivalence between textual and explicit constraints.
- **Risks:** VFL strings are concise but opaque; parsing errors are runtime-only and easy to miss unless logs are watched.
- **Study notes:** Good side-by-side of conceptual constraints and VFL shorthand.

### `sources/desktop/gtk/demos/gtk-demo/css_accordion.c`
- **Purpose:** CSS-driven accordion-style hover expansion demo.
- **Important symbols/config:** Builds horizontal button row inside frame with class `"accordion"`; loads CSS resource `/css_accordion/css_accordion.css`; on window destroy, removes provider from display (`destroy_provider`).
- **Dependencies:** GTK CSS provider APIs and display-level style provider registration.
- **Integration role:** Minimal C host for a mostly-style behavior demo.
- **Risks:** Style provider attached at display scope can affect global style if selectors are broad (mitigated by `.accordion` scoping).
- **Study notes:** Example of keeping behavior in CSS transitions rather than widget logic.

### `sources/desktop/gtk/demos/gtk-demo/css_accordion.css`
- **Purpose:** Implements accordion visuals and transitions.
- **Important symbols/config:** Global reset for `.accordion, .accordion * { all: unset; ... }`; long-duration transitions (1s); patterned multi-gradient container background; button hover expands horizontal padding; active state color override.
- **Dependencies:** GTK CSS engine support for gradients, transitions, pseudo-classes.
- **Integration role:** Entire interaction effect (expansion/color changes) lives here.
- **Risks:** `all: unset` can remove accessibility/theme defaults; large padding transitions can cause layout shifts.
- **Study notes:** Useful for layered-gradient background techniques and hover-based width illusion.

### `sources/desktop/gtk/demos/gtk-demo/css_basics.c`
- **Purpose:** Live CSS editor demo with parser feedback.
- **Important symbols/config:** `css_text_changed()` recompiles CSS on each edit; `show_parsing_error()` underlines warning/error ranges in `GtkTextBuffer`; `apply_css()` installs provider at high priority and auto-removes via `g_object_set_data_full`.
- **Dependencies:** GTK text buffer/tags, `GtkCssProvider::parsing-error`, resource loading of `/css_basics/css_basics.css`.
- **Integration role:** Reusable pattern for interactive theme prototyping.
- **Risks:** Reparse on every keystroke may be expensive for larger stylesheets; display-global provider affects all widgets unless narrowly scoped selectors are used.
- **Study notes:** Strong example of connecting diagnostics back to source locations.

### `sources/desktop/gtk/demos/gtk-demo/css_basics.css`
- **Purpose:** Starter stylesheet for the live editor demo.
- **Important symbols/config:** Imports reset via `resource://css_shadows/reset.css`; applies monospace green-on-white style to `.demo *`; explicit selection colors.
- **Dependencies:** Resource import path correctness and `.demo` class attached in C.
- **Integration role:** Baseline stylesheet users modify in the demo.
- **Risks:** Aggressive reset + universal selector can make controls unreadable or non-native quickly.
- **Study notes:** Demonstrates scope control through root class (`window.demo`).

### `sources/desktop/gtk/demos/gtk-demo/css_blendmodes.c`
- **Purpose:** Interactive chooser for CSS `background-blend-mode`.
- **Important symbols/config:** `blend_modes[]` table (name/id); `update_css_for_blend_mode()` loads resource CSS as format string and injects mode 3 times via `g_strdup_printf`; listbox row activation swaps active CSS.
- **Dependencies:** GTK Builder UI (`/css_blendmodes/blendmodes.ui`), CSS provider, listbox signals.
- **Integration role:** Couples UI selection to regenerated stylesheet for immediate visual comparison.
- **Risks:** Treating stylesheet as printf template needs controlled content; pragma suppresses format-literal warnings by design.
- **Study notes:** Good pattern for parameterized CSS demos without string-building entire styles manually.

### `sources/desktop/gtk/demos/gtk-demo/css_blendmodes.css`
- **Purpose:** Defines sample layered backgrounds and template slots for blend mode substitution.
- **Important symbols/config:** `image.blend0/1/2` each uses `%s` placeholder for mode; base sample images (`ducky.png`, `blends.png`, `cmy.jpg`); doubled percent tokens (`0%%`) survive `printf`.
- **Dependencies:** Resource image assets and runtime string formatting in C.
- **Integration role:** Static demo scenes + dynamic blend-mode insertion points.
- **Risks:** If placeholder count mismatches C formatting args, load will fail; fixed 200px sizes limit responsiveness.
- **Study notes:** Demonstrates how to make CSS “templatable” for runtime experiments.

### `sources/desktop/gtk/demos/gtk-demo/css_multiplebgs.c`
- **Purpose:** Live editor for multiple-background CSS patterns over an overlay scene.
- **Important symbols/config:** `GtkOverlay` with `#canvas` drawing area and centered `#bricks-button`; `GtkPaned` splits visual area and editable CSS text; same parse-error highlighting pattern as other CSS demos.
- **Dependencies:** CSS provider + text editing pipeline; resource `/css_multiplebgs/css_multiplebgs.css`.
- **Integration role:** Visual sandbox for background layers/gradients while keeping an interactive foreground widget.
- **Risks:** Display-wide provider and live reload can impact performance/usability if stylesheet grows.
- **Study notes:** Useful structure for “preview + editor” UI in GTK.

### `sources/desktop/gtk/demos/gtk-demo/css_multiplebgs.css`
- **Purpose:** Library of patterned background examples (mostly commented toggles).
- **Important symbols/config:** Imports reset + shared `cssview.css`; active default is simple blue `#canvas`; commented blocks for Bricks/Tartan/Stripes/Lined Paper with backdrop variants and `@define-color`.
- **Dependencies:** GTK CSS support for gradients, backdrop state, color functions.
- **Integration role:** Editable content for the multiple-background demo; users uncomment/switch pattern blocks.
- **Risks:** Many large gradient declarations are hard to debug; mutually exclusive blocks rely on manual commenting discipline.
- **Study notes:** Acts like a pattern cookbook rather than single production stylesheet.

### `sources/desktop/gtk/demos/gtk-demo/css_pixbufs.c`
- **Purpose:** Live CSS editor for animated image-background composition.
- **Important symbols/config:** Same editor/parsing-error framework; initial CSS loaded from resource path `/css_pixbufs/gtk.css` (note filename differs from snippet name); applies class `"demo"` to window.
- **Dependencies:** CSS provider, text buffer tooling, resource bundle consistency.
- **Integration role:** Host for the animated-background stylesheet demo.
- **Risks:** Potential resource naming confusion (`gtk.css` vs file named `css_pixbufs.css` in source listing); animation-heavy CSS can tax rendering.
- **Study notes:** Mirrors other CSS demos, so compare for shared abstraction opportunities.

### `sources/desktop/gtk/demos/gtk-demo/css_pixbufs.css`
- **Purpose:** Complex animated multi-image background using CSS keyframes.
- **Important symbols/config:** Two keyframes: `move-the-image` (many position steps) and `size-the-image`; `window.demo` stacks 9 background layers (8 icons + repeating background) and animates position/size concurrently.
- **Dependencies:** Multiple resource image files, GTK CSS animation support.
- **Integration role:** Core visual effect for “Animated Backgrounds” demo; also styles editor widgets for readability.
- **Risks:** Very verbose keyframes are hard to maintain; high-frequency multi-layer animation may impact low-end systems.
- **Study notes:** Good reference for advanced background-layer animation choreography.

### `sources/desktop/gtk/demos/gtk-demo/css_shadows.c`
- **Purpose:** Live CSS shadow demo applied to a simple toolbar.
- **Important symbols/config:** `create_toolbar()` builds icon/text buttons; same live CSS editing and parse-highlight pipeline; initial CSS from `/css_shadows/gtk.css`; start pane not resizable.
- **Dependencies:** GTK button/icon widgets, CSS provider, text buffer signals.
- **Integration role:** Demonstrates text/icon/box shadows with immediate editing feedback.
- **Risks:** Global provider priority `G_MAXUINT` can override theme strongly during demo lifetime.
- **Study notes:** Minimal target UI helps isolate shadow effects for learning.

### `sources/desktop/gtk/demos/gtk-demo/css_shadows.css`
- **Purpose:** Shadow-focused stylesheet for toolbar/button interactions.
- **Important symbols/config:** Imports reset + shared editor style; striped window background; hover uses `text-shadow`, `-gtk-icon-shadow`, inset `box-shadow`; active state tweaks padding to simulate press depth.
- **Dependencies:** GTK-specific CSS properties (`-gtk-icon-shadow`, `alpha()` function).
- **Integration role:** Demonstrates combined visual-depth cues on interaction states.
- **Risks:** Interaction padding shifts may cause slight layout jitter; GTK-specific properties reduce portability to web CSS.
- **Study notes:** Good example of combining shadow and geometry changes for tactile feedback.

### `sources/desktop/gtk/demos/gtk-demo/cssview.css`
- **Purpose:** Shared styling for text editor/paned UI across CSS demos.
- **Important symbols/config:** Targets `window.demo .view`, selection, scrollbar trough/slider, paned separator hover; uses translucent backgrounds for overlay readability.
- **Dependencies:** Demo windows must have `"demo"` class for selectors to match.
- **Integration role:** Reused utility stylesheet imported by multiple demo CSS files.
- **Risks:** If selector naming/class changes, editor appearance degrades consistently across demos.
- **Study notes:** Centralized shared CSS reduces duplication among demo assets.

### `sources/desktop/gtk/demos/gtk-demo/cursors.c`
- **Purpose:** Cursor showcase for named CSS cursors and callback-generated custom cursor.
- **Important symbols/config:** Global singleton `window`; loads `/cursors/cursors.css`; `cursor_callback()` rasterizes SVG resource at requested scale/size, returns `GdkTexture`, sets hotspot; assigns callback cursor to widget `logo_callback` from Builder UI.
- **Dependencies:** GTK Builder (`/cursors/cursors.ui`), GDK cursor callback API, pixbuf/texture conversion, cursor resource image.
- **Integration role:** Demonstrates dynamic cursor generation with fallback-safe resource loading.
- **Risks:** Uses deprecated pixbuf-to-texture path inside deprecation suppression block; callback failures only print to stdout.
- **Study notes:** Valuable reference for HiDPI-aware cursor sizing and hotspot math.

### `sources/desktop/gtk/demos/gtk-demo/cursors.css`
- **Purpose:** Minimal style helper for cursor demo background contrast.
- **Important symbols/config:** `.cursorbg` diagonal black/white gradient.
- **Dependencies:** Class assignment in UI file (not shown here) for effect visibility.
- **Integration role:** Improves cursor visibility against split-tone backdrop.
- **Risks:** None significant; purely cosmetic and isolated.
- **Study notes:** Simple contrast background is useful for pointer-shape demonstrations.

