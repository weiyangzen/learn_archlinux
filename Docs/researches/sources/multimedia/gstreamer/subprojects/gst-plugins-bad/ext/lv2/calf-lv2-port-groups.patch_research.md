# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lv2/calf-lv2-port-groups.patch

Source group: `group-024284-a15de96774bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lv2/README`

- **Purpose:** Operator-facing quickstart for the GStreamer LV2 bridge, with runnable pipelines and known limitations.
- **Key config/symbols:** Mentions supported LV2 plugin features (`lv2core`, `event`, `port-groups`) and host features (`log`, `urid`); suggests `GST_DEBUG="lv2:4/5"` workflows.
- **Dependencies:** Calls out Lilv and example plugin packs (`swh-lv2`, `calf`) for practical testing.
- **Integration role:** Documents how dynamically-registered LV2 elements are expected to be used in `gst-launch-1.0` pipelines.
- **Risks/gaps:** TODO list confirms missing latency reporting, incomplete host feature support, and unresolved MIDI/polyphony model for source-like synth plugins.
- **Study notes:** The TODO section is effectively the roadmap for where runtime behavior may diverge from user expectations.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lv2/calf-lv2-port-groups.patch`

- **Purpose:** Patch to Calf LV2 RDF generation to emit newer port-group semantics and explicit stereo group resources.
- **Important changes:** Replaces `pg:membership` blank-node form with `pg:inGroup` + `pg:role`; updates prefix to `http://lv2plug.in/ns/dev/port-groups#`; emits `#stereoIn`/`#stereoOut` definitions and optional `pg:source`.
- **Dependencies:** Applies to Calf `makerdf.cpp`, not GStreamer core code directly.
- **Integration role:** Makes Calf metadata easier for hosts like this LV2 bridge to interpret as grouped channels.
- **Risks:** Assumes exactly 2-channel in/out when creating stereo groups; relies on a `dev` namespace that may be unstable across ecosystem versions.
- **Study notes:** Also improves user-visible port naming (`Left`/`Right` vs raw symbols), which affects generated property metadata quality.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lv2/gstlv2.c`

- **Purpose:** Plugin entrypoint: scans LV2 world, filters supported plugins, caches metadata, and registers per-plugin GStreamer element types.
- **Important symbols/config:** Global `LilvWorld` + many `LilvNode*` URI constants; OS-specific LV2 search paths via `GST_LV2_ENVVARS`/`GST_LV2_DEFAULT_PATH`; cache structure `lv2_meta_all`.
- **Dependencies:** GStreamer core/audio + Lilv + LV2 extension headers (port-groups, presets, state, event).
- **Integration role:** Central dispatcher between discovery and concrete class registration (`gst_lv2_filter_register_element` / `gst_lv2_source_register_element`).
- **Risks:** Hard constraints reject many valid LV2 topologies (only 0->1 source or 1->1 filter accepted after grouping); potential API-skew issues around group retrieval/freeing patterns can break with Lilv ABI expectations.
- **Study notes:** `lv2_count_ports()` de-duplicates grouped audio ports by URI, so metadata quality in plugin RDF directly changes discovered channel counts.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lv2/gstlv2.h`

- **Purpose:** Shared internal declarations for LV2 plugin module globals and registration entrypoints.
- **Important symbols:** Externs for all URI nodes and `lv2_meta_all`; public internal APIs for source/filter registration.
- **Dependencies:** Lilv, GStreamer, and local `gstlv2utils.h`.
- **Integration role:** Glue header ensuring all compilation units share one LV2 world/node registry.
- **Risks:** Heavy global state means ordering/lifecycle bugs can affect all LV2 elements.
- **Study notes:** Any refactor to reduce global state must start here.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lv2/gstlv2filter.c`

- **Purpose:** Implements LV2-backed `GstAudioFilter` elements (effect/filter path).
- **Important symbols/config:** `GstLV2Filter` wrapper with `GstLV2`; preset interface wiring; pad templates fixed to `audio/x-raw`, `F32`, `interleaved`; optional in-place mode gated by `inPlaceBroken`.
- **Dependencies:** GStreamer audio/base-transform APIs + Lilv runtime instance connect/run calls.
- **Integration role:** Converts interleaved Gst buffers to per-port LV2 buffers, runs plugin, then re-interleaves output.
- **Risks:** Per-buffer heap alloc/free for multichannel/CV paths is RT-unfriendly; channel-position support is explicitly disabled (`#if 0`); CV input currently constant-filled per buffer (no sample-accurate automation array).
- **Study notes:** Performance and negotiation behavior are defined here, not in generic utils.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lv2/gstlv2source.c`

- **Purpose:** Implements LV2-backed `GstBaseSrc` elements (generator/synth path).
- **Important symbols/config:** Source timing/seek state (`next_sample`, `next_time`, `timestamp_offset`, EOS stop logic); properties like `samplesperbuffer`, `is-live`, push/pull activation flags.
- **Dependencies:** GStreamer base-src scheduling APIs + Lilv instance processing.
- **Integration role:** Generates audio by running LV2 plugins into output buffers with Gst timestamps/offsets.
- **Risks:** Partial-buffer EOS logic computes reduced `bytes` but still runs/interleaves using full `samples`, which can cause buffer overwrite/invalid writes; reverse-seek semantics for procedural generators are logically weak.
- **Study notes:** This file is the highest-probability correctness hotspot in the LV2 bridge.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lv2/gstlv2utils.c`

