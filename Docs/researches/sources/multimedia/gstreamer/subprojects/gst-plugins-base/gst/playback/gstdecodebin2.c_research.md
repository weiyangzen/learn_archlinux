# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/playback/gstdecodebin2.c

Source group: `group-024802-ff0bb7ca5c16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/playback/gstdecodebin2.c`

### Purpose
Implements GStreamer `decodebin` (a `GstBin`) that auto-constructs decode pipelines from input caps/typefind to exposed output pads (`src_%u`). It orchestrates type detection, factory selection, element insertion, buffering, pad exposure, and EOS/group switching for dynamic multi-stream inputs (e.g., demuxers, chained streams).

### Key Symbols and Configuration
- Core types:
  - `GstDecodeBin`: top-level state, properties, locks, factory cache, decode tree root, buffering/error-filter state.
  - `GstDecodeChain`: linear decode path; may terminate in `endpad` or branch into groups if demuxing.
  - `GstDecodeGroup`: demux-associated subgroup with `multiqueue`, child chains, no-more-pads/overrun/drained state.
  - `GstDecodePad`: ghost src pad wrapper with blocking/exposed/drained flags.
- Important properties:
  - `caps` (stop-decoding target caps; defaults to raw caps).
  - `sink-caps` (forces typefind input caps).
  - `subtitle-encoding`, `use-buffering`, `force-sw-decoders`.
  - Queue thresholds: `low-percent`, `high-percent`, `max-size-*`.
  - `post-stream-topology`, `expose-all-streams`, `connection-speed`.
- Signals:
  - Discovery control: `autoplug-continue`, `autoplug-factories`, `autoplug-sort`, `autoplug-select`, `autoplug-query`.
  - Reporting: `unknown-type`, `drained`.
- Defaults and queue policy:
  - Preroll/play automatic queue sizing constants (`AUTO_PREROLL_*`, `AUTO_PLAY_*`).
  - Buffering mode toggles per multiqueue and stream seekability.

### Dependencies
- GStreamer core: pads, bin/element lifecycle, probes, queries/events, sticky events, bus messages.
- GStreamer pbutils: missing decoder messages, codec description.
- GLib/GObject: object model, signals, mutexes, threads, lists, weak refs.
- Local playback helpers:
  - `gstplay-enum.h`, `gstplaybackelements.h`, `gstrawcaps.h`, `gstplaybackutils.h` (factory ordering and playback-specific helpers).

### Integration Role
- Registered plugin element: `decodebin`.
- Usually consumed by higher-level elements like `uridecodebin`.
- Bridges app-level policy and internal autoplugging via overridable signals.
- Handles dynamic media topologies:
  - Typefind -> autoplug chain.
  - Demux branches into grouped child chains through `multiqueue`.
  - Exposes pads only when chains/groups considered complete.
  - Supports late group switching on EOS/drain (chained content).

### Behavioral Flow (Condensed)
1. `READY->PAUSED`: installs typefind `have-type` callback, starts async.
2. `type_found`: creates root chain and runs `analyze_new_pad`.
3. `analyze_new_pad`:
   - checks caps/finality/autoplug policy.
   - delays for unfixed/ANY caps using pending-pad notify.
   - picks factories, optional parser+capsfilter handling, calls `connect_pad`.
4. `connect_pad`:
   - tries factories with `autoplug-select`.
   - adds element, links, state-tests (`READY`), caps acceptance, moves to `PAUSED`.
   - recursively discovers downstream pads; marks endpads/deadends.
5. `gst_decode_bin_expose`:
   - gathers exposable endpads, sorts (video/audio/other), adds ghost pads, emits no-more-pads, unblocks pads.
6. EOS/drain:
   - per-pad drain handling may switch active group; may re-expose next group.
7. Teardown:
   - shutdown flag + unblock/deactivate pads, stop chains, hide/free groups, cleanup thread join.

### Concurrency and State Safety
- Lock domains are explicit and critical:
  - `expose_lock` for expose/remove group transitions.
  - `dyn_lock` for pad blocking/shutdown interactions.
  - per-chain mutex for chain/group mutations.
  - subtitle/buffering/factory/cleanup locks for their domains.
- Asynchronous cleanup thread frees hidden groups to avoid blocking streaming paths; joined during state transitions.

### Risks and Sharp Edges
- Complex lock/probe/state interplay; high deadlock/race risk if modified carelessly.
- Dynamic pad and pending caps paths are subtle; missed disconnect/unref can leak or use-after-free.
- Uses deprecated `GValueArray` APIs (explicit deprecation warning suppression).
- Heuristic demux/parser detection via klass strings/template inspection may be brittle across plugins.
- Overrun/no-more-pads fallback logic can produce hard-to-debug partial exposure behavior.
- Error filtering during candidate probing is intentionally nontrivial; regressions could leak transient plugin-test errors to app.

### Study Notes
- Best entry points for understanding behavior:
  - `type_found`, `analyze_new_pad`, `connect_pad`, `gst_decode_bin_expose`.
- For EOS/group-switch semantics:
  - `gst_decode_pad_handle_eos`, `drain_and_switch_chains`, `flush_chain`.
- For buffering behavior:
  - `decodebin_set_queue_size_full`, `gst_decode_bin_handle_message` (buffering aggregation).
- For lifecycle correctness:
  - `gst_decode_bin_change_state`, `gst_decode_chain_free_internal`, cleanup thread logic.

