# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvdspu/gstspu-vobsub-render.c

Source group: `group-024450-14d6da130dda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvdspu/Notes.txt`
- **Purpose**: Historical reverse-engineering note (2000) for DVD subtitle (VobSub/SPU) packet/control/RLE format; serves as background reference, not executable code.
- **Important symbols/configuration**: Describes SPU packet layout (`size`, `S0`, `S1`), control sequence opcodes (`0x01`, `0x03`, `0x04`, `0x05`, `0x06`), end sequence, interlaced line model, nibble-based RLE decode rule (`run = X >> 2`, `color = X & 0x3`), and `0000` carriage return semantics.
- **Dependencies**: Conceptual dependency on MPEG2/PES/DVD PS structure knowledge; no build/runtime dependency.
- **Integration role**: Explains why `gstspu-vobsub.*` has command parsing + nibble-RLE decoding and display rectangle handling.
- **Risks**: Document explicitly marks unknowns (timing semantics, transparency details, extra control sequence types, palette definition). Using it as normative spec can cause behavior mismatches.
- **Study notes**: Treat as legacy reverse-engineering aid; cross-check against current `gstspu-vobsub.c` and real streams before deriving fixes.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvdspu/gstdvdspu.c`
- **Purpose**: Core GStreamer element implementation (`dvdspu`) that synchronizes subtitle command streams with video frames and renders overlays (DVD VobSub + Blu-ray PGS).
- **Important symbols/configuration**:
  - Pads/caps: `video` sink, `subpicture` sink (`subpicture/x-dvd; subpicture/x-pgs`), `src`.
  - Negotiation path: `gst_dvd_spu_negotiate`, `attach_compo_to_buffer`, overlay meta feature `GST_CAPS_FEATURE_META_GST_VIDEO_OVERLAY_COMPOSITION`.
  - State flow: queue `pending_spus` (`SpuPacket`), `partial_spu` accumulator, `spu_state.next_ts`, still-frame flags, `ref_frame`/`pending_frame`.
  - Rendering: `gstspu_render_composition`, `gstspu_render`, rectangle fitting via `gstspu_fit_overlay_rectangle`.
  - Debug env: `GST_DVD_SPU_DEBUG` with `render-rectangle`, `highlight-rectangle`.
- **Dependencies**: GLib/GObject + GStreamer core/video APIs; format-specific modules `gstspu-vobsub` and `gstspu-pgs`.
- **Integration role**: Orchestrator between upstream video timing/events and subpicture parser backends; decides whether to blend in-place or attach composition meta for downstream blending.
- **Risks**:
  - Complex lock ordering (`DVD_SPU_LOCK` + stream lock) around still-frame/event push paths.
  - Partial packet assembly errors can drop/poison subtitle timing.
  - Negotiation corner cases when downstream meta support conflicts with software blend capability.
- **Study notes**: For bug triage, start from `gst_dvd_spu_video_event`, `gst_dvd_spu_subpic_chain`, `gst_dvd_spu_advance_spu`, then format backend functions selected by `spu_input_type`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvdspu/gstdvdspu.h`
- **Purpose**: Public/private element struct and core enums/state definitions for `dvdspu`.
- **Important symbols/configuration**:
  - `SpuInputType`: `NONE`, `VOBSUB`, `PGS`.
  - `SpuStateFlags`: `DISPLAY`, `FORCED_DSP`, `STILL_FRAME`, persistent `FORCED_ONLY`; mask `SPU_STATE_FLAGS_MASK`.
  - `SpuState`: timing (`next_ts`), active `GstVideoInfo`, backend states (`SpuVobsubState`, `SpuPgsState`).
  - `SpuPacket`: queued timestamped `buf` or `event`.
  - `GstDVDSpu`: pads, mutex, segments, queue, frame references, composition mode/cache.
