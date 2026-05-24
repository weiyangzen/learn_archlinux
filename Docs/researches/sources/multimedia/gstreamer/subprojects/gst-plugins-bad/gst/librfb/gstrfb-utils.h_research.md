# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/librfb/gstrfb-utils.h

Source group: `group-024467-de8931731b02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/librfb/d3des.c`
- **Purpose:** Embedded DES implementation (single-key DES only) used for VNC challenge-response authentication in the RFB decoder.
- **Important symbols/config:**
  - `deskey()`, `des()`, `usekey()`, `cpkey()` are the external API used by callers.
  - `DE1`/`EN0` mode handling is via key schedule direction in `deskey`.
  - Static DES tables: `pc1`, `pc2`, `totrot`, `SP1..SP8`, plus bit masks.
  - Local helpers: `scrunch/unscrun` (byte↔word packing), `desfunc` (core Feistel rounds), `cookey` (schedule transform).
- **Dependencies:** `d3des.h`, optional `config.h`, `stdint.h`; otherwise self-contained C.
- **Integration role:** Called from `rfbdecoder.c` when security type is VNC auth to encrypt two 8-byte halves of the 16-byte challenge.
- **Risks:**
  - DES is cryptographically weak; acceptable here only because RFB/VNC auth protocol requires it.
  - Uses `unsigned long` for 32-bit logic; masking is present, but portability assumptions remain.
  - Easy-to-break low-level bit logic if refactored without vector tests.
- **Study notes:** Focus on key schedule path (`deskey -> cookey -> usekey`) and block path (`des -> desfunc`). Historical comment explains modified key-bit handling for VNC compatibility.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/librfb/d3des.h`
- **Purpose:** Public header for DES context and API consumed by the RFB decoder.
- **Important symbols/config:**
  - `DESContext { unsigned long KnL[32]; }`
  - Mode constants: `EN0` (encrypt), `DE1` (decrypt).
  - API: `deskey`, `usekey`, `cpkey`, `des`.
- **Dependencies:** None beyond standard C includes by consumers.
- **Integration role:** Shared contract between `d3des.c` and `rfbdecoder.c`.
- **Risks:** `deskey` declaration uses `int` while implementation uses `int32_t`; practically compatible but type drift is technical debt.
- **Study notes:** Minimal API surface; no multi-key 3DES support here by design.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/librfb/gstrfb-utils.c`
- **Purpose:** Helper to map URI query parameters into `GObject` properties.
- **Important symbols/config:**
  - `gst_rfb_utils_set_properties_from_uri_query()`
  - Internal callback `gst_rfb_utils_uri_query_foreach()` validates non-NULL key/value then calls `gst_util_set_object_arg`.
- **Dependencies:** GStreamer core (`GstUri`, logging, object arg setter), GLib hash table.
- **Integration role:** Used by `gstrfbsrc.c` after URI parsing, enabling `rfb://...?...` property overrides.
- **Risks:**
  - Query keys are applied dynamically; unknown or malformed values depend on property parser behavior.
  - No allowlist in this helper; relies on object property system for safety.
- **Study notes:** Small but central to URI-driven configuration behavior added around issue #226.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/librfb/gstrfb-utils.h`
- **Purpose:** Declaration header for URI-query property helper.
- **Important symbols/config:** `gst_rfb_utils_set_properties_from_uri_query(GObject*, const GstUri*)`.
- **Dependencies:** `<gst/gst.h>`.
- **Integration role:** Included by `gstrfbsrc.c`.
- **Risks:** None significant; single-function header.
- **Study notes:** Keep in sync with utils implementation if signature changes.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/librfb/gstrfbsrc.c`
- **Purpose:** GStreamer `GstPushSrc` element (`rfbsrc`) that connects to a VNC/RFB server and outputs raw video frames.
- **Important symbols/config:**
  - GObject properties: `uri`, `host`, `port`, `version`, `password`, crop (`offset-x/y`, `width/height`), `incremental`, `use-copyrect`, `shared`, `view-only`.
  - Lifecycle and data path: `gst_rfb_src_negotiate`, `gst_rfb_src_fill`, `gst_rfb_src_stop`, `gst_rfb_src_unlock`.
  - URI handler interface: supports `rfb://`, parses host/port/userinfo/query.
  - Navigation event bridge: sends mouse/keyboard events back to VNC server (`view-only` gate).
- **Dependencies:** GStreamer base/video/navigation APIs, GLib/GObject, optional X11 for key symbol translation, internal `rfbdecoder`, URI utils.
- **Integration role:** Plugin-facing element glue over `RfbDecoder`; handles caps negotiation, buffer pool allocation, timestamps, and user interaction forwarding.
- **Risks:**
  - `version` parser accepts only first digit before/after dot (`g_ascii_digit_value` on one char), so multi-digit protocol components are mishandled.
  - `gst_rfb_src_event` always returns `TRUE`; non-handled events are swallowed rather than delegated.
  - URI query can mutate many properties at once; ordering/validation interactions can be subtle.
  - Timestamp uses element clock minus base_time; behavior depends on live-clock availability.
