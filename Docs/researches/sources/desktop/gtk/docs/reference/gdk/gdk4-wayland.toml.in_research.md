# Research: sources/desktop/gtk/docs/reference/gdk/gdk4-wayland.toml.in

Source group: `group-010414-0f799c3a5486`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/docs/reference/gdk/cairo.md`
- **Purpose:** Explains how GDK/GTK4 integrates with Cairo without wrapping Cairo directly.
- **Important symbols/config:** `GtkDrawingArea`, `gtk_snapshot_append_cairo`, `Gdk.Rectangle`, `Gdk.RGBA`, `GdkPixbuf`, `Gdk.Surface`.
- **Dependencies:** Cairo API/manual, GTK4 drawing/snapshot APIs.
- **Integration role:** Conceptual bridge page for docs users moving from GDK drawing concepts to Cairo rendering paths.
- **Risks:** Readers may incorrectly assume direct Cairo drawing on `Gdk.Surface` is supported.
- **Study notes:** Focus on “not possible directly on `Gdk.Surface`” and the two sanctioned GTK4 paths.

### `sources/desktop/gtk/docs/reference/gdk/gdk4-wayland.toml.in`
- **Purpose:** gidocgen config template for GDK Wayland backend docs.
- **Important symbols/config:** `[library]`, `docs_url`, `dependencies = ["Gdk-4.0"]`, `devhelp = true`, `[theme]`, `[source-location]`, `[extra].urlmap_file`.
- **Dependencies:** GDK core docs namespace (`Gdk-4.0`) and shared `urlmap.js`.
- **Integration role:** Produces installable Wayland-specific API docs and links to upstream source browsing.
- **Risks:** Dependency `docs_url` points to `https://docs.gtk.org/gdk/` (non-`gdk4` path), possibly inconsistent with other configs.
- **Study notes:** Compare with X11/main TOML for drift in URLs and metadata.

### `sources/desktop/gtk/docs/reference/gdk/gdk4-x11.toml.in`
- **Purpose:** gidocgen config template for GDK X11 backend docs.
- **Important symbols/config:** Similar to Wayland template; `docs_url = https://docs.gtk.org/gdk4-x11/`; dependency docs points to `gdk4`.
- **Dependencies:** Core `Gdk-4.0`.
- **Integration role:** Backend-specific doc site generation for X11 APIs.
- **Risks:** Minor metadata divergence from Wayland template can cause cross-doc inconsistency.
- **Study notes:** Keep parity checks between backend TOMLs during doc maintenance.

### `sources/desktop/gtk/docs/reference/gdk/gdk4.toml.in`
- **Purpose:** Primary gidocgen template for core GDK4 docs.
- **Important symbols/config:**  
  - Rich dependency map (`GObject`, `Gio`, `cairo`, `Pango`, `GdkPixbuf`)  
  - `related = ["GdkWayland-4.0", "GdkX11-4.0"]`  
  - `content_files` (keys/cairo/pango/backend guides)  
  - large `content_images` list, `content_base_url`, `[[object]]` hide/ignore rules.
- **Dependencies:** GIR namespace docs plus external Cairo manual.
- **Integration role:** Central index and content assembly point for the GDK docs site.
- **Risks:** Large static image list and object-filter patterns can silently drift from actual content/API.
- **Study notes:** This file defines doc topology; track it first when doc outputs look wrong.

### `sources/desktop/gtk/docs/reference/gdk/general.md`
- **Purpose:** Documents deprecation/version-warning control macros.
- **Important symbols/config:** `GDK_DISABLE_DEPRECATION_WARNINGS`, `GDK_VERSION_MIN_REQUIRED`, `GDK_VERSION_MAX_ALLOWED`.
- **Dependencies:** Compiler preprocessing and GTK/GDK header annotations.
- **Integration role:** Build-time API policy guidance for app/library maintainers.
- **Risks:** Incorrect macro bounds can hide needed warnings or allow unsupported API usage.
- **Study notes:** Treat MIN/MAX macros as part of project compatibility policy, not ad-hoc flags.

### `sources/desktop/gtk/docs/reference/gdk/keys.md`
- **Purpose:** Deep reference on keyvals, keymap groups/levels, and consumed modifiers.
- **Important symbols/config:** `GDK_KEY_*`, `Gdk.KeymapKey`, `Gdk.Display.map_keycode/map_keyval`, `Gdk.KeyEvent`, `consumed_modifiers`.
- **Dependencies:** Upstream X11 key symbol updates; GDK key translation logic.
- **Integration role:** Authoritative behavioral guide for keyboard handling and accelerator matching.
- **Risks:** Misusing consumed modifiers (especially old pattern) causes accelerator bugs across layouts/modifier combos.
- **Study notes:** The “XXX Don’t do this XXX” section is critical migration guidance.

