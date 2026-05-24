# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/dash_mpd.c

Source group: `group-025059-8b4e97fa9f13`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/dash_mpd.c`

### Purpose
Comprehensive unit/integration test suite for DASH MPD parsing and `GstMPDClient2` behavior in `dashdemux2`.  
It validates:
- XML parsing into MPD node structures
- attribute/default handling
- inheritance across `MPD -> Period -> AdaptationSet -> Representation`
- stream setup/selection and fragment/header generation
- many negative/error cases

### Important Symbols / Configuration
- Directly includes implementation `.c` files from `ext/adaptivedemux2/dash/*` (white-box testing of internals).
- `downloadhelper_*` stubs (`g_assert_not_reached`) satisfy linker symbols without real network fetch.
- `duration_to_ms()` / `duration_to_clocktime()` helpers intentionally mirror parser duration conversion (year=365d, month=30d).
- `setup_streaming_simple` macro wraps `gst_mpd_client2_setup_streaming(..., 0,0,0,0,1)`.
- Test suite organization:
  - `tc_simpleMPD`: element/attribute parsing + inheritance + utility semantics
  - `tc_complexMPD`: runtime MPD client operations (period/adaptation/fragment/baseURL handling)
  - `tc_negativeTests`: malformed/invalid inputs and duration errors
  - `tc_stringTests`: URL/whitespace validators
  - `tc_duration`: duration parser edge and max segment duration logic
- Entry point: `GST_CHECK_MAIN(dash)` via `dash_suite()`.

### Dependencies
- GStreamer check framework (`gst/check/gstcheck.h`, `GST_START_TEST`, assert helpers).
- Internal DASH parser/client/node code from `adaptivedemux2`.
- GLib/GObject structures (`GList`, `GQueue`, `GDateTime`, string helpers).
- Implicit libxml behavior (notably `ContentProtection` XML serialization checks).

### Integration Role
This is the regression safety net for DASH parser/client behavior consumed by `dashdemux2`.  
It confirms end-to-end internal flow: parse MPD -> setup media presentation -> activate streams -> compute URLs/ranges/timestamps -> segment iteration/seeking.

### Risks / Fragility
- White-box `.c` inclusion tightly couples tests to internal implementation details and struct layouts.
- Duration expectations rely on simplified conversion rules; spec/implementation changes can cascade failures.
- Network/download code paths are not exercised (stubbed out).
- Some assertions depend on ordering in lists and inheritance precedence; refactors may change order semantics.
- XML text-format differences are partially mitigated (`strstr` checks), but still sensitive around serialized `ContentProtection` payloads.

### Study Notes
- If changing MPD parsing/inheritance/timing logic, this file is the authoritative expected-behavior map.
- High-value areas to inspect first: `SegmentTemplate` PTO handling, BaseURL resolution rules, period duration inference, negative-duration rejection, and segment timeline vs URL matching constraints.
- For debugging regressions, map failing test name to the corresponding API family (`gst_mpd_client2_parse`, `*_setup_media_presentation`, `*_get_next_fragment`, `*_get_baseURL`, etc.).

