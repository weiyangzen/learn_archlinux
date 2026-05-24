# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/audiomixer/gstaudiomixerelements.h

Source group: `group-024790-50bd2e5ea826`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `gstaudiointerleave.c`
- **Purpose:** Implements `audiointerleave` (`GstAudioAggregator` subclass): collects multiple sink pads and writes one interleaved raw-audio output stream.
- **Important symbols/config:** `GstAudioInterleavePad` (`channel` readable property), element properties `channel-positions` and `channel-positions-from-input`, sink/src pad templates (`sink_%u` request pads, `src` always pad), caps helpers `__remove_channels`/`__set_channels`, per-width interleave funcs (`interleave_8/16/24/32/64`), `aggregate_one_buffer`.
- **Dependencies:** GStreamer core (`GstElement`, `GstPad`, `GstCaps`), `GstAggregator`/`GstAudioAggregator`, GLib (`GValueArray`, locks, sorting), channel-position APIs (`gst_audio_channel_positions_to_mask`), child-proxy interface.
- **Integration role:** Negotiates sink caps constrained by downstream, enforces uniform sink format family, computes output `channels/layout/channel-mask`, handles dynamic request/release of sink pads, and exposes sink pads via `GstChildProxy`.
- **Risks/edge cases:** Uses deprecated `GValueArray`; channel mask only computed up to 64 channels; `request_new_pad` ignores `req_name` (explicit FIXME); caps cannot change once `sinkcaps` fixed except subset; correctness depends on lock discipline during pad removal/reindexing and aggregation.
- **Study notes:** Compare with `audiomixer` aggregate path to see aggregator contract differences (copy/interleave vs sum). Track `default_channels_ordering_map` flow from property parsing to sample placement.

### `gstaudiointerleave.h`
- **Purpose:** Declares `GstAudioInterleave` and `GstAudioInterleavePad` types and internal state layout.
- **Important symbols/config:** `GstInterleaveFunc` callback signature, fields `padcounter`, `channels`, `sinkcaps`, `channel_positions`, `input_channel_positions`, `channel_positions_from_input`, `default_channels_ordering_map[64]`, `func`.
- **Dependencies:** `gst/audio/gstaudioaggregator.h`, base GStreamer/GLib types.
- **Integration role:** Defines the state mutated by caps negotiation, pad management, and aggregation loop in `gstaudiointerleave.c`.
- **Risks/edge cases:** `default_channels_ordering_map` bounded to 64 aligns with channel-mask behavior; struct uses `GValueArray` pointers that require careful ownership handling.

### `gstaudiomixer.c`
- **Purpose:** Implements `audiomixer` element: synchronized N-to-1 audio summing with optional per-pad mute/volume.
- **Important symbols/config:** `GstAudioMixerPad` properties `volume` (0.0–10.0, controllable) and `mute`; format caps macro `CAPS` for native mix formats; aggregate callback `gst_audiomixer_aggregate_one_buffer`; ORC call sites for add/add-with-volume by sample format.
- **Dependencies:** `GstAudioAggregator`/`GstAudioAggregatorConvertPad`, ORC-generated API (`gstaudiomixerorc.h`), GstChildProxy.
- **Integration role:** Uses aggregator’s converted/interleaved input model, then performs saturating add or scaled add into output buffer; integrates request pads with child-proxy notifications.
- **Risks/edge cases:** Float path uses exact `pad->volume == 1.0` fast path check; mute/near-zero volume short-circuits; locking around pad fields is critical; unsupported format falls into `g_assert_not_reached`.
- **Study notes:** Integer volume uses fixed-point (`volume_i8/i16/i32`) with format-specific right shifts matching unity constants; useful when tracing amplitude scaling precision.

### `gstaudiomixer.h`
- **Purpose:** Public/internal declarations for `GstAudioMixer` and `GstAudioMixerPad`.
- **Important symbols/config:** `GstAudioMixerPad` stores `volume` plus precomputed fixed-point forms and `mute`.
- **Dependencies:** GStreamer audio aggregator headers.
- **Integration role:** Header couples mixer runtime logic in `gstaudiomixer.c` to pad property state and conversion path (`GstAudioAggregatorConvertPad` parent).
- **Risks/edge cases:** Fixed-point cache must stay in sync with `volume` setter; no additional element fields means behavior mostly delegated to base class plus aggregate callback.

### `gstaudiomixerelement.c`
- **Purpose:** Shared one-time debug-category initialization helper for audiomixer-family elements.
- **Important symbols/config:** `audiomixer_element_init(GstPlugin*)`, `GST_DEBUG_CATEGORY_STATIC(gst_audiomixer_debug)`, `g_once_init_enter/leave`.
- **Dependencies:** GStreamer debug subsystem, GLib one-time init primitives.
- **Integration role:** Called from element registration macros for `audiomixer`, `liveadder`, `audiointerleave` so all share initialized debug category setup.
- **Risks/edge cases:** Minimal; idempotence handled via `g_once_init_*`.

