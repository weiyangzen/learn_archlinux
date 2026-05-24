# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/rsninputselector.h

Source group: `group-024311-42554b0100a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/rsndec.c`
- **Purpose**: Implements an abstract `RsnDec` bin and two concrete subclasses (`RsnAudioDec`, `RsnVideoDec`) that dynamically assemble a decode path for DVD streams.
- **Important symbols/config**
  - `RsnDec` owns ghost `sink`/`src` pads and hot-swaps a child decoder via `rsn_dec_set_child()`.
  - `rsn_dec_sink_event()` forwards custom DVD events (`application/x-gst-dvd`) directly to src.
  - `_get_decoder_factories()` scans registry, filters decoder factories by sink-cap intersection + rank, sorts by rank/name, and caches results with `GOnce`.
  - Audio specialization adds `audioconvert` manually for raw-audio handling/preroll cases.
- **Dependencies**: GStreamer core (`GstBin`, ghost pads, registry/factories, caps), `gst/audio/audio.h`, `gst/video/video.h`, GLib one-time init (`GOnce`).
- **Integration role**: Acts as a decoder-selection shim in `resindvd`, constraining acceptable caps for DVD audio/video and delegating actual decoding to `autoconvert` configured with curated factories.
- **Risks / sharp edges**
  - In `NULL->READY`, `g_object_set(new_child, ...)` is called before null-checking `new_child`; potential null dereference if `autoconvert` creation fails.
  - `rsn_videodec_class_init` takes `RsnAudioDecClass *` (likely harmless due typedef aliasing, but confusing/maintenance risk).
  - Factory list from `GOnce` is effectively process-lifetime; plugin registry changes after first use are not reflected.
- **Study notes**: This file is mainly policy: which decoders are eligible and how caps/events are bridged. Real codec behavior lives in external factories.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/rsndec.h`
- **Purpose**: Declares `RsnDec` type hierarchy (`RsnDec`, `RsnAudioDec`, `RsnVideoDec`) and shared class contract.
- **Important symbols/config**
  - `RsnDec` struct fields: ghost pads, saved sink event func, `current_decoder`.
  - `RsnDecClass::get_decoder_factories` virtual method drives subclass-specific factory selection.
- **Dependencies**: GStreamer base types/macros (`GstBin`, `GstGhostPad`, GObject type system).
- **Integration role**: Defines the ABI boundary used by `rsndec.c` and other `resindvd` registration code.
- **Risks**: Audio/video subclass typedefs alias the same base structs; valid for this design, but easy to misread as missing per-subclass instance/class data.
- **Study notes**: Key extension point is `get_decoder_factories`; subclasses differ by pad templates and factory list.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/rsninputselector.c`
- **Purpose**: Custom input-selector element (`RsnInputSelector`) derived from GStreamer’s selector concept, with DVD-specific switching hooks and optional stream sync/cache behavior.
- **Important symbols/config**
  - Element properties: `active-pad`, `sync-streams`, `sync-mode` (`active-segment` vs `clock`), `cache-buffers`, plus per-pad `always-ok`.
  - Custom sink-pad subtype `RsnSelectorPad` tracks segment/time/eos/tags/discont/flushing and cached buffers.
  - Handles DVD custom event `application/x-gst-dvd` + `"event"="select-pad"` to switch active pad.
  - `gst_selector_pad_chain()` is core switching/sync path (wait, optional cached replay, sticky event forwarding, discont handling).
  - `block` action signal pauses inputs for controlled switching and returns active running time.
- **Dependencies**: GStreamer pad/event/query/segment/clock APIs, GLib mutex/cond, queues/lists.
- **Integration role**: Multiplexes among multiple DVD stream inputs (e.g., angle/audio choices), preserving continuity by sync/waiting/caching and propagating proper sticky/segment state.
- **Risks / sharp edges**
  - Complex lock/wait/recursive-chain logic is deadlock/regression-prone under high concurrency.
  - Cached-buffer replay path pops `RsnSelectorPadCachedBuffer` and recurses chain without freeing wrapper struct afterward (likely leak of wrapper allocations).
  - `gst_input_selector_event()` has `pushed_pads` list but never appends; duplicate-prevention logic is effectively inert.
  - `PROP_CACHE_BUFFERS` setter/getter lock using `GST_INPUT_SELECTOR_LOCK(object)` instead of `sel`; probably works due object layout, but inconsistent and fragile style.
- **Study notes**: Focus on transition points: active-pad changes, EOS handling, sticky event replay, and sync-mode differences. This file carries most runtime complexity in `resindvd`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/rsninputselector.h`
- **Purpose**: Public/internal declaration of `RsnInputSelector`, sync mode enum, locking macros, and class signal hook.
- **Important symbols/config**
  - `RsnInputSelectorSyncMode` enum defines timing basis for sync (`ACTIVE_SEGMENT` vs `CLOCK`).
  - `RsnInputSelector` state includes active pad, counters, sync flags, mutex/cond, `blocked`/`flushing`.
  - Class vfunc `block` matches action signal implementation.
- **Dependencies**: GStreamer core and GLib threading primitives.
- **Integration role**: Shared contract for element implementation and plugin registration/use.
- **Risks**: Heavy macro-based locking makes misuse easy; correctness depends on strict lock discipline in `.c`.
- **Study notes**: Header makes clear this selector is stateful and thread-coordinated, not a trivial pad switcher.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/rsnparsetter.c`
- **Purpose**: Video filter that adjusts pixel-aspect-ratio in caps to force expected DVD display aspect ratio (4:3 or 16:9).
- **Important symbols/config**
  - Pass-through data path (`chain` just pushes buffers); behavior is metadata/caps rewriting.
  - Watches DVD custom event `application/x-gst-dvd` with `"event"="dvd-video-format"` and `video-widescreen` flag.
  - `rsn_parsetter_check_caps()` computes current DAR from width/height/PAR.
  - `rsn_parsetter_convert_caps()` rewrites `pixel-aspect-ratio` to match target DAR.
  - Overrides upstream `CAPS` events/`CAPS` query results when incoming DAR is not target.
- **Dependencies**: GStreamer events/queries/caps, `gst_video_calculate_display_ratio()`, GLib value/fraction handling.
- **Integration role**: Ensures downstream sees correct display geometry when DVD signaling indicates widescreen/standard changes, without touching frame payload.
- **Risks / sharp edges**
  - Only uses first caps structure; multi-structure/complex caps may be incompletely handled.
  - No explicit locking; assumes serialized event/query access on pads.
  - Debug line logs `parset->is_widescreen` before assignment from event-local `is_widescreen` (log can be misleading).
- **Study notes**: This is a negotiation shim: correctness is mostly about caps/event timing and DAR math, not buffer processing.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/resindvd/rsnparsetter.h`
- **Purpose**: Declares `RsnParSetter` element type and persistent negotiation state fields.
- **Important symbols/config**
  - State includes `override_outcaps`, `outcaps`, `is_widescreen`, cache of last input caps and converted caps.
- **Dependencies**: GStreamer `GstElement`, `GstPad`, `GstCaps`.
- **Integration role**: Type/state contract backing `rsnparsetter.c`’s caps-override logic.
- **Risks**: Cached caps pointers/state require careful lifetime handling; implementation does explicit `gst_caps_replace`/unref to manage this.
- **Study notes**: Helpful to read with `.c` to track caps cache invalidation paths (`in_caps_last`, `in_caps_converted`, widescreen toggle).