- **Dependencies**: Includes shared/common and backend headers (`gstspu-common.h`, `gstspu-vobsub.h`, `gstspu-pgs.h`).
- **Integration role**: Contract layer joining main element logic and backend parsers/renderers.
- **Risks**: Shared mutable state across chain/event paths is centralized here; incorrect flag/segment assumptions propagate widely.
- **Study notes**: Use this file as map of ownership/lifetime for fields touched in both main element and backend code.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvdspu/gstspu-common.h`
- **Purpose**: Minimal shared types between main element and backend implementations.
- **Important symbols/configuration**:
  - Forward declaration of `GstDVDSpu` (temporary coupling noted by FIXME).
  - `SpuRect` (left/top/right/bottom) and `SpuColour` (premultiplied BGRA-like byte layout fields `B,G,R,A`).
- **Dependencies**: GLib and `gst/video/video.h`.
- **Integration role**: Common geometry/color primitives used by both VobSub and PGS rendering paths.
- **Risks**: Premultiplied alpha convention must stay consistent with blend code; layout mismatch would corrupt colors.
- **Study notes**: Small but foundational; any color pipeline change should verify assumptions here first.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvdspu/gstspu-pgs.c`
- **Purpose**: PGS (Blu-ray subtitle) command parsing, state updates, and software rendering into overlay frames.
- **Important symbols/configuration**:
  - Command enum: palette/object/presentation/window/interactive/end (`0x14..0x18`, `0x80`).
  - Parse functions: `parse_presentation_segment`, `parse_set_palette`, `parse_set_window`, `parse_set_object_data`, `parse_pgs_packet`.
  - Execution/render API: `gstspu_pgs_handle_new_buf`, `gstspu_pgs_execute_event`, `gstspu_pgs_render`, geometry getters.
  - RLE render path: `pgs_composition_object_render` decodes runs and alpha-composites premultiplied palette colors.
- **Dependencies**: Uses `SpuPgsState` structures from `gstspu-pgs.h`; called by `gstdvdspu.c`.
- **Integration role**: Backend for `SPU_INPUT_TYPE_PGS`, providing decode + drawing + flush semantics.
- **Risks**:
  - Many parse failures return `0` (non-fatal style), potentially hiding malformed-stream diagnostics.
  - Window handling notes include FIXME (multiple window IDs not fully modeled).
  - Object data assembly across segments is stateful; version/size mismatch can desync render state.
- **Study notes**: Verify stream correctness around `in_presentation_segment` gating and `have_presentation_segment` display flag behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvdspu/gstspu-pgs.h`
- **Purpose**: Type and API declarations for PGS backend state and operations.
- **Important symbols/configuration**:
  - Flags: presentation update palette (`0x80`), object cropped (`0x80`), object forced (`0x40`), object update start/end RLE (`0x80`, guessed `0x40`).
  - `PgsPresentationSegment`, `PgsCompositionObject`, `SpuPgsState` structures (objects array, palette, window, pending command).
  - Backend API declarations used by main element.
- **Dependencies**: Includes `gstspu-common.h`.
- **Integration role**: Defines PGS state model consumed by parser (`gstspu-pgs.c`) and orchestration layer (`gstdvdspu.c`).
- **Risks**: `PGS_OBJECT_UPDATE_FLAG_END_RLE` marked as guess; semantic uncertainty may affect edge streams.
- **Study notes**: Useful reference for field meaning when debugging parser/render lifecycle.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvdspu/gstspu-vobsub-render.c`
- **Purpose**: Software renderer for DVD/VobSub SPU pixel data: palette derivation, nibble-RLE decode, per-line drawing, highlight/change-color handling.
- **Important symbols/configuration**:
  - Palette recalc: `gstspu_vobsub_recalc_palette`, `gstspu_vobsub_update_palettes`.
  - RLE decode helpers: `gstspu_vobsub_get_nibble`, `gstspu_vobsub_get_rle_code`, `rle_end_x`.
  - Line render paths: normal and change-color (`gstspu_vobsub_render_line[_with_chgcol]`), region tracking.
  - Entry point: `gstspu_vobsub_render`; optional debug rectangle overlays via `dvdspu_debug_flags`.
