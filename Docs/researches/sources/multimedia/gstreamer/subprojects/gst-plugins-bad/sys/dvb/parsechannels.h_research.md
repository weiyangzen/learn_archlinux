# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/parsechannels.h

Source group: `group-024563-c790b8bad231`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/parsechannels.c`

### Purpose
Parses DVB channel configuration files and applies parsed tuning/program properties onto a `GstElement` (`dvbbasebin`) via `g_object_set`. Supports two config styles:
- libdvbv5-style INI groups (`[channel]` + key/value)
- legacy ZAP colon-delimited lines

### Important symbols and configuration
- `GstDvbChannelConfFormat`:
  - `CHANNEL_CONF_FORMAT_DVBV5`, `CHANNEL_CONF_FORMAT_ZAP`, `..._NONE`
- Entry point: `set_properties_for_channel(GstElement*, const gchar *channel_name, GError**)`
  - Config path from env var `GST_DVB_CHANNELS_CONF`
  - Fallback path: `${XDG_CONFIG_HOME}/gstreamer-<API>/dvb-channels.conf`
- Format detection: `detect_file_format()` (heuristic line scan)
- DVBv5 mapping table: `dvbv5_prop_map[]`
  - Maps conf keys (e.g. `FREQUENCY`, `DELIVERY_SYSTEM`) to element properties (e.g. `frequency`, `delsys`)
  - Uses typed setters (`gst_dvb_base_bin_conf_set_*`) for conversion/enum mapping
- ZAP parsing:
  - `parse_channels_conf_from_zap_file()` parses lines into hash tables keyed by channel name
  - Infers delivery type by field count (13 terrestrial, 9 cable, 8 satellite, 6 ATSC)
  - `parse_and_configure_from_zap_conf_file()` translates string tokens to numeric property values

### Dependencies
- GLib/GObject: `GKeyFile`, `GHashTable`, `g_file_get_contents`, `g_object_set`, error APIs
- GStreamer core/logging/resource errors: `GST_*_OBJECT`, `GST_RESOURCE_ERROR`
- Linux DVB frontend constants: `linux/dvb/frontend.h` (`SYS_DVBS`, `SYS_ATSC`, etc.)
- i18n: `glib/gi18n-lib.h` for localized error messages (`_()`)

### Integration role
Acts as the configuration bridge between user/system channel files and runtime DVB element tuning parameters. It is effectively an adapter layer that normalizes heterogeneous config formats into the property model expected by `dvbbasebin`/`dvbsrc`.

### Risks / edge cases
- Potential null-deref bug path:
  - `gst_dvb_base_bin_conf_set_property_from_string_array()` calls `gst_dvb_base_bin_find_string_in_array(strings, str)` without checking if `str` is `NULL`.
- Heuristic format detection is weak:
  - Any line with `:` is treated as ZAP; any bracketed line as DVBv5.
- ZAP delivery-system inference by field count is explicitly acknowledged as fragile.
- Enum/value mapping is hard-coded numeric indices; drift risk if property enum ordering changes.
- Repeated parsing on each call; TODO notes acknowledge missing cache + file-change detection.
- Possible encoding uncertainty for `channel_name` (FIXME comments mention ASCII/UTF-8 ambiguity).
- Custom cleanup (`destroy_channels_hash`) relies on manual nested-table destruction rather than `g_hash_table_new_full` for outer map values.

### Study notes
- Focus first on `set_properties_for_channel` call flow and error propagation.
- Compare `dvbv5_prop_map` keys against real libdvbv5 outputs to validate coverage.
- Audit setter functions for null safety and enum compatibility with current element property specs.
- If extending formats, prefer centralized token->enum conversion helpers (current logic is duplicated across terrestrial/cable/ATSC branches).

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/parsechannels.h`

### Purpose
Public declaration for the channel-config application API used by DVB components.

### Important symbols
- `gboolean set_properties_for_channel(GstElement *dvbbasebin, const gchar *channel_name, GError **error);`

### Dependencies
- Relies on GLib/GStreamer types (`gboolean`, `GstElement`, `gchar`, `GError`) being visible from including compilation unit headers.

### Integration role
Defines the single external contract of this parser module: resolve channel name from config and mutate `dvbbasebin` properties accordingly.

### Risks / notes
- Minimal interface: no explicit format/control options exposed (format selection/path policy is internal to `.c`).
- Caller must supply a valid mutable `GstElement` with expected DVB properties; mismatch is a runtime concern handled indirectly by `g_object_set`.