- **Purpose:** Core shared runtime utilities: host feature exposure, class/port introspection, property mapping, preset load/save/delete, instance setup/cleanup.
- **Important symbols/config:** Host features list (`LV2_LOG__log`, `LV2_URID__map`, `LV2_URID__unmap`), global atom forge, `sym_to_name` map, control/CV port classification.
- **Dependencies:** Lilv state/preset APIs, LV2 atom/log/state/urid extensions, GObject property system.
- **Integration role:** Defines what LV2 plugins are considered host-compatible and how LV2 ports become Gst properties.
- **Risks:** Several boolean return paths look wrong (`gst_lv2_load_preset`/`gst_lv2_delete_preset` always return `FALSE`; save result interpretation may be inverted depending on Lilv return contract); event ports are detected but effectively unsupported.
- **Study notes:** Most behavioral policy lives here; discovery/registration files are mostly orchestration around this logic.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lv2/gstlv2utils.h`

- **Purpose:** Data model and API contract for LV2 integration internals.
- **Important symbols:** `GstLV2`, `GstLV2Class`, `GstLV2Group`, `GstLV2Port`, `GstLV2PortType`; lifecycle/property/preset/class-init APIs.
- **Dependencies:** GStreamer audio/core + Lilv.
- **Integration role:** Canonical schema for how LV2 plugin metadata is represented in-memory across source/filter implementations.
- **Risks:** Struct fields marked “FIXME: not set as of now” (`role`, `position`, `has_roles`) indicate incomplete channel-role integration.
- **Study notes:** Useful starting point for understanding cross-file ownership and invariants.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lv2/meson.build`

- **Purpose:** Build integration for the LV2 plugin module.
- **Important config:** Compiles `gstlv2` shared plugin from four C files; requires `lilv-0 >= 0.22`; links `gstaudio`, `gstbase`, `libm`; gated by Meson option `lv2`.
- **Dependencies:** Meson option plumbing + system Lilv development package.
- **Integration role:** Enables/disables LV2 bridge at build time; contributes source/header list to plugin documentation metadata.
- **Risks:** README mentions much older Lilv, but build hard-requires newer Lilv; potential doc/code version drift.
- **Study notes:** If LV2 elements are missing at runtime, first confirm this target was built (`lv2_dep.found()` path).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lv2/swh-lv2-port-groups.patch`

- **Purpose:** Large downstream patch set adding LV2 port-group metadata to many SWH LV2 plugin XML definitions plus XSLT emission logic.
- **Important changes:** Introduces `<group ...>` declarations, per-port `group`/`role` attributes, and Turtle generation for `pg:Group`, `pg:inGroup`, `pg:role`, `pg:source`; adds `pg` prefix in XSLT.
- **Dependencies:** Targets SWH LV2 source tree and its XML->Turtle toolchain.
- **Integration role:** Improves host-side channel grouping semantics consumed by this GStreamer LV2 bridge (and other LV2 hosts).
- **Risks:** Patch contains quality issues (e.g., at least one suspicious role assignment where right output is tagged left role; stray swap file `.plugin.xml.swp` noted), suggesting it was captured from a non-clean working tree.
- **Study notes:** Good historical context for why `gstlv2` has explicit port-group handling and several channel-role TODOs.