### `gstaudiomixerelements.h`
- **Purpose:** Common umbrella header for this plugin module.
- **Important symbols/config:** Includes mixer/interleave headers; declares `audiomixer_element_init`; declares registration symbols for `audiomixer`, `liveadder`, `audiointerleave`.
- **Dependencies:** GStreamer core/audio/aggregator headers and local element headers.
- **Integration role:** Central include used by module C files to keep plugin registration/types consistent.
- **Risks/edge cases:** Primarily organizational; depends on consistent compile-time `config.h` handling.

### `gstaudiomixerorc-dist.c`
- **Purpose:** Autogenerated fallback/embedded ORC implementation containing vectorizable audio add/volume kernels plus scalar backups.
- **Important symbols/config:** Functions `audiomixer_orc_add_*`, `audiomixer_orc_add_volume_*`, `audiomixer_orc_volume_u8`; `#ifdef DISABLE_ORC` scalar loops vs runtime-compiled Orc programs with static bytecode; saturation/denormal macros.
- **Dependencies:** GLib integer types, optional `orc/orc.h` runtime, generated bytecode executor model (`OrcExecutor`, `OrcProgram`).
- **Integration role:** Performance core invoked by `gstaudiomixer.c` during per-buffer mixing/scaling for each format.
- **Risks/edge cases:** Generated file should not be hand-edited; behavior differences possible between ORC JIT and backup C paths; signed/unsigned reinterpret/xor steps for unsigned audio require careful reasoning when debugging clipping.
- **Study notes:** Use `.orc` source as canonical logic; inspect this file only for low-level runtime/ABI issues.

### `gstaudiomixerorc-dist.h`
- **Purpose:** Autogenerated header exposing ORC kernel prototypes and ORC typedef scaffolding.
- **Important symbols/config:** Declarations for all add/add-volume kernels across `s8/u8/s16/u16/s32/u32/f32/f64`.
- **Dependencies:** GLib and optional ORC-related integer/visibility macros.
- **Integration role:** Included as generated `gstaudiomixerorc.h` in builds without `orcc`, and consumed by mixer implementation.
- **Risks/edge cases:** Must stay synchronized with generated C; portability typedef branches (C99/MSVC/other) can affect unusual toolchains.

### `gstaudiomixerorc.orc`
- **Purpose:** Source DSL for ORC kernel generation (single source of truth for mixing arithmetic).
- **Important symbols/config:** Function blocks for saturating add and add-with-volume; explicit integer scaling shifts (`3`, `11`, `27`) matching fixed-point unity constants in mixer C.
- **Dependencies:** ORC compiler (`orcc`) during build when available.
- **Integration role:** Generates `gstaudiomixerorc.c/.h` used at runtime for fast inner loops.
- **Risks/edge cases:** Any arithmetic change here affects all generated outputs; must preserve saturation semantics and unsigned bias-xor transforms.

### `gstaudiomixerplugin.c`
- **Purpose:** Plugin entrypoint and element registration unit.
- **Important symbols/config:** `plugin_init` registers `audiomixer`, `liveadder`, `audiointerleave`; `GST_PLUGIN_DEFINE` metadata.
- **Dependencies:** GStreamer plugin API and registration macros from shared header.
- **Integration role:** Makes this submodule discoverable as `audiomixer` plugin in GStreamer registry.
- **Risks/edge cases:** Uses `ret |= GST_ELEMENT_REGISTER(...)`; relies on macro return conventions (nonzero success) for aggregated status.

### `gstliveadder.c`
- **Purpose:** Implements `liveadder` as thin `GstAudioMixer` subtype with compatibility latency property behavior.
- **Important symbols/config:** Type aliasing `GstLiveAdder` to `GstAudioMixer`; overrides `latency` property as `guint` milliseconds mapped to parent `latency` (`guint64` nanoseconds).
- **Dependencies:** `GstAudioMixer` base behavior, GObject property forwarding/introspection APIs.
- **Integration role:** Provides legacy/alternate element name with non-zero default latency handling while reusing mixer aggregation logic.
- **Risks/edge cases:** Property bridge depends on locating parent `latency` spec by name/owner type; unit conversion correctness is critical (`* GST_MSECOND` and divide on get).

### `meson.build`
- **Purpose:** Build definition for audiomixer subplugin sources, docs metadata, ORC generation/fallback, and plugin library target.
- **Important symbols/config:** `audiomixer_sources/headers`, option gate `get_option('audiomixer').disabled()`, ORC path `have_orcc` branch (generate vs copy `-dist`), `library('gstaudiomixer', ...)` with dependencies `[audio_dep, gst_base_dep, orc_dep]`.
- **Dependencies:** Meson, ORC toolchain (`orcc`) optionally, GStreamer base/audio deps.
- **Integration role:** Controls whether optimized kernels are generated and links final plugin installed into GStreamer plugin dir.
- **Risks/edge cases:** If `orcc` unavailable, build uses distributed generated code; source/header lists must stay in sync with module additions to avoid missing docs/registration.