- **Dependencies**: Consumes `SpuVobsubState` prepared by `gstspu-vobsub.c`; uses `GstVideoFrame`.
- **Integration role**: Final pixel compositor for VobSub path before overlay composition is attached/blended.
- **Risks**:
  - Tight pointer/index math on nibble offsets and rectangle bounds; malformed data could trigger subtle overruns without hard failure.
  - Alpha/premultiplication assumptions must match downstream blend expectations.
- **Study notes**: For visual artifacts, inspect palette dirty-flag updates and line-control transitions first.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvdspu/gstspu-vobsub.c`
- **Purpose**: VobSub/DVD command stream parser/executor and DVD custom-event handler.
- **Important symbols/configuration**:
  - Command enum (`FSTA_DSP`, `DSP`, `STP_DSP`, `SET_COLOR`, `SET_ALPHA`, `SET_DAREA`, `DSPXA`, `CHG_COLCON`, `END`).
  - Timing conversion macro `STM_TO_GST`.
  - Core functions: `gstspu_vobsub_handle_new_buf`, `gstspu_vobsub_execute_event`, `gst_dvd_spu_exec_cmd_blk`, `gst_dvd_spu_setup_cmd_blk`.
  - Event integration: handles `dvd-spu-clut-change`, highlight on/off, forced-only track selection, frame-size events.
- **Dependencies**: Uses shared state in `GstDVDSpu`/`SpuState`; cooperates with renderer module.
- **Integration role**: Backend for `SPU_INPUT_TYPE_VOBSUB`, driving display flags, palette indices/alpha, rectangles, and pixel-data references.
- **Risks**:
  - Defensive checks often early-return silently on truncated command blocks; failures may appear as missing subtitles.
  - Relies on external DVD events for CLUT/highlight correctness.
  - Dynamic allocation/free of `line_ctrl_i` on stream updates must remain consistent to avoid leaks/stale pointers.
- **Study notes**: If subtitle timing is wrong, trace command block chaining (`cur_cmd_blk`/`next_blk`) and `base_ts + delay` calculation.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvdspu/gstspu-vobsub.h`
- **Purpose**: Declarations for VobSub backend state structures and API.
- **Important symbols/configuration**:
  - `SpuVobsubPixCtrlI`, `SpuVobsubLineCtrlI` model per-line palette overrides.
  - `SpuVobsubState` holds command-buffer timing, pixel offsets, mapped buffer, rectangles, CLUT/palette caches, dirty flags, and render cursors.
  - API for new buffer handling, event execution, rendering, event handling, geometry query, flush.
- **Dependencies**: Includes `gstspu-common.h`.
- **Integration role**: Shared contract between parser (`gstspu-vobsub.c`), renderer (`gstspu-vobsub-render.c`), and main element.
- **Risks**: Contains both long-lived and transient render state in one struct; lifecycle mistakes can corrupt subsequent frames.
- **Study notes**: Distinguish parser-owned fields (command/palette setup) from per-render fields (`cur_Y`, offsets, mapped info).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvdspu/meson.build`
- **Purpose**: Build wiring for `dvdspu` plugin library within `gst-plugins-bad`.
- **Important symbols/configuration**:
  - Source list: `gstdvdspu.c`, `gstspu-vobsub.c`, `gstspu-vobsub-render.c`, `gstspu-pgs.c`.
  - Header list for docs/source indexing and `plugin_sources` metadata.
  - Option gate: `if get_option('dvdspu').disabled() subdir_done()`.
  - Library target `gstdvdspu` with deps `gstbase_dep`, `gstvideo_dep`; installed into `plugins_install_dir`.
- **Dependencies**: Meson options + global plugin build vars (`gst_plugins_bad_args`, include dirs, plugin aggregation arrays).
- **Integration role**: Registers compilation/install path so plugin is discoverable by GStreamer runtime.
- **Risks**: Missing a source file in list would silently drop functionality from build; option disabling can hide runtime feature availability.
- **Study notes**: When adding backend files or refactors, update `dvdspu_sources` and keep docs list generation aligned.