- **Study notes:** Start from `gst_rfb_src_negotiate()` to understand setup, then `gst_rfb_src_fill()` loop for frame acquisition semantics.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/librfb/gstrfbsrc.h`
- **Purpose:** Type and struct declaration for `GstRfbSrc`.
- **Important symbols/config:**
  - GObject macros for type checking/casting.
  - `struct _GstRfbSrc` fields: URI/host/port, `RfbDecoder*`, flags (`incremental_update`, `view_only`), input `button_mask`, protocol version parts.
  - Registration declaration: `GST_ELEMENT_REGISTER_DECLARE(rfbsrc)`.
- **Dependencies:** GStreamer base/video headers and `rfbdecoder.h`.
- **Integration role:** Shared internal interface for source implementation and plugin registration.
- **Risks:** Public struct layout means field changes can impact internal ABI expectations within plugin code.
- **Study notes:** Field ownership/lifecycle pairs with `gst_rfb_src_init/finalize/stop`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/librfb/meson.build`
- **Purpose:** Build definition for the `gstrfbsrc` plugin library.
- **Important symbols/config:**
  - Source set includes `gstrfbsrc.c`, `gstrfb-utils.c`, `rfbdecoder.c`, `d3des.c`.
  - Conditional build via `get_option('librfb').disabled()`.
  - Dependencies: `gstbase_dep`, `gstvideo_dep`, `gio_dep`, `x11_dep`.
  - Installs shared library to `plugins_install_dir`.
- **Dependencies:** Meson project-level vars (`gst_plugins_bad_args`, include dirs, dep objects).
- **Integration role:** Wires librfb sources into gst-plugins-bad plugin build and docs source mapping.
- **Risks:** Hard dependency on `x11_dep` in build definition may constrain builds where X11 is unavailable unless project-level dep is optional/empty.
- **Study notes:** Check parent Meson config to see whether `x11_dep` is conditional or always required.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/librfb/rfbdecoder.c`
- **Purpose:** Stateful RFB/VNC protocol client and framebuffer decoder used by `rfbsrc`.
- **Important symbols/config:**
  - State machine via `decoder->state` and many `rfb_decoder_state_*` functions (protocol version, security, init, normal message loop, framebuffer update handlers).
  - Network I/O helpers: `rfb_decoder_read`, `rfb_decoder_send` with `GCancellable` and write mutex.
  - Security handling: supports `SECURITY_NONE` and `SECURITY_VNC`; VNC auth uses DES (`d3des`).
  - Encoding support: RAW, COPYRECT, RRE, CoRRE, HEXTILE; set via `rfb_decoder_state_set_encodings`.
  - Client event emitters: framebuffer update request, key event, pointer event.
- **Dependencies:** GLib/GIO networking/cancellable, GStreamer byte-order/logging/error domains, `d3des`.
- **Integration role:** Core protocol/decoder engine behind `GstRfbSrc`; owns connection, handshake, decoding into `decoder->frame`.
- **Risks:**
  - Rectangle bounds check `((w * h) + (x * y)) > (width * height)` is not a robust geometry validator; can miss invalid coordinates/sizes.
  - `rfb_decoder_fill_rectangle` writes `guint32` pixels regardless of `bytespp`; incorrect for non-32bpp formats.
  - `decoder->name` is duplicated on each server init but not freed in `rfb_decoder_free` (leak).
  - `rfb_decoder_read` returns `FALSE` in a `guint8 *` function when no connection (`NULL` intended); works as null but semantically sloppy.
  - Security negotiation prefers first supported method, no stronger-method preference logic.
- **Study notes:** Best reading order is handshake path first, then normal-state message dispatch, then per-encoding routines. Validate assumptions against RFB 3.3/3.7/3.8 behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/librfb/rfbdecoder.h`
- **Purpose:** Public/internal decoder interface and protocol constants.
- **Important symbols/config:**
  - Security and encoding constants (`SECURITY_*`, `ENCODING_TYPE_*`, `SUBENCODING_*`).
  - Version helper macros (`IS_VERSION_3_3`, `_3_7`, `_3_8`).
  - `RfbDecoder` struct with connection state, framebuffer metadata, crop settings, protocol params, mutex.
  - API: constructor/destructor, connect/disconnect, iterate, update request, key/pointer event senders.
- **Dependencies:** `gio/gio.h`, `glib.h`.
- **Integration role:** Contract used by `gstrfbsrc.c`; encapsulates protocol state machine and decoded frame buffers.
- **Risks:**
  - Large exposed struct increases coupling; invariants are not strongly encapsulated.
  - Comment typo (`Seriliaze`) hints low doc polish; verify behavior in code rather than comments.
- **Study notes:** Track which fields are “settable properties” vs runtime-derived; this distinction drives correct caller behavior.