### `sources/desktop/gtk/docs/reference/gdk/macos.md`
- **Purpose:** macOS backend-specific API usage and backend detection pattern.
- **Important symbols/config:** `GDK_WINDOWING_MACOS`, `<gdk/macos/gdkmacos.h>`, `gtk4-macos`, `GDK_IS_MACOS_DISPLAY`.
- **Dependencies:** Build-time backend enable flags and runtime `Gdk.Display` type checks.
- **Integration role:** Safe conditional compilation/runtime branching for multi-backend binaries.
- **Risks:** Compile-time-only checks are insufficient; runtime mismatch can crash or misbehave.
- **Study notes:** Use paired compile-time + runtime gating exactly as shown.

### `sources/desktop/gtk/docs/reference/gdk/meson.build`
- **Purpose:** Build orchestration for generating/checking GDK docs with gidocgen.
- **Important symbols/config:** `configure_file`, `custom_target('gdk4-doc'/'gdk4-x11-doc'/'gdk4-wayland-doc')`, `test('doc-check-*')`, `x11_enabled`, `wayland_enabled`.
- **Dependencies:** `gidocgen`, GIR inputs (`gdk_gir`, `gdk_x11_gir`, `gdk_wayland_gir`), docs option.
- **Integration role:** Connects TOML templates + GIR metadata into produced and validated docs artifacts.
- **Risks:** X11 check is in `suite: ['docs', 'failing']`, indicating known instability/expected failures.
- **Study notes:** If docs CI fails, inspect generated TOML and include paths first.

### `sources/desktop/gtk/docs/reference/gdk/pango.md`
- **Purpose:** Explains Pango usage from GDK/GTK contexts, plus transformed-text Cairo example.
- **Important symbols/config:** `gdk_pango_context_get_for_display`, `PANGO_SCALE`, `PANGO_PIXELS`, `pango_cairo_show_layout`, `pango_cairo_update_layout`.
- **Dependencies:** Pango + PangoCairo + Cairo + GDK surface sizing.
- **Integration role:** Practical text rendering guidance for doc consumers writing custom drawing code.
- **Risks:** Unit conversion mistakes (Pango fixed-point vs pixels) and stale transforms if layout not updated.
- **Study notes:** In transformed rendering, `pango_cairo_update_layout` timing is key.

### `sources/desktop/gtk/docs/reference/gdk/popup-at.svg`
- **Purpose:** Diagram asset (likely popup positioning/anchor behavior illustration for docs).
- **Important symbols/config:** Extensive `<defs>` gradients/markers, multiple groups, embedded base64 PNG `<image>` elements, Inkscape metadata (`0.91`).
- **Dependencies:** SVG renderer support for embedded raster data, gradients, markers.
- **Integration role:** Visual reference consumed by generated docs pages.
- **Risks:** Very large embedded raster payloads make diffs/reviews hard and inflate repo/docs size; legacy Inkscape output may produce noisy edits.
- **Study notes:** Prefer editing with SVG-aware tooling; expect nontrivial diffs even for small visual changes.

### `sources/desktop/gtk/docs/reference/gdk/urlmap.js`
- **Purpose:** Namespace-to-doc-base URL map used for cross-link generation.
- **Important symbols/config:** `baseURLs` entries for `GLib`, `GObject`, `Gio`, `Gdk`, `GdkWayland`, `GdkX11`, `Gsk`, `Gtk`, `Pango`, `PangoCairo`, `GdkPixbuf`.
- **Dependencies:** docs.gtk.org URL structure.
- **Integration role:** Enables stable inter-namespace links in generated documentation.
- **Risks:** URL drift or namespace rename breaks cross-references silently.
- **Study notes:** Keep synchronized with TOML `docs_url` and actual namespace names in GIR/docs.

### `sources/desktop/gtk/docs/reference/gdk/wayland.md`
- **Purpose:** Wayland backend-specific API usage and backend detection.
- **Important symbols/config:** `GDK_WINDOWING_WAYLAND`, `<gdk/wayland/gdkwayland.h>`, `gtk4-wayland`, `GDK_IS_WAYLAND_DISPLAY`.
- **Dependencies:** Multi-backend build options + runtime display type.
- **Integration role:** Guides safe use of Wayland-only APIs in portable apps.
- **Risks:** Calling Wayland APIs without dual checks in mixed-backend builds.
- **Study notes:** Pattern mirrors macOS/X11 docs; maintain consistency across backend guides.

### `sources/desktop/gtk/docs/reference/gdk/x11.md`
- **Purpose:** X11 backend-specific API usage and backend detection.
- **Important symbols/config:** `GDK_WINDOWING_X11`, `<gdk/x11/gdkx.h>`, `gtk4-x11`, `GDK_IS_X11_DISPLAY`.
- **Dependencies:** X11 backend availability and runtime display type.
- **Integration role:** Equivalent of Wayland/macOS guide for X11-specific integrations.
- **Risks:** Incorrect assumptions about active backend in multi-backend deployments.
- **Study notes:** Compile-time macro + runtime type check is the intended portability contract.

