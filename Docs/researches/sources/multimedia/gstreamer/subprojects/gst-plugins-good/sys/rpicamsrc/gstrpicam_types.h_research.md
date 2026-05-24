# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/rpicamsrc/gstrpicam_types.h

Source group: `group-025045-639e8fbc06d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/rpicamsrc/RaspiCLI.c`
- **Purpose:** Tiny utility layer for command parsing and string↔enum mapping used by the Raspberry Pi camera helper code.
- **Important symbols/config:** `raspicli_get_command_id`, `raspicli_display_help`, `raspicli_map_xref`, `raspicli_unmap_xref`; relies on `COMMAND_LIST` and `XREF_T`.
- **Dependencies:** C stdlib/string APIs, `vcos_assert`, case-insensitive compare (`strcasecmp`).
- **Integration role:** Shared helper for older CLI-style option parsing and enum label mapping in capture/control modules.
- **Risks:** No bounds/format validation beyond string match; linear scans only; assumes valid map tables and mutable `char *` definitions from header.
- **Study notes:** Treat as legacy glue; most value is understanding `XREF_T` lookup pattern reused elsewhere.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/rpicamsrc/RaspiCLI.h`
- **Purpose:** Declares command-table and cross-reference-table types plus helper APIs.
- **Important symbols/config:** `COMMAND_LIST`, `XREF_T`, parser/mapping function prototypes.
- **Dependencies:** None directly beyond consumers including MMAL/Vcos headers.
- **Integration role:** Contract between command parsing code and camera/preview modules.
- **Risks:** Uses non-const `char *` fields for string literals; modern code would prefer `const char *`.
- **Study notes:** Central type definitions for legacy command-line handling.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/rpicamsrc/RaspiCamControl.c`
- **Purpose:** Camera parameter control wrapper around MMAL (defaults, apply-all, per-setting setters, annotation, stereo mode, camera capability checks).
- **Important symbols/config:** `RASPICAM_CAMERA_PARAMETERS`; `raspicamcontrol_set_defaults`; `raspicamcontrol_set_all_parameters`; many `raspicamcontrol_set_*`; `mmal_status_to_int`; `raspicamcontrol_check_configuration`.
- **Dependencies:** MMAL parameter APIs, VCOS logging/assert, VCHI gencmd (`get_mem gpu`, `get_camera`), time APIs for annotation date/time text.
- **Integration role:** Core parameter translation layer used by `RaspiCapture` (GStreamer path) and legacy still tools.
- **Risks:** Large blocks of command parsing/demo logic are `#if 0` (dead/stubbed); header still exposes some disabled functions. Some setters return raw MMAL status or ignore some call failures (`set_rotation`, `set_flips`, `set_ROI`), so error semantics are inconsistent. ROI/value validation is minimal.
- **Study notes:** Focus on active (non-`#if 0`) functions only; this file is partly inherited from `raspicam` utilities and partially pruned.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/rpicamsrc/RaspiCamControl.h`
- **Purpose:** Public interface and parameter struct for camera controls.
- **Important symbols/config:** Annotation bitmask flags (`ANNOTATE_*`), `MMAL_PARAM_COLOURFX_T`, `PARAM_FLOAT_RECT_T`, main `RASPICAM_CAMERA_PARAMETERS` struct, setter/getter prototypes.
- **Dependencies:** MMAL enums/types expected to be visible before inclusion in many translation units.
- **Integration role:** Shared API surface for capture/preview/still modules and type mapping header.
- **Risks:** Declares functions that are compiled out in `.c` (`parse_cmdline`, `display_help`, many getters), signaling API drift/legacy leftovers.
- **Study notes:** Good reference for camera property model and expected ranges/default meanings.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/rpicamsrc/RaspiCapture.c`
- **Purpose:** Main runtime for `rpicamsrc` capture pipeline: create MMAL camera/encoder/preview, connect ports, queue encoded buffers, convert to `GstBuffer`, support dynamic reconfiguration.
- **Important symbols/config:** `RASPIVID_STATE`, `RASPIVID_CONFIG`, `raspicapture_default_config`, `raspi_capture_setup/start/stop/free`, `raspi_capture_fill_buffer`, `raspi_capture_update_config`, `create_camera_component`, `create_encoder_component`.
- **Dependencies:** GStreamer buffer/clock APIs, MMAL components/ports/connections/queues, VCOS timing/logging, `RaspiCamControl`, `RaspiPreview`, `RaspiCLI` mapping helpers.
- **Integration role:** Bridge between Raspberry Pi MMAL capture stack and GStreamer source element behavior.
- **Risks:** Significant legacy CLI code is disabled via `#if 0`. `raspi_capture_request_i_frame` logic appears inverted (`if (state->encoder_component) return TRUE;` then dereferences component), likely bug/bit-rot path. Some MMAL parameter-set return codes are not checked consistently.
- **Study notes:** Critical execution path is callback + queue + `raspi_capture_fill_buffer`; that path determines latency, timestamps, and frame boundary behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/rpicamsrc/RaspiCapture.h`
- **Purpose:** Public config/state API for capture runtime used by GStreamer element code.
- **Important symbols/config:** `RpiPropChangeFlags`, `RASPIVID_CONFIG` (encoding, bitrate/fps, preview and camera sub-configs, change flags), lifecycle and buffer-pull function prototypes.
- **Dependencies:** GLib/GStreamer types, MMAL headers, `RaspiCamControl.h`, `RaspiPreview.h`.
- **Integration role:** Defines dynamic property update model for element property changes (`change_flags` granularity).
- **Risks:** Macro remapping of `fprintf`/`vcos_log_*` to GST logging can hide original behavior assumptions in reused code.
- **Study notes:** Start from `RASPIVID_CONFIG` to understand what the element can configure at runtime.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/rpicamsrc/RaspiPreview.c`
- **Purpose:** Preview/null-sink component management and display-region updates.
- **Important symbols/config:** `raspipreview_create`, `raspipreview_update_config`, `raspipreview_set_defaults`, `raspipreview_dump_parameters`.
- **Dependencies:** MMAL renderer/null sink, display-region parameter (`MMAL_PARAMETER_DISPLAYREGION`), VCOS logging.
- **Integration role:** Optional camera preview path used by capture runtime; when preview disabled it still consumes frames through `vc.null_sink`.
- **Risks:** CLI parsing/help code for preview options is disabled (`#if 0`) but still declared in header.
- **Study notes:** Runtime update path is small and isolated; safe entry point for preview-related dynamic changes.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/rpicamsrc/RaspiPreview.h`
- **Purpose:** Preview state/config structs and preview API declarations.
- **Important symbols/config:** `PREVIEW_LAYER`, preview fps constants, `RASPIPREVIEW_STATE`, `RASPIPREVIEW_PARAMETERS`, create/update/destroy/default APIs.
- **Dependencies:** MMAL component and rectangle types.
- **Integration role:** Used by capture runtime and legacy still tools for preview behavior.
- **Risks:** Declares `raspipreview_parse_cmdline`/`raspipreview_display_help` while implementation is currently under `#if 0`.
- **Study notes:** Keep distinction clear: `RASPIPREVIEW_STATE` owns component pointer; `RASPIPREVIEW_PARAMETERS` is pure config.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/rpicamsrc/RaspiStill.c`
- **Purpose:** Legacy standalone still-capture CLI app with JPEG/other image encoding, EXIF tagging, timelapse, preview.
- **Important symbols/config:** `RASPISTILL_STATE`, command table (`cmdline_commands`), `create_camera_component`, `create_encoder_component`, EXIF helpers (`add_exif_tag(s)`), capture loop in `main`.
- **Dependencies:** MMAL camera/image encoder/connection APIs, VCOS semaphore, `RaspiCamControl`, `RaspiPreview`, CLI helpers.
- **Integration role:** Historical/utility code derived from `raspistill`; not central to `rpicamsrc` plugin runtime.
- **Risks:** Strong signs of API drift/bit-rot against current preview API (`raspipreview_create/destroy` usage and struct field expectations mismatch), plus fragile string handling (`strncpy` without explicit null termination in places).
- **Study notes:** Useful for understanding original MMAL still workflow and EXIF handling, but treat as potentially non-built or stale in this tree.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/rpicamsrc/RaspiStillYUV.c`
- **Purpose:** Legacy standalone CLI to dump raw still frames (YUV or RGB) from camera still port.
- **Important symbols/config:** `RASPISTILLYUV_STATE`, `camera_buffer_callback`, `create_camera_component`, timelapse loop in `main`.
- **Dependencies:** MMAL camera + preview connection, VCOS semaphore, `RaspiCamControl`, `RaspiPreview`, CLI helper.
- **Integration role:** Reference/raw-capture utility, not core GStreamer plugin path.
- **Risks:** Similar API-drift signs as `RaspiStill.c` (preview API usage mismatch); potential file-handle/shadowing confusion in `main`; manual memory/string handling is brittle.
- **Study notes:** Good for direct still-port buffer flow patterns (no encoder), but reliability in current build context is uncertain.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/rpicamsrc/gstrpicam_types.h`
- **Purpose:** Defines GStreamer-facing enums mapped directly to MMAL constants for element properties.
- **Important symbols/config:** Exposure/AWB/imagefx/flicker/DRC/annotation/intra-refresh enums (`GstRpiCamSrc*`).
- **Dependencies:** MMAL camera/util headers plus annotation bit flags from `RaspiCamControl.h`.
- **Integration role:** Property type bridge so GObject enums match MMAL numeric values without translation overhead.
- **Risks:** Typo in enum member name `BACKLIST` (maps to `BACKLIT`) may confuse API consumers/documentation; tight coupling to MMAL constants makes ABI sensitive to MMAL header changes.
- **Study notes:** This is the authoritative property-value mapping layer for the plugin side.

