# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jpeg/gstjpegelements.h

Source group: `group-024946-35cc458219a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jpeg/README`
- **Purpose:** Describes the Smoke codec concept: block-difference motion detection (16x16), changed blocks packed into a JPEG atlas, then applied to previous frame on decode.
- **Important config/behavior:** Quality scales inversely with number of changed blocks to keep bitrate roughly stable under motion.
- **Dependencies:** Assumes fast JPEG decode (historically motivated by Java decoder performance).
- **Integration role:** Conceptual spec for `smokecodec*` + `gstsmoke*` implementation.
- **Risks/study notes:** TODOs explicitly call out missing extensibility, motion vectors, and real bitrate control; treat Smoke as experimental/unfinished.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jpeg/gstjpeg.c`
- **Purpose:** Registers `GstIDCTMethod` enum GType used by JPEG elements.
- **Important symbols:** `gst_idct_method_get_type()`, values `JDCT_ISLOW`, `JDCT_IFAST`, `JDCT_FLOAT`.
- **Dependencies:** `glib-object`, `jpeglib`, GStreamer core types.
- **Integration role:** Shared property type backend for `jpegenc`/`jpegdec` `idct-method`.
- **Risks/study notes:** Small/stable utility; no runtime logic beyond type registration.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jpeg/gstjpeg.h`
- **Purpose:** Public declaration for shared JPEG enum type.
- **Important symbols:** `GST_TYPE_IDCT_METHOD`, `gst_idct_method_get_type()`.
- **Dependencies:** `glib-object.h`.
- **Integration role:** Included by encoder/decoder sources for property typing.
- **Risks/study notes:** Minimal API surface.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jpeg/gstjpegdec.c`
- **Purpose:** `jpegdec` element implementation using `GstVideoDecoder` + libjpeg decompressor.
- **Important symbols/config:**
  - Class hooks: `parse`, `set_format`, `handle_frame`, `decide_allocation`, `sink_event`, lifecycle methods.
  - Parser scans JPEG markers (`SOI/EOI`, entropy segments), supports resync and packetized/non-packetized input.
  - Decode paths: direct raw decode into output planes vs indirect temp-buffer decode for awkward sampling/padding cases.
  - Error handling via libjpeg custom error manager + `setjmp/longjmp`.
  - Runtime options: `idct-method`; deprecated `max-errors` kept but not used internally.
- **Dependencies:** GStreamer video base classes, `GstAdapter`, `GstVideoMeta`/buffer pools, libjpeg.
- **Integration role:** Main JPEG decoder plugin; negotiates output as `I420/RGB/BGR/RGBx/.../GRAY8`, handles interlaced-MJPEG heuristic (two fields in one buffer), allocation/meta negotiation.
- **Risks/study notes:**
  - `JCS_EXTENSIONS` explicitly `#undef`ed, so turbo extended-format fast paths are intentionally disabled.
  - Interlaced detection is heuristic from caps/size mismatch; edge-case misdetection possible.
  - OOM path in `gst_jpeg_dec_ensure_buffers()` overwrites pointers with failed `g_try_realloc` results, risking leaks.
  - Robustness logic is extensive (EOI fixup, Huffman table synthesis), so parser/decoder interaction is a key study area.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jpeg/gstjpegdec.h`
- **Purpose:** Internal struct/type definitions for `jpegdec`.
- **Important symbols/config:** `GstJpegDec`, custom `GstJpegDecErrorMgr` (`jmp_buf`), `GstJpegDecSourceMgr`, parse state fields, temp buffers for indirect decode.
- **Dependencies:** GStreamer video decoder API, adapter, libjpeg, `setjmp`.
- **Integration role:** Bridges GStreamer object model with libjpeg state machine.
- **Risks/study notes:** Contains many mutable fields shared across parse/decode stages; lifecycle/state-reset correctness is critical.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jpeg/gstjpegelements.h`
- **Purpose:** Element registration declarations for plugin init.
- **Important symbols:** `GST_ELEMENT_REGISTER_DECLARE(jpegenc/jpegdec)`; smoke declarations present but disabled via `#if 0`.
- **Dependencies:** GStreamer element registration macros.
- **Integration role:** Header used by `gstjpegplugin.c`.
- **Risks/study notes:** Smoke entries are intentionally dormant.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jpeg/gstjpegenc.c`
- **Purpose:** `jpegenc` element implementation using `GstVideoEncoder` + libjpeg compressor.
- **Important symbols/config:**
  - Properties: `quality`, `idct-method`, `snapshot` (`EOS` after one frame), optional smoothing (compile-disabled).
  - Raw-data encoding path supports many input formats (I420/YV12/YUY2/NV12/RGB/BGR/etc.).
  - `gst_jpegenc_resync()` recomputes sampling factors and line buffers when caps change.
  - Custom destination manager grows output memory dynamically (`ensure_memory()`).
- **Dependencies:** GStreamer video encoder, `GstVideoMeta`, libjpeg.
- **Integration role:** Produces `image/jpeg` with negotiated `sof-marker` and passthrough geometry/framerate.
- **Risks/study notes:**
  - Non-planar formats incur per-line copy overhead.
  - SOF parsing stores `sof_marker = marker & 0x4`; this looks lossy versus full SOF subtype space.
  - Buffer growth is manual; correctness depends on destination callbacks and map/unmap discipline.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jpeg/gstjpegenc.h`
