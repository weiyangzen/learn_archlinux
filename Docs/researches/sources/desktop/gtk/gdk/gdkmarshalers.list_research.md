# Research: sources/desktop/gtk/gdk/gdkmarshalers.list

Source group: `group-010457-26cd1e9a2d6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gdk/gdkkeyuni.c`

**Purpose**
- Implements bidirectional conversion between GDK keyvals and Unicode code points.
- Provides legacy X11 keysym compatibility plus direct Unicode-encoded keyvals.

**Important symbols / configuration**
- `gdk_keysym_to_unicode_tab[]`: static keysym→Unicode mapping table (large, hand-curated/legacy-derived).
- `gdk_unicode_to_keysym_tab[]`: reverse Unicode→keysym mapping table.
- `gdk_keyval_to_unicode(guint keyval)`:
  - Fast path for Latin-1 (`0x20..0x7e`, `0xa0..0xff`).
  - Supports direct UCS encoding via `0x01000000 | ucs24`.
  - Binary-searches `gdk_keysym_to_unicode_tab`; returns `0` if unmapped.
- `gdk_unicode_to_keyval(guint32 wc)`:
  - Latin-1 fast path.
  - Binary-searches `gdk_unicode_to_keysym_tab`.
  - Fallback returns `wc | 0x01000000`.
- `#ifdef GDK_WINDOWING_WIN32` includes Win32 headers, indicating platform-conditional build surface.

**Dependencies**
- Internal headers: `gdkkeys.h`, `gdktypes.h`, `config.h`.
- GLib macro: `G_N_ELEMENTS`.
- No runtime external calls beyond simple table lookup logic.

**Integration role**
- Core text-input/key-event normalization layer in GDK: downstream code can convert platform key symbols to Unicode text and back to keyvals for synthesis/comparison.
- Enables consistent behavior across scripts (Latin, Greek, Cyrillic, Arabic, Hebrew, Thai, Hangul, symbols).

**Risks / maintenance concerns**
- Binary search correctness depends on table sort order:
  - `gdk_keysym_to_unicode_tab` must remain sorted by `keysym`.
  - `gdk_unicode_to_keysym_tab` must remain sorted by `ucs`.
- Reverse table has duplicate Unicode values mapping to different keysyms (e.g., semantic/symbolic aliases); binary search returns one match, not necessarily canonical intent.
- `gdk_keyval_to_unicode` returns `0` for unmapped values; callers must treat `0` as “no character,” not NUL text.
- Fallback `wc | 0x01000000` assumes UCS-24-style encoding convention; unusual/non-scalar Unicode inputs are not validated here.

**Study notes**
- Read this as a “policy + data” module: most behavior is encoded in tables, not control flow.
- For debugging wrong glyph output, first verify which table entry wins (especially where Unicode duplicates exist).
- If adding mappings, validate sort order and round-trip behavior (`keyval->unicode->keyval` may not be identity for aliases).

---

## `sources/desktop/gtk/gdk/gdkmarshalers.list`

**Purpose**
- Declares GLib marshaller signatures used by GDK signals/callbacks.

**Important symbols / configuration**
- Entries:
  - `BOOLEAN:BOXED`
  - `BOOLEAN:OBJECT`
  - `BOOLEAN:POINTER`
  - `VOID:POINTER,POINTER,BOOLEAN,BOOLEAN`
  - `VOID:INT,INT`
- This file is typically input to marshaller code generation during build (e.g., GLib marshaller tooling).

**Dependencies**
- Depends on GLib/GObject marshalling conventions and build tooling that consumes `.list` signatures.
- Indirectly tied to signal definitions that expect these exact ABI/type signatures.

**Integration role**
- Build-time contract between declared signal prototypes and generated marshaller functions.
- Keeps callback dispatch type-safe at runtime (as far as GObject marshalling allows).

**Risks / maintenance concerns**
- Signature drift risk: if signal prototypes change but this list is not updated, runtime warnings/crashes or subtle argument corruption can occur.
- Pointer-based signatures are less type-safe and easier to misuse than boxed/object/int signatures.

**Study notes**
- Treat this file as API plumbing metadata.
- When auditing signal bugs, confirm generated marshaller names/signatures match the signal declarations exactly.

