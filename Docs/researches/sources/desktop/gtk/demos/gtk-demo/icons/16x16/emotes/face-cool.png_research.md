# Research: sources/desktop/gtk/demos/gtk-demo/icons/16x16/emotes/face-cool.png

Source group: `group-010389-3ddaabae5424`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/demos/gtk-demo/icons/16x16/emotes/face-cool.png`

**Purpose**
- Raster icon asset for GTK demo resources, likely representing a “cool face” emote in legacy/non-symbolic icon sets.

**Important symbols/configuration**
- Binary PNG (`16x16`, `8-bit RGBA`, non-interlaced), size `845` bytes.
- Explicitly packaged in GResource manifest at `demo.gresource.xml` line 435 under prefix `/org/gtk/Demo4`.
- No in-file symbols (non-code asset).

**Dependencies**
- Build/runtime dependency on GTK resource compilation pipeline (`demo.gresource.xml` -> compiled gresource blob).
- Consumer code/UI must load by resource path or icon theme mapping that includes this filename.

**Integration role**
- Part of the demo’s bundled icon inventory alongside action/category/status icons and symbolic SVG icons.
- Declared with other `16x16` PNG assets, indicating use as a small UI icon fallback/complement in demos.
- Not directly referenced by text `icon-name` lookups found in `.ui` files (`face-cool-symbolic` appears there instead), so this file may be used indirectly or by other icon-loading paths.

**Risks**
- Easy to orphan: if no runtime lookup resolves `face-cool.png`, it remains packaged but unused.
- Pixel-size-specific (`16x16`) raster asset can look blurry if scaled.
- Renaming/moving without manifest update will break resource compilation/runtime lookup.

**Study notes**
- Verify actual consumers by tracing resource loads (e.g., `gdk_texture_new_from_resource`, `gtk_image_set_from_resource`, or icon theme fallback mapping) in demo C sources.
- Compare usage pattern with nearby symbolic icons to understand when GTK demo prefers PNG vs symbolic SVG assets.