- **Purpose:** Internal struct/type definitions for `jpegenc`.
- **Important symbols/config:** `GstJpegEnc` fields for cached format geometry, sampling factors, line scratch buffers, libjpeg compress/destination managers, output memory map.
- **Dependencies:** GStreamer video encoder API, libjpeg.
- **Integration role:** State container used across setcaps/resync/encode callbacks.
- **Risks/study notes:** Many derived geometry fields (`inc/cwidth/h_samp/v_samp`) must stay consistent with negotiated input caps.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jpeg/gstjpegplugin.c`
- **Purpose:** Plugin entrypoint and element registration.
- **Important symbols:** `plugin_init()`, `GST_PLUGIN_DEFINE(...)`.
- **Dependencies:** GStreamer plugin API, `gstjpegelements.h`.
- **Integration role:** Registers `jpegenc` and `jpegdec`; smoke registration code is compiled out.
- **Risks/study notes:** `ret |= GST_ELEMENT_REGISTER(...)` means init succeeds if any registration succeeds (not strict all-or-nothing).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jpeg/gstsmokedec.c`
- **Purpose:** Legacy `smokedec` GStreamer element (non-`GstVideoDecoder` style) for Smoke format.
- **Important symbols/config:** chain-based decode path, ID/data packet handling, keyframe gating, dynamic caps updates, timestamp reconstruction.
- **Dependencies:** `smokecodec`, old GStreamer buffer/caps APIs, raw I420 output.
- **Integration role:** Decoder wrapper around `smokecodec_decode`.
- **Risks/study notes:** Uses legacy 0.10-era APIs (`GST_BUFFER_DATA/SIZE`, `video/x-raw-yuv`); likely kept for history, not active build path.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jpeg/gstsmokedec.h`
- **Purpose:** Struct/type declarations for legacy `smokedec`.
- **Important symbols:** `GstSmokeDec` with pads, stream state, `SmokeCodecInfo*`, codec controls.
- **Dependencies:** GStreamer core + `smokecodec.h`.
- **Integration role:** Internal state definition for old-style element.
- **Risks/study notes:** Contains fields not strongly validated in chain path; maintain only if Smoke is revived.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jpeg/gstsmokeenc.c`
- **Purpose:** Legacy `smokeenc` element wrapping `smokecodec_encode`.
- **Important symbols/config:** properties `qmin/qmax/threshold/keyframe`, x16 dimension enforcement, header packet emission, per-frame encode flags/keyframe cadence.
- **Dependencies:** `smokecodec`, old GStreamer pad/caps/buffer APIs.
- **Integration role:** Produces `video/x-smoke` from I420 input.
- **Risks/study notes:** Legacy API style and manual caps plumbing; not included in current plugin registration/build path.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jpeg/gstsmokeenc.h`
- **Purpose:** Struct/type declarations for legacy `smokeenc`.
- **Important symbols:** `GstSmokeEnc` holds pads, geometry/fps, codec thresholds/quality bounds, frame counter, header emission flag.
- **Dependencies:** GStreamer core + `smokecodec.h`.
- **Integration role:** State storage for chain-based smoke encoder.
- **Risks/study notes:** Simple container; correctness depends on `setcaps` and resync sequencing.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jpeg/meson.build`
- **Purpose:** Build wiring for `gstjpeg` plugin.
- **Important symbols/config:**
  - Compiled sources: only `gstjpeg.c`, `gstjpegplugin.c`, `gstjpegenc.c`, `gstjpegdec.c`.
  - `smoke*` files are listed in headers/docs but not compiled.
  - Optional `libjpeg` dependency via `get_option('jpeg')` with fallback allowed.
