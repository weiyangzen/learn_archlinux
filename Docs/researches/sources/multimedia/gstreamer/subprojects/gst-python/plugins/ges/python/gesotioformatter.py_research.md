# Research: sources/multimedia/gstreamer/subprojects/gst-python/plugins/ges/python/gesotioformatter.py

Source group: `group-025137-64aaadf3b223`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-python/plugins/ges/python/gesotioformatter.py`

**Purpose**
- Implements a custom `GES.Formatter` (`GESOtioFormatter`) that bridges GES timelines and OpenTimelineIO (OTIO) formats.
- Converts via intermediate `.xges` files: GES ⇄ xges ⇄ OTIO adapter-selected format.

**Important symbols / configuration**
- `GESOtioFormatter.do_save_to_uri(timeline, uri, overwrite)`: saves GES timeline to temp `.xges`, reads with OTIO `xges` adapter, writes using adapter inferred from target file path.
- `GESOtioFormatter.do_can_load_uri(uri)`: accepts only valid `file://` URIs, rejects `.xges` directly, checks OTIO adapter availability by file extension/path.
- `GESOtioFormatter.do_load_from_uri(timeline, uri)`: reads source via OTIO adapter, writes temp `.xges`, then loads through extracted default GES formatter.
- `otio.media_linker.MediaLinkingPolicy.ForceDefaultLinker`: explicitly used in both read paths.
- Formatter registration:
  - `GObject.type_register(GESOtioFormatter)`
  - `GES.FormatterClass.register_metas(...)` with name `otioformatter`, rank `Gst.Rank.SECONDARY`.
- Extension/MIME mapping logic:
  - Seeds known mappings for `otio`, `xml`, `fcpxml`.
  - Extends supported extensions from `otio.plugins.ActiveManifest().adapters` excluding `xges`.

**Dependencies**
- GI stack: `GObject`, `Gst`, `GES`, `GLib` (with `gi.require_version` for GES/Gst 1.0).
- `opentimelineio` Python package and active plugin manifest.
- `tempfile` for conversion staging.
- Requires `Gst.init(None)` and availability of OTIO `xges` adapter (`otio.adapters.from_name('xges')`).

**Integration role**
- Acts as plugin-side interoperability layer inside gst-python GES plugins.
- Lets GES projects import/export timelines through OTIO-supported formats without native per-format GES formatters.
- Uses default GES formatter for final `.xges` ingest, avoiding custom deep parse logic.

**Risks / edge cases**
- URI support limited to `file://`; other protocols hard-fail.
- Heavy temp-file conversion on every load/save may impact performance and I/O reliability.
- `assert(in_adapter)` in `do_load_from_uri` can crash if contract with `do_can_load_uri` is bypassed.
- Broad exception swallowing in probe paths may hide root causes (`do_can_load_uri` logs info, returns `False`).
- Registration MIME map is partially hardcoded and may drift from OTIO adapter capabilities.
- Import-time failure handling is split: missing deps mostly silenced/warned, which can make plugin absence non-obvious.

**Study notes**
- Trace how GES discovers Python formatters and consumes `register_metas` fields (extensions vs MIME behavior).
- Verify OTIO adapter discovery behavior for ambiguous/multi-suffix formats.
- Check whether temp `.xges` conversion can be replaced by in-memory transfer in current GES/OTIO APIs.
- Confirm runtime logging visibility for the warning paths in host applications.

