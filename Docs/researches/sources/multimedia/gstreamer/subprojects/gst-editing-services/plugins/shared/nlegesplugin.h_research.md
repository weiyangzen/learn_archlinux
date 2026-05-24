# Research: sources/multimedia/gstreamer/subprojects/gst-editing-services/plugins/shared/nlegesplugin.h

Source group: `group-023988-9f17edf0e9f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/plugins/shared/nlegesplugin.h`

**Purpose**  
Shared plugin-facing header for GES/NLE that defines a custom query payload used to discover or pass a parent NLE object (`GstElement *`) across components.

**Important symbols / configuration**  
- `NLE_QUERY_PARENT_NLE_OBJECT`: string identifier (`"nle-query-parent-nle-object"`), likely used as a query/event/meta key.
- `NleQueryParentNleObject`: struct with:
  - `GMutex lock`
  - `GstElement *nle_object`
- `NLE_TYPE_QUERY_PARENT_NLE_OBJECT`: type macro mapping to `nle_query_parent_nle_object_get_type()`.
- `nle_query_parent_nle_object_get_type(void)`: exposes a `GType` for this struct/payload.
- `nle_query_parent_nle_object_release(NleQueryParentNleObject *query)`: explicit cleanup/release API.

**Dependencies**  
- Direct include: `<gst/gst.h>` (brings GStreamer/GLib types like `GType`, `GMutex`, `GstElement`).
- Implicit reliance on GLib type system registration and thread primitives.

**Integration role**  
Acts as a shared contract between GES and NLE plugin code so both sides agree on:
- the query name/key,
- payload layout,
- runtime type registration,
- lifecycle release function.

**Risks / sharp edges**  
- Concurrency correctness depends on callers honoring `lock` discipline around `nle_object`.
- Ownership semantics of `nle_object` are not documented in this header; misuse can cause refcount leaks or use-after-free.
- Requires consistent use of `nle_query_parent_nle_object_release()` to avoid mutex/resource leaks.

**Study notes**  
- Follow-up source lookup should confirm:
  - where `nle_query_parent_nle_object_get_type()` is implemented and how boxed/value handling is done,
  - exact ownership/refcount expectations for `nle_object`,
  - when this query key is emitted/handled in plugin flow.

