## `sources/desktop/gtk/gtk/emoji/nl.data` (CHUNK `chunk-e500de3c6abf-00002-of-00002`)

### Purpose
This chunk is the tail of a compiled Dutch emoji data blob (`nl.data`, 262,613 bytes) used by GTK’s emoji chooser/completion path. It is not source text; it is serialized `GVariant` payload data loaded at runtime.

### Important Symbols / Configuration
- Declared format (from generator and consumer code): `a(aussasasu)`:
  - codepoint array, English label, localized label, English keywords, localized keywords, group id.
- Runtime loading path:
  - Resource key: `/org/gtk/libgtk/emoji/nl.data`
  - Fallback bundle location: `/usr/share/gtk-4.0/emoji/nl.gresource`
- This chunk (offset `0x40000` to EOF) is dominated by little-endian 32-bit values that monotonically increase (e.g. `00 f5 c0 03`, `00 41 c1 03`, ...), consistent with internal offset/index tables near the end of serialized variant data.

### Dependencies
- Build-time generation: `emoji/convert-emoji.c` using `json-glib` and Emojibase JSON.
- Runtime decode/use: `gtkemojichooser.c` via `g_variant_new_from_bytes(..., G_VARIANT_TYPE("a(aussasasu)"), TRUE)` and GLib resource APIs.

### Integration Role
- `nl.data` is one locale-specific member of GTK emoji datasets (`*.data`) packaged into gresources.
- `GtkEmojiChooser` selects locale data via language resolution (`full locale` -> `short locale` -> `en` fallback), then iterates entries and uses names/keywords for search and group placement.

### Risks
- Binary format coupling: any schema drift between generator and consumer (`a(aussasasu)`) will break parsing.
- Corruption risk: tail index/offset regions are sensitive; minor byte damage can invalidate lookups or iteration.
- Locale quality dependency: search relevance depends on localized keywords/labels quality from upstream emoji JSON.

### Study Notes
- The provided chunk is only a partial binary view; symbols are inferred from adjacent source (`convert-emoji.c`, `gtkemojichooser.c`) rather than directly readable in this region.
- For deeper reverse mapping, inspect the full variant with a decoder against `a(aussasasu)` instead of raw hex.
