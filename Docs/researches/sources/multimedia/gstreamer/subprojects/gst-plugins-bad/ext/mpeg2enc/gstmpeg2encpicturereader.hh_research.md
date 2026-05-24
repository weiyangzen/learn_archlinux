# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mpeg2enc/gstmpeg2encpicturereader.hh

Source group: `group-024287-0a89a8653d78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mpeg2enc/gstmpeg2enc.cc`
- **Purpose:** Main GStreamer element implementation (`mpeg2enc`) wrapping mjpegtools MPEG-1/2 encoding behind `GstVideoEncoder`.
- **Important symbols/config:**  
  - Type/registration: `G_DEFINE_TYPE_WITH_CODE`, `GST_ELEMENT_REGISTER_DEFINE_CUSTOM`, `GST_PLUGIN_DEFINE`.  
  - Pads/caps: sink accepts `video/x-raw, format=I420`; src emits `video/mpeg` ES (`systemstream=false`, `mpegversion` 1/2).  
  - Lifecycle: `start`, `stop`, `set_format`, `finish`, `sink_event`, `handle_frame`, task loop `gst_mpeg2enc_loop`.  
  - Thread sync state: `tlock`, `cond`, `pending_frame`, `eos`, `srcresult`, `started`.  
  - Options exposure delegated to `GstMpeg2EncOptions::initProperties/getProperty/setProperty`.
- **Dependencies:** GStreamer video encoder base API, local wrappers (`gstmpeg2encoder.hh`, options), mjpegtools log API (`mjpeg_log_set_handler`).
- **Integration role:** Bridges push-mode frame intake to a task-driven encoder loop; negotiates output caps; controls EOS/flush behavior and latency reporting.
- **Risks:**  
  - Concurrency complexity (`pending_frame` handoff + condition waits) can deadlock/regress on subtle ordering changes.  
  - EOS/flush paths intentionally “eat” EOS then re-emit later; downstream timing assumptions may break if loop exits unexpectedly.  
  - Latency includes empirically-added `+5` frames; correctness depends on mjpegtools behavior staying similar.
- **Study notes:** Read with `gstmpeg2encpicturereader.cc` and `gstmpeg2encstreamwriter.cc` together; that pair explains frame-in/frame-out synchronization semantics.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mpeg2enc/gstmpeg2enc.hh`
- **Purpose:** Declares `GstMpeg2enc` instance/class structs, type macros, and synchronization helper macros.
- **Important symbols/config:**  
  - Instance fields: `options`, `encoder`, `tlock`, `cond`, `eos`, `srcresult`, `input_state`, `pending_frame`.  
  - Locking macros include debug logs (`GST_MPEG2ENC_MUTEX_LOCK/UNLOCK/WAIT/SIGNAL`).
- **Dependencies:** `gst/video/video.h`, local options/encoder headers.
- **Integration role:** Shared contract for main element and helper classes accessing encoder state.
- **Risks:**  
  - Macro typo bug: `GST_IS_MPEG2ENC_CLASS(obj)` uses `klass` identifier, likely wrong variable name.  
  - Cross-file direct access to mutable fields increases coupling and race risk.
- **Study notes:** Treat this as the shared ABI between C-style element code and C++ helper classes.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mpeg2enc/gstmpeg2encoder.cc`
- **Purpose:** C++ adapter `GstMpeg2Encoder` deriving from mjpegtools `MPEG2Encoder`; wires reader/writer/rate-control/quantizer/seqencoder objects.
- **Important symbols/config:**  
  - `GstOnTheFlyPass2` override gates `ReencodeRequired()` using `disable_encode_retries`.  
  - `setup()` instantiates `GstMpeg2EncPictureReader`, `GstMpeg2EncStreamWriter`, `Quantizer`, pass1/pass2 controllers, `SeqEncoder`.  
  - `init()` calls `parms.Init(options)` and component init once (`init_done`).  
  - `encode()` delegates to `seqencoder->EncodeStream()`.
