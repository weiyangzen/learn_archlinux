# Research: sources/desktop/gtk/gdk/deprecated/gdkpixbuf.h

Source group: `group-010470-c952ad9f168b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gdk/deprecated/gdkpixbuf.c`

**Purpose**
- Implements deprecated bridging APIs from modern GDK/cairo image sources to legacy `GdkPixbuf`:
  - `gdk_pixbuf_get_from_surface()`
  - `gdk_pixbuf_get_from_texture()`
- Exists to support older pixbuf-based consumers while GTK/GDK favors `GdkTexture`.

**Important symbols / behavior**
- `gdk_cairo_format_for_content()`: maps `cairo_content_t` to image surface formats (`RGB24`, `A8`, `ARGB32`).
- `gdk_cairo_surface_coerce_to_image()`: copies any cairo surface region into an image surface for CPU-readable pixel access.
- `convert_alpha()`: converts cairo premultiplied ARGB32 to pixbuf-style unpremultiplied RGBA (with alpha=0 guard).
- `convert_no_alpha()`: extracts RGB from 32-bit cairo pixels for opaque pixbufs.
- `gdk_pixbuf_get_from_surface()`:
  - Validates input and dimensions.
  - Forces color content (`| CAIRO_CONTENT_COLOR`) and allocates 8-bit RGB pixbuf (with optional alpha).
  - Fast path: reuse image surface if format already matches.
  - Slow path: coerce/copy region to temporary image surface.
  - Converts pixel rows into pixbuf storage.
- `gdk_pixbuf_get_from_texture()`:
  - Uses `GdkTextureDownloader` with explicit memory format (`GDK_MEMORY_GDK_PIXBUF_ALPHA/OPAQUE`).
  - Wraps downloaded bytes via `gdk_pixbuf_new_from_data()` and lifetime callback `pixbuf_texture_unref_cb`.

**Dependencies**
- Internal GDK private APIs: `gdkmemoryformatprivate.h`, `gdkmemorytextureprivate.h`, `gdktexturedownloaderprivate.h`.
- Public libs: cairo and `gdk-pixbuf`.
- GLib object/memory types (`GBytes`, `g_return_val_if_fail`, etc.).

**Integration role**
- Compatibility layer inside `gdk/deprecated`; converts between rendering/storage abstractions used by old and new code paths.
- Helps incremental migration from pixbuf/cairo workflows to texture-centric rendering.

**Risks / caveats**
- Deprecated in 4.12: future removal risk for downstream callers.
- CPU-side copy/conversion overhead can be significant for large images or frequent calls.
- Pixel conversion assumes expected cairo byte layout for channel extraction; portability relies on cairo format guarantees.
- `gdk_pixbuf_get_from_texture()` ties to private downloader API internals, increasing maintenance sensitivity.

**Study notes**
- Key technical nuance: premultiplied-alpha undo in `convert_alpha()` is central for correctness when round-tripping cairo → pixbuf.
- `gdk_pixbuf_get_from_surface()` has a deliberate fast path to avoid extra copies when source surface is already a matching image surface.

---

### `sources/desktop/gtk/gdk/deprecated/gdkpixbuf.h`

**Purpose**
- Public deprecated header declaring pixbuf conversion APIs in GDK.

**Important symbols / configuration**
- Include guard policy enforces inclusion via `<gdk/gdk.h>` (`__GDK_H_INSIDE__` / `GTK_COMPILATION` check).
- Declares:
  - `gdk_pixbuf_get_from_surface(...)`
  - `gdk_pixbuf_get_from_texture(...)`
- Both marked `GDK_DEPRECATED_IN_4_12`.

**Dependencies**
- `gdk/gdktypes.h`
- `gdk-pixbuf/gdk-pixbuf.h`
- cairo type usage through function signature (`cairo_surface_t *`).

**Integration role**
- Exposes legacy bridge APIs to consumers still operating on `GdkPixbuf`.
- Signals migration direction via compile-time deprecation markers.

**Risks / caveats**
- Downstream builds may treat deprecations as warnings/errors.
- Strong indicator these APIs are transitional and should not be new dependency points.

**Study notes**
- Good migration checkpoint file: any inclusion/use in tree identifies legacy image pipeline usage to refactor.

---

### `sources/desktop/gtk/gdk/deprecated/meson.build`

**Purpose**
- Registers deprecated GDK pixbuf bridge source/header into the build lists.

**Important symbols / configuration**
- `gdk_deprecated_sources = files(['gdkpixbuf.c'])`
- `gdk_deprecated_headers = files(['gdkpixbuf.h'])`

**Dependencies**
- Meson build system conventions; consumed by higher-level GDK build scripts.

**Integration role**
- Keeps deprecated module explicitly partitioned, making optional cleanup/removal straightforward.

**Risks / caveats**
- If deprecated module is removed/changed, references in parent `meson.build` must be kept consistent.

**Study notes**
- The isolated list structure suggests intentional containment of deprecated APIs for phased retirement.

