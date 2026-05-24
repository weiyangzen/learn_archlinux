## CHUNK Notes: `sources/multimedia/gstreamer/girs/GstPbutils-1.0.gir` (bytes 262144-355377)

### Purpose
This chunk captures GI metadata for `gst-pbutils` APIs, mainly:
- codec utility helpers (Opus/VP9/VPX),
- encoding profile/target documentation and listing APIs,
- missing-plugin message + plugin-install workflow,
- user-facing media/element description helpers,
- pbutils initialization and plugins-base version queries.

It is interface/introspection data (signatures, ownership, docs), not implementation logic.

### Important symbols and configuration surfaces
- Codec parsing/config:
  - `gst_codec_utils_opus_parse_header[_ext]`
  - `gst_codec_utils_vp9_*` level helpers
  - `gst_codec_utils_vpx_caps_get_config`, `...set_format_fields`, `...create_vpcc_from_caps`
- Encoding discovery/profile APIs:
  - `gst_encoding_list_all_targets`, `gst_encoding_list_available_categories`
  - ref/unref macros for encoding/discoverer types
  - doc sections define encoding-profile serialization grammar (`:` segments, `|` properties, `restriction->format`)
- Plugin install/missing-plugin flow:
  - `gst_install_plugins_async/sync`, `...supported`, `...installation_in_progress`
  - `gst_missing_*_message_new`, `gst_missing_*_installer_detail_new`
  - `gst_missing_plugin_message_get_description`, `...get_installer_detail`, stream-id getters/setters
- Description helpers:
  - `gst_pb_utils_get_*_description`, `...add_codec_description_to_tag_list`, `...get_file_extension_from_caps`
- Library/version:
  - `gst_pb_utils_init`
  - `gst_plugins_base_version`, `gst_plugins_base_version_string`
- Runtime/env knobs documented:
  - encoding target search paths (`$GST_DATADIR/...`, `$HOME/...`)
  - `GST_ENCODING_TARGET_PATH`
  - plugin installer override `GST_INSTALL_PLUGINS_HELPER`

### Dependencies and contracts
- Heavy use of GStreamer core types: `GstCaps`, `GstBuffer`, `GstMessage`, `GstElement`, `GstTagList`.
- GLib conventions: `GList`, `gchar*`, `gboolean`, refcount macros, ownership transfer annotations.
- Async install path explicitly depends on a running GLib/Gtk main loop (`g_main_context_iteration()` fallback noted).
- Many functions require **fixed caps** semantics (not arbitrary/range caps).

### Integration role
This GIR section is the binding-facing contract for pbutils:
- enables language bindings to correctly marshal ownership/nullability/out-params,
- exposes app-level UX/error plumbing for missing codecs/elements,
- bridges caps metadata to human-readable strings and installable plugin detail strings,
- supports encoding preset/target ecosystem via serialized `.gep` targets.

### Risks / sharp edges
- Ownership/nullable annotations are critical; binding mistakes can leak/free incorrectly.
- `install_plugins_sync` is documented as niche; misuse can block UI/event loops.
- Missing-plugin “detail strings” are opaque protocol payloads; applications should not reinterpret format ad hoc.
- Several APIs assume valid fixed caps and specific media types (`video/x-vp8|vp9`, Opus headers); weak validation at caller side can produce false negatives.
- VP8 constraints in `...vpx_caps_set_format_fields` (profile 0 / 8-bit / subsampling 1 only) can surprise generic VPX paths.

### Study notes
- Treat this file as API map; verify behavior in referenced C sources:
  - `gst-libs/gst/pbutils/codec-utils.c`
  - `install-plugins.c`
  - `missing-plugins.c`
  - `descriptions.c`
  - `encoding-profile.c`, `encoding-target.c`
- For binding work, prioritize testing:
  - out-parameter handling for optional pointers,
  - async callback lifetime/closure handling,
  - string ownership (`g_free`) and `GList` cleanup paths.