- **Dependencies:** mjpegtools headers (`seqencoder.hh`, `ontheflyratectl...`, `mpeg2coder.hh`, etc.), local reader/writer/options.
- **Integration role:** Central assembly point translating element-level settings into mjpegtools pipeline objects.
- **Risks:**  
  - Manual memory lifecycle; `setup()` has explicit rollback only on format preset failure path.  
  - Behavior differs by `GST_MJPEGTOOLS_API` compile-time branch; unsupported versions may silently diverge.
- **Study notes:** Validate ownership/destructor semantics in base `MPEG2Encoder` for members created here.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mpeg2enc/gstmpeg2encoder.hh`
- **Purpose:** Declares `GstMpeg2Encoder` wrapper class interface.
- **Important symbols/config:** Constructor takes `GstMpeg2EncOptions*`, `GstElement*`, `GstCaps*`; methods `setup/init/encode/getFormat`; private `disable_encode_retries`.
- **Dependencies:** mjpegtools `mpeg2encoder.hh`, local options/reader/writer wrappers.
- **Integration role:** Typed boundary between GStreamer element code and mjpegtools encoder core.
- **Risks:** Tight coupling to mjpegtools class internals inherited from `MPEG2Encoder`.
- **Study notes:** Small header; most behavior is in `.cc` and inherited base class.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mpeg2enc/gstmpeg2encoptions.cc`
- **Purpose:** Maps GObject properties to mjpegtools `MPEG2EncOptions` fields and publishes plugin API enums.
- **Important symbols/config:**  
  - Large property enum (`ARG_*`) including profile/bitrate/GOP/quantization/interlace flags and `disable-encode-retries` (since 1.18).  
  - Custom GTypes: format, framerate, aspect, interlace mode, quant matrix, norm, playback field order.  
  - Constructor clamps `num_cpus` to `[1,32]`; sets default bitrate to 1125 kbps-equivalent internal units.
  - `setProperty()` includes normalization (bitrate rounded to multiple of 400 bps units; inverse booleans for some “hack_*” fields).
- **Dependencies:** GLib/GObject, mjpegtools option structures/enums (`format_codes.h`, `mpeg2encoptions.hh`), optional Win32 CPU detection.
- **Integration role:** User-facing control plane of the element; all tunables flow through this file.
- **Risks:**  
  - Mixed unit conventions (kbps externally vs internal bps/other units) are easy to misuse.  
  - Several properties invert booleans (`correct-svcd-hds`, `altscan-mpeg2`, `constraints`) which can confuse maintenance.  
  - Default/profile interactions are partly delegated to mjpegtools presets, so runtime overrides may be ignored.
- **Study notes:** If behavior seems odd, inspect both this mapping and `SetFormatPresets()` path in mjpegtools.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mpeg2enc/gstmpeg2encoptions.hh`
- **Purpose:** Declares `GstMpeg2EncOptions` subclass with property bridge methods.
- **Important symbols/config:** `initProperties()`, `getProperty()`, `setProperty()`, plus `disable_encode_retries` field.
- **Dependencies:** `glib-object.h`, mjpegtools `mpeg2encoptions.hh`, `format_codes.h`.
- **Integration role:** Shared options object owned by `GstMpeg2enc`, consumed by `GstMpeg2Encoder`.
- **Risks:** Public mutable field (`disable_encode_retries`) bypasses setter invariants if used directly.
- **Study notes:** This class is mostly a thin adapter; semantic rules live in `.cc`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mpeg2enc/gstmpeg2encpicturereader.cc`
- **Purpose:** Implements mjpegtools `PictureReader` for pulling raw frames from GStreamer input.
- **Important symbols/config:**  
  - `StreamPictureParams()` derives width/height/framerate/PAR/interlacing from sink caps and maps to `MPEG2EncInVidParams`.  
  - `LoadFrame()` waits for `pending_frame`, maps `GstVideoFrame`, copies Y/U/V planes into mjpegtools `ImagePlanes`, signals producer thread.
