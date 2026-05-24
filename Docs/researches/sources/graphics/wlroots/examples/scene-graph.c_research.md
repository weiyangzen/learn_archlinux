# Research: sources/graphics/wlroots/examples/scene-graph.c

Source group: `group-022280-e5682af1efbe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/examples/pointer.c`
- **Purpose**: Demonstrates wlroots cursor/input plumbing across pointer, touch, tablet, keyboard, and output rendering. Background color changes with pointer button/axis; `Esc` exits.
- **Important symbols/config**
  - `struct sample_state`: central app state, listeners, cursor/layout, color state.
  - `warp_to_touch()`: averages active touch points and warps cursor to centroid.
  - Cursor handlers: `handle_cursor_motion*`, `handle_cursor_button`, `handle_cursor_axis`.
  - Touch handlers: `handle_touch_down/up/motion/cancel`.
  - Output lifecycle: `new_output_notify`, `output_frame_notify`, `output_remove_notify`.
  - Input lifecycle: `new_input_notify` with per-keyboard XKB setup.
- **Dependencies**: wlroots backend/renderer/allocator/cursor/output-layout/input APIs, Wayland server core, xkbcommon.
- **Integration role**: Reference implementation for event-listener wiring and multi-device attachment via `wlr_cursor_attach_input_device`.
- **Risks / caveats**
  - `touch_point` entries are removed from list but never `free`d (`up` path leaks).
  - `handle_touch_cancel` is TODO, so canceled contacts may remain stale.
  - Some state/listener fields appear unused (`compositor`, several tablet listeners), useful to flag when copying patterns.
- **Study notes**: Good example of absolute vs relative motion handling and output render-pass + software cursor composition.

## `sources/graphics/wlroots/examples/rotation.c`
- **Purpose**: Renders tiled `cat` texture with animated offsets; applies output transform (`-r 90|180|270|flipped...`) and keyboard-controlled velocity.
- **Important symbols/config**
  - CLI parsing in `main()` maps `-r` strings to `enum wl_output_transform`.
  - `sample_output` stores per-output offsets/velocities.
  - `output_frame_notify()` draws repeating texture grid and advances offsets by frame delta.
  - Arrow keys call `update_velocities()`; `Esc` terminates.
- **Dependencies**: wlroots rendering/output/input APIs, xkbcommon, `cat.h` embedded texture data, DRM format constants.
- **Integration role**: Demonstrates transform-aware rendering and per-output animation state.
- **Risks / caveats**
  - Frame timing uses shared `sample->last_frame`; with multiple outputs, delta coupling can cause inconsistent motion.
  - No explicit cleanup for some global objects on exit (example-quality, not production teardown).
- **Study notes**: Useful for output transform testing and keyboard-to-render-state feedback loops.

## `sources/graphics/wlroots/examples/scene-graph.c`
- **Purpose**: Minimal compositor using wlroots scene graph; stacks new surfaces with an offset border; no input handling.
- **Important symbols/config**
  - `server` owns display/backend/scene/compositor listeners.
  - `server_handle_new_surface()` creates `wlr_scene_rect` border + `wlr_scene_surface`.
  - `surface_handle_commit()` resizes border to current surface size; initializes XDG toplevel size (`0,0` = compositor chooses).
  - `output_handle_frame()` commits scene output and sends frame done.
  - Optional `-s <startup-command>` launches a client after compositor startup.
- **Dependencies**: wlroots scene/compositor/xdg-shell/output APIs, Wayland server core, POSIX `fork/exec`.
- **Integration role**: Core reference for scene-graph-based composition versus manual render-pass drawing.
- **Risks / caveats**
  - `struct surface.link` is removed on destroy but never inserted in a list in this file.
  - `surface_handle_destroy()` removes `destroy` listener/link but not `commit` listener explicitly.
  - Output objects are allocated without a shown output-destroy listener, so lifecycle management is intentionally minimal.
- **Study notes**: Best read as conceptual scene API sample, not full compositor lifecycle hygiene.

## `sources/graphics/wlroots/examples/simple.c`
- **Purpose**: Smallest end-to-end wlroots example: single-color animated background + keyboard `Esc` exit.
- **Important symbols/config**
  - `sample_state.color` and `dec` drive RGB channel cross-fade.
  - `output_frame_notify()` computes elapsed ms and updates color progression.
  - Standard output/input listeners with XKB keymap setup.
- **Dependencies**: wlroots backend/renderer/allocator/output/input, Wayland server core, xkbcommon.
- **Integration role**: Baseline template for backend startup, render-pass usage, and keyboard event handling.
- **Risks / caveats**
  - If frame gaps are large, color jump can be abrupt (time-step based).
  - Example does not show extensive teardown/error-path cleanup.
- **Study notes**: Good starter for understanding wlroots event loop and render-pass commit flow.

## `sources/graphics/wlroots/examples/tablet.c`
- **Purpose**: Visualizes tablet tool + tablet pad input (position, pressure, tilt, button/ring effects) by drawing a pad and cursor markers.
- **Important symbols/config**
  - `sample_state` stores current tool/pad-derived state (`x/y`, pressure, tilt, proximity, colors, pad size).
  - Tablet tool listeners: `axis`, `proximity`, `button`.
  - Tablet pad listeners: `button`, `ring`.
  - `output_frame_notify()` draws pad rect and tool indicator(s) based on live input state.
- **Dependencies**: wlroots tablet tool/pad/input/output/render APIs, xkbcommon for keyboard exit.
- **Integration role**: Demonstrates non-pointer advanced input integration and visual feedback mapping.
- **Risks / caveats**
  - `ring` is captured but not rendered (`TODO` comment).
  - State is global across devices; concurrent tablet tools/pads can overwrite each other.
  - `tip` listener field exists but is not wired in this file.
- **Study notes**: Useful for axis-bitmask handling (`updated_axes`) and device capability fallback (`width_mm/height_mm` defaults).

## `sources/graphics/wlroots/examples/touch.c`
- **Purpose**: Tracks multitouch contacts and draws a cat texture at each touch point.
- **Important symbols/config**
  - `touch_point` list stores active contacts (`touch_id`, normalized `x/y`).
  - `touch_state` binds a touch device to down/up/motion/cancel listeners.
  - `output_frame_notify()` maps normalized touch coords to output pixel space.
  - Keyboard handling mirrors other examples (`Esc` exits).
- **Dependencies**: wlroots touch/input/output/render APIs, xkbcommon, `cat.h` texture data.
- **Integration role**: Reference for per-device touch listener registration and active-contact bookkeeping.
- **Risks / caveats**
  - On `up`/`cancel`, points are removed from list but not `free`d (memory leak).
  - Cancel handling is per-touch-id only; behavior depends on backend event semantics.
- **Study notes**: Clear model for maintaining active touches and rendering per-contact sprites each frame.