- **Dependencies:** `gst_dep`, `gstbase_dep`, `gstvideo_dep`, `libjpeg`, `libm`.
- **Integration role:** Controls whether JPEG plugin library is built/installed.
- **Risks/study notes:** Smoke code presence in tree does not imply shipped functionality.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jpeg/smokecodec.c`
- **Purpose:** Core Smoke codec implementation (encode/decode + format parsing) using block-delta + JPEG payload.
- **Important symbols/config:**
  - `SmokeCodecInfo` holds stream params, quality/threshold, reference frame, libjpeg compress/decompress state.
  - Encode flow: detect changed 16x16 macroblocks (`abs_diff`), optional keyframe/fullframe, pack blocks into JPEG grid, adaptive quality.
  - Decode flow: parse header/block map, JPEG-decode changed blocks into reference frame, output reconstructed I420.
  - Helper format constants/macros from `smokeformat.h` (`IDX_*`, `OFFS_PICT`).
- **Dependencies:** libjpeg, math (`sqrt/ceil`), libc alloc/memcpy, GStreamer logging macros.
- **Integration role:** Backend library called by `gstsmokeenc`/`gstsmokedec`.
- **Risks/study notes:**
  - Minimal bounds/error hardening; many trust assumptions on packet validity and sizes.
  - Uses realloc on reference frame with limited failure handling.
  - Designed around fixed YUV420 and block geometry; TODO-level features (motion vectors/bitrate control) remain absent.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jpeg/smokecodec.h`
- **Purpose:** Public C API for Smoke codec core.
- **Important symbols:** result codes, flags (`KEYFRAME`, `MOTION_VECTORS`), packet types, encode/decode/config function declarations.
- **Dependencies:** Plain C header with C++ guards.
- **Integration role:** Contract consumed by smoke GStreamer elements.
- **Risks/study notes:** API exposes motion-vector flag but implementation path appears keyframe/block-map focused.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jpeg/smokeformat.h`
- **Purpose:** Wire-format byte layout constants for Smoke packets.
- **Important symbols:** `IDX_TYPE`, `IDX_WIDTH/HEIGHT`, `IDX_FPS_NUM/DENOM`, `IDX_FLAGS`, `IDX_NUM_BLOCKS`, `IDX_SIZE`, `IDX_BLOCKS`, `OFFS_PICT`.
- **Dependencies:** None beyond C preprocessor.
- **Integration role:** Shared by `smokecodec.c` encode/decode for header serialization/parsing.
- **Risks/study notes:** Central correctness point for protocol compatibility; offsets are tightly coupled to manual read/write macros.