- **Dependencies:** GStreamer video frame map APIs; shared element struct and mutex/cond macros; mjpegtools `encoderparams.hh`.
- **Integration role:** Input bridge from `GstVideoCodecFrame` buffers to mjpegtools memory layout.
- **Risks:**  
  - Full plane copy per frame (no zero-copy) impacts performance.  
  - Assumes I420 layout and size coherence with `encparams`; mismatch would corrupt output.  
  - Uses wait/signal protocol shared with element loop; race bugs here can stall pipeline.
- **Study notes:** Interlace handling depends on caps fields `interlace-mode` and `field-order`; absent field-order defaults to top-first with warning.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mpeg2enc/gstmpeg2encpicturereader.hh`
- **Purpose:** Declares `GstMpeg2EncPictureReader` class.
- **Important symbols/config:** Overrides `StreamPictureParams()` and protected `LoadFrame()` from mjpegtools `PictureReader`.
- **Dependencies:** GStreamer core, mjpegtools `picturereader.hh`/`imageplanes.hh`.
- **Integration role:** Interface contract for frame ingestion into encoder core.
- **Risks:** Minimal in header; correctness lives in implementation and synchronization.
- **Study notes:** Keep constructor args (`GstElement*`, `GstCaps*`, `EncoderParams*`) aligned with caller lifetime guarantees.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mpeg2enc/gstmpeg2encstreamwriter.cc`
- **Purpose:** Implements mjpegtools `ElemStrmWriter` for pushing encoded chunks back to GStreamer.
- **Important symbols/config:**  
  - `WriteOutBufferUpto()` gets oldest pending frame, allocates output buffer, copies encoded bytes, finishes frame, writes flow result to `enc->srcresult`.  
  - `BitCount()` reports emitted bits via `flushed * 8`.
- **Dependencies:** GStreamer `GstVideoEncoder` frame queue API; shared `GstMpeg2enc` lock.
- **Integration role:** Output bridge from mjpegtools encoded GOP data to `GstVideoCodecFrame` completion.
- **Risks:**  
  - Assumes `gst_video_encoder_get_oldest_frame()` always non-null (`g_assert`).  
  - Copy-allocation on every flush may be heavy for large GOP bursts.  
  - Updates `srcresult` under lock, but downstream error handling depends on timely checks elsewhere.
- **Study notes:** Frame-output ordering is tied to GStreamer oldest-frame semantics; good point to inspect for timestamp/ordering issues.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mpeg2enc/gstmpeg2encstreamwriter.hh`
- **Purpose:** Declares `GstMpeg2EncStreamWriter`.
- **Important symbols/config:** Overrides `WriteOutBufferUpto()` and `BitCount()`, stores `GstVideoEncoder*`.
- **Dependencies:** `gst/video/video.h`, mjpegtools `elemstrmwriter.hh`.
- **Integration role:** Header-level output adapter contract used by `GstMpeg2Encoder::setup()`.
- **Risks:** None beyond pointer lifetime management handled in implementation.
- **Study notes:** Small adapter; key runtime behavior is in `.cc`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mpeg2enc/meson.build`
- **Purpose:** Build wiring for the GPL `mpeg2enc` plugin.
- **Important symbols/config:**  
  - Option gate: `get_option('mpeg2enc').require(gpl_allowed, ...)`.  
  - Hard dependency floor: `mjpegtools >= 2.0.0`; C++ library `mpeg2encpp`.  
  - Compiles sources into `library('gstmpeg2enc', ...)` with `-DGST_MJPEGTOOLS_API=20000`.  
  - Adds warning suppressions for upstream header issues (`-Wno-mismatched-tags`, `-Wno-header-guard`).
- **Dependencies:** Meson build options, GStreamer video dep, mjpegtools, mpeg2encpp.
- **Integration role:** Controls whether plugin is built/installed and pins expected mjpegtools API branch.
- **Risks:**  
  - Compile-time API constant forced to `20000`; if distro headers/libs mismatch, behavior/build may break.  
  - GPL gating can surprise integrators expecting plugin availability by default.
- **Study notes:** This file explains why legacy mjpegtools compatibility code exists but is effectively sidelined in current builds.

