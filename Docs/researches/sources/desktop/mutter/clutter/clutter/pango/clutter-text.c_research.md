# Research: sources/desktop/mutter/clutter/clutter/pango/clutter-text.c

Source group: `group-011541-4f784f5b66c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/clutter/clutter/pango/clutter-text.c`

### Purpose
Implements `ClutterText`, a `ClutterActor` that renders, edits, selects, and paints text using Pango, with IME/preedit support, accessibility state updates, cursor/selection rendering, and animated color properties.

### Important symbols and configuration
- Core private state: `ClutterTextPrivate` (buffer, font, attributes, cursor/selection, layout offsets, colors, IME/preedit state, password mode, input hints/purpose, flags).
- Layout cache:
  - `N_CACHED_LAYOUTS` = `6`
  - `LayoutCache { PangoLayout *layout; guint age; }`
  - LRU-like replacement via `cache_age`.
- Input focus bridge:
  - `ClutterTextInputFocus` subclass of `ClutterInputFocus`
  - hooks: `request_surrounding`, `delete_surrounding`, `commit_text`, `set_preedit_text`.
- Constants:
  - `DEFAULT_CURSOR_SIZE`, `CURSOR_Y_PADDING`, `TEXT_PADDING`.
- Properties/signals:
  - Large GObject property table (`PROP_*`) for text, font, wrapping, cursor, selection, password, max length, input hints/purpose.
  - Signals: `text-changed`, `insert-text`, `delete-text`, `cursor-changed`, `activate`.
- Key bindings installed in class init for movement, selection, deletion, activation.

### Dependencies
- Text/layout/bi-di: `Pango`, `FriBidi`.
- Rendering/colors: `Cogl` pipeline/framebuffer/color state.
- Scene/input/framework: Clutter actor lifecycle, layout/paint APIs, gestures, binding pool, backend/input method, resource scale handling.
- Accessibility: `ATK` states and password role updates.

### Integration role
- This is the behavioral implementation behind public API in `clutter-text.h`.
- Integrates with `ClutterTextBuffer` for storage and emits pre-change action signals (`insert-text`/`delete-text`) plus post-change notifications.
- Hooks into Clutter’s allocation/paint/resource-scale pipeline and input-method focus lifecycle.
- Supports both display-only and interactive editing/selecting modes, including pointer gesture selection and keyboard navigation/edit commands.

### Risks and edge cases
- UTF-8 complexity: many byte/char offset conversions (`offset_to_bytes`, `bytes_to_offset`); off-by-one bugs are easy.
- Sentinel position `-1` means “end of text” across many paths; mixing with selection/preedit logic is fragile.
- Cache invalidation correctness is critical (`clutter_text_dirty_cache`, resource scale changes, settings change, attributes changes).
- Password mode has intentional temporary last-character reveal (`password_hint_visible`); security UX must match platform policy.
- Selection/cursor paint-volume union logic is tightly coupled to paint path; divergence can cause redraw artifacts.
- `use-markup` + editable mode intentionally ignores markup attributes in effective styling; surprising unless known.

### Study notes
- Trace typical edit flow:
  - key/IME event → text insertion/deletion API → buffer signal callbacks → relayout/redraw + property/signal emission.
- Trace layout flow:
  - `clutter_text_get_layout` → cache lookup/create → attribute merge + resource scale attribute injection.
- Trace painting flow:
  - layout selection → optional clip/scroll offsets → text draw → selection/cursor overlay.
- For bug-hunting, prioritize:
  - selection math under preedit/password/single-line scroll,
  - cursor rect updates with resource scale changes,
  - notify ordering around buffer and cursor/selection updates.

---

## `sources/desktop/mutter/clutter/clutter/pango/clutter-text.h`

### Purpose
Public API declaration for `ClutterText` and `ClutterTextClass`, exposing creation, text/buffer manipulation, formatting/layout controls, cursor/selection APIs, editing behavior, IME preedit hooks, and coordinate conversion helpers.

### Important symbols and configuration
- Type and class:
  - `CLUTTER_TYPE_TEXT`
  - `G_DECLARE_DERIVABLE_TYPE(ClutterText, ..., ClutterActor)`
  - class signal handlers: `text_changed`, `activate`, `cursor_changed`.
- API groups:
  - Construction: `clutter_text_new*`.
  - Buffer/text: `get/set_buffer`, `get/set_text`, `set_markup`, insert/delete/get chars.
  - Typography/layout: font name/description, ellipsize, wrap, wrap-mode, alignment, justify, attributes, markup toggle, `get_layout`.
  - Interaction: editable/selectable/activatable, single-line mode.
  - Cursor/selection: position, visibility, color, size, rect, selection bounds/colors/text.
  - Security-ish display: password char.
  - Limits/input method metadata: max length, input hints/purpose, preedit string.
  - Geometry helpers: coords↔position, layout offsets.
  - Misc: `clutter_text_activate`, `clutter_text_has_preedit`.

### Dependencies
- Depends on `clutter-actor.h`, `clutter-text-buffer.h`, and Pango types.
- Exposes Cogl/graphene/Clutter enums through function signatures and property-related types.

### Integration role
- Acts as the stable contract consumed by callers and by language bindings/introspection.
- Maps directly to implementation in `clutter-text.c`; function names and behavior are largely 1:1.

### Risks and study notes
- API uses character positions (`gssize/gint`) rather than byte indices; callers must pass UTF-8 character offsets.
- Several setters accept nullable values with semantic fallbacks (`font-name`, colors, markup/preedit strings); behavior depends on internal defaults.
- Good study path: read this header first to frame the surface area, then map each API family to corresponding implementation blocks in `clutter-text.c`.

