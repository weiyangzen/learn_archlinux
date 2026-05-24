# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/gtk/gtkwaylandsink.c

Source group: `group-024656-6bc07e352ce3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/gtk/gtkwaylandsink.c`

**Purpose**
- GTK3 demo app showing how to embed `gtkwaylandsink` video output into a GTK window and control pipeline states.
- Supports two modes: URI playback (`playbin`) and synthetic test video (`videotestsrc` pipeline).

**Important symbols / configuration**
- Global CLI flags via `GOptionEntry`:
  - `--live` / `-l`: sets `is-live=true` on `videotestsrc`.
  - `--scrollable` / `-s`: wraps sink widget in `GtkScrolledWindow`.
- `DemoApp` struct:
  - `app_widget`, `pipeline`, `argv/current_uri` for playlist loop, `is_fullscreen`.
- `on_about_to_finish()`: implements simple looping/playlist by rotating `argv` and setting next `uri`.
- `build_window()`:
  - Loads `window.ui`.
  - Retrieves sink as `vsink` from pipeline/bin, with playbin fallback lookup via `video-sink`.
  - Pulls sink `widget` property and inserts into GTK box.
  - Wires playback state buttons and double-click fullscreen toggle.

**Dependencies**
- GStreamer core (`gst/gst.h`), GTK3 (`gtk/gtk.h`), GLib option parsing/signals.
- Runtime elements assumed available: `gtkwaylandsink`, `navigationtest`, `videotestsrc`, `videoconvert`, and `playbin`.

**Integration role**
- Test/example harness under `gst-plugins-bad/tests/examples`, validating GTK+Wayland sink embedding, interaction, and state transitions.
- Demonstrates both direct pipeline composition and `playbin` sink override patterns.

**Risks / caveats**
- Hard dependency on external `window.ui` in current working directory; startup aborts if missing.
- Uses `g_assert(sink)`; missing/renamed sink path crashes instead of graceful error.
- `uri` values are consumed directly from argv; requires valid GStreamer URI format.
- `navigationtest` presence may vary by build/config; pipeline creation could fail silently (`gst_parse_launch` error not captured).
- Fullscreen toggle relies on double-click event delivery on sink widget; behavior can vary with wrapper/scrolled window.

**Study notes**
- Useful reference for extracting and embedding sink-owned GTK widget (`"widget"` property pattern).
- Shows practical bus error handling + pipeline teardown and simple `about-to-finish` looping hook.
- Good place to compare GTK widget ownership/refcount patterns when wrapping sink widgets.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/gtk/meson.build`

**Purpose**
- Conditionally builds the `gtkwaylandsink` demo executable in Wayland-capable GTK environments.

**Important symbols / configuration**
- `if not use_wayland: subdir_done()` hard-gates this example to Wayland builds.
- Build only when both `gtk_dep` and `gtk_wayland_dep` are found.
- Target:
  - `executable('gtkwaylandsink', 'gtkwaylandsink.c', extra_files: ['window.ui'], install: false, include_directories: [configinc], dependencies: [gtk_dep, gst_dep], c_args: gst_plugins_bad_args)`

**Dependencies**
- Meson variables from parent scope: `use_wayland`, `gtk_dep`, `gtk_wayland_dep`, `gst_dep`, `configinc`, `gst_plugins_bad_args`.

**Integration role**
- Keeps this demo out of non-Wayland/non-GTK builds, reducing irrelevant build failures in cross-platform CI/configurations.
- Marks `window.ui` as `extra_files` for IDE/build-system visibility, not installation.

**Risks / caveats**
- Runtime expects `window.ui` discoverable from execution directory; `install: false` means no deployment packaging behavior is provided here.
- Build-time checks ensure deps exist, but do not guarantee runtime plugin availability (`gtkwaylandsink` element).

**Study notes**
- Demonstrates typical Meson pattern for platform-scoped examples: early `subdir_done()` plus dependency guard.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/gtk/window.ui`

**Purpose**
- GTK Builder XML layout for demo window, video placeholder container, and state-control buttons.

**Important symbols / configuration**
- Root `GtkWindow` id: `window`, title: “GStreamer Wayland GTK Demo”.
- Main vertical `GtkBox` id: `box`:
  - First child is a `<placeholder/>` where C code inserts sink widget at runtime, then reorders to position 0.
- Button IDs expected by code:
  - `button_playing`, `button_paused`, `button_ready`, `button_null`.

**Dependencies**
- GTK+ 3.0 UI definition (`<requires lib="gtk+" version="3.0"/>`).
- Tight ID contract with `gtkwaylandsink.c` (`gtk_builder_get_object` calls by exact id).

**Integration role**
- Separates UI structure from pipeline logic; enables Glade-based editing without touching C control flow.
- Provides deterministic widget IDs for signal wiring in `build_window()`.

**Risks / caveats**
- ID changes in UI file will break runtime wiring (null widget pointers) unless C code is updated.
- Minimal layout/error-state affordances; optimized for demo, not robust product UX.

**Study notes**
- Clear example of “runtime insertion point” pattern via placeholder + container packing/reordering.
- Useful for tracing UI-to-code coupling in GTK Builder-driven test apps.

