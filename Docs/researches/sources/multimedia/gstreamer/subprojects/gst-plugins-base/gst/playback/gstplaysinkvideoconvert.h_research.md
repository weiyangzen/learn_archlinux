# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/playback/gstplaysinkvideoconvert.h

Source group: `group-024807-716fa6a18976`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/playback/gstplaysink.c`
- **Purpose:** Core `GstPlaySink` implementation; builds and reconfigures audio/video/text/visualization sink sub-pipelines inside a `GstBin` for playback.
- **Important symbols/config:** `GstPlaySink` state fields, chain structs (`GstPlayAudioChain`, `GstPlayVideoChain`, `GstPlayTextChain`, etc.), `DEFAULT_FLAGS`, `GstPlaySinkSendEventMode`, `PLAYSINK_RESET_SEGMENT_EVENT_MARKER`, pad templates (`audio_sink`, `video_sink`, `text_sink`), properties (`volume`, `mute`, `av-offset`, `text-offset`, `force-aspect-ratio`, custom sinks/filters), action signals (`reconfigure`, `convert-sample`).
- **Dependencies:** GStreamer core (`GstBin`, pads/events/state), `gststreamsynchronizer`, `gstplaysinkvideoconvert`, `gstplaysinkaudioconvert`, `GstVideoOverlay`, `GstNavigation`, `GstColorBalance`, `GstStreamVolume`, element factories (`autoaudiosink`, `autovideosink`, `queue`, `subtitleoverlay`, `goom`, `deinterlace`, `tee`, converters).
- **Integration role:** Central sink orchestration layer used by higher playback components; proxies overlay/navigation/colorbalance/volume controls; chooses native vs software conversion paths; handles pad request/release and dynamic topology updates on caps/flags changes.
- **Risks/edge cases:** Complex lock choreography (`GRecMutex` + separate reconfigure mutex/cond) can regress into deadlocks/races if touched carelessly; many runtime fallbacks depend on plugin availability and element properties (`async`, `ts-offset`, `force-aspect-ratio`); dynamic pad blocking/relinking during reconfigure is fragile; sparse text stream handling intentionally avoids pending-block waits (important behavior to preserve).
- **Study notes:** Read in slices: lifecycle (`init/dispose/finalize`) -> chain generators (`gen_*_chain`) -> reconfigure path (`gst_play_sink_reconfigure`, `gst_play_sink_handle_pending_reconfigure`, `gst_play_sink_do_reconfigure_locked`) -> pad/event/state handlers. Notable minor inconsistency: audio filter non-raw error text says “video-filter”.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/playback/gstplaysink.h`
- **Purpose:** Public/internal API contract for `GstPlaySink`.
- **Important symbols/config:** `GstPlaySinkType` enum (`AUDIO`, `VIDEO`, `TEXT`, `FLUSHING`), type macros, API for pad management, sink/filter selection, vis plugin, volume/mute, flags, subtitle/font settings, AV/text offsets, sample extraction/conversion, explicit reconfigure trigger, stream-type mapping.
- **Dependencies:** `gst/gst.h`, `gstplay-enum.h` (`GstPlayFlags`).
- **Integration role:** Stable interface used by playback code to control sink topology and runtime behavior without touching internals.
- **Risks/edge cases:** API consumers must respect state assumptions in implementation (many setters expect effective use around `GST_STATE_NULL` for sink/filter replacement).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/playback/gstplaysinkaudioconvert.c`
- **Purpose:** `GstPlaySinkAudioConvert` class; specialized conversion bin for audio path (optional convert/resample + optional software volume).
- **Important symbols/config:** Properties `use-converters`, `use-volume`, readable `volume-element`; `gst_play_sink_audio_convert_add_conversion_elements()` builds chain; rebuild logic on property change removes/recreates conversion elements and caches caps.
- **Dependencies:** Inherits `GstPlaySinkConvertBin`; factories `audioconvert`, `audioresample`, `volume`.
- **Integration role:** Plugged into audio chain when native audio/volume isn’t sufficient; exposes volume element to playsink’s volume proxy logic.
- **Risks/edge cases:** Rebuild-on-property-change occurs under convert-bin lock; if conversion element linking fails, pipeline may degrade to passthrough/partial behavior depending on caller handling.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/playback/gstplaysinkaudioconvert.h`
- **Purpose:** Type/struct definition for audio convert bin subclass.
- **Important symbols/config:** `GstPlaySinkAudioConvert` fields: `volume`, `use_converters`, `use_volume`; type macros and `get_type()`.
- **Dependencies:** `gstplaysinkconvertbin.h`.
- **Integration role:** Declares subclass state needed by playsink audio assembly and property plumbing.
- **Risks/edge cases:** Struct fields are effectively internal; external direct access would couple callers to implementation details.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/playback/gstplaysinkconvertbin.c`
- **Purpose:** Generic dynamic conversion bin used by audio/video convert subclasses; switches between passthrough and conversion based on caps/rawness.
- **Important symbols/config:** Ghost pads `sink/src`, internal `sink_proxypad` block probe, `conversion_elements` list, always-present `identity`, cached `converter_caps`; caps/query handlers (`getcaps`, `acceptcaps`); `pad_blocked_cb` retargets ghost pads after safe block.
- **Dependencies:** GStreamer pad/event/query APIs, element factories via subclass helper, pbutils missing-element messaging.
- **Integration role:** Shared mechanism underpinning both `playsinkaudioconvert` and `playsinkvideoconvert`; encapsulates safe live caps transition behavior.
- **Risks/edge cases:** Runtime retargeting correctness depends on serialized blocking and accurate raw/non-raw detection; wrong capsfeature handling could cause negotiation bugs (file explicitly tries to filter problematic ANY capsfeatures).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/playback/gstplaysinkconvertbin.h`
- **Purpose:** Base-class declaration and helper API for conversion bins.
- **Important symbols/config:** Lock macros, struct fields (`sinkpad`, `sink_proxypad_block_id`, `raw`, `conversion_elements`, `identity`, `converter_caps`, `audio`), helper APIs to add/remove/cache conversion elements.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Shared foundation for audio/video converter subclasses and consistent thread-safe reconfiguration behavior.
- **Risks/edge cases:** Locking discipline is mandatory around mutable fields; misuse of helper functions outside expected lifecycle can leak/unparent elements.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/playback/gstplaysinkvideoconvert.c`
- **Purpose:** `GstPlaySinkVideoConvert` class; specialized conversion bin for video path (optional colorspace/scale + optional videobalance + post-balance conversion).
- **Important symbols/config:** Properties `use-converters`, `use-balance`; builder adds `COLORSPACE`, `videoscale` (`add-borders=TRUE`), optional `videobalance`, optional second `COLORSPACE`; rebuild-on-property-change mirrors audio convert.
- **Dependencies:** Inherits `GstPlaySinkConvertBin`; uses compile-time `COLORSPACE` macro and `videobalance` element.
- **Integration role:** Used in playsink video chain when native video path isn’t enough or software color-balance is required.
- **Risks/edge cases:** Multiple optional links increase negotiation/link-failure surface; color-balance proxying assumes `videobalance` availability for software fallback.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/playback/gstplaysinkvideoconvert.h`
- **Purpose:** Type/struct declaration for video convert bin subclass.
- **Important symbols/config:** `GstPlaySinkVideoConvert` fields: `balance`, `use_converters`, `use_balance`; type macros and `get_type()`.
- **Dependencies:** `gstplaysinkconvertbin.h`.
- **Integration role:** Declares subclass state consumed by playsink video assembly and color-balance integration.
- **Risks/edge cases:** `balance` is marked pseudo-public in struct; direct external use would be brittle versus property/interface-based access.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/playback/gstrawcaps.h`
- **Purpose:** Defines `DEFAULT_RAW_CAPS` macro listing media types treated as “raw/handled” defaults in playback contexts.
- **Important symbols/config:** `DEFAULT_RAW_CAPS` includes `video/x-raw(ANY)`, `audio/x-raw(ANY)`, text/subpicture caps, closed caption caps, ONVIF/KLV/ID3/ST-2038 metadata caps.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Shared capability baseline for playback/autoplugging decisions elsewhere in the subsystem.
- **Risks/edge cases:** As a macro string, ordering/content changes can subtly alter autoplugging/selection behavior across many components.

