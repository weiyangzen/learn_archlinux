# Research: sources/multimedia/gstreamer/subprojects/gst-editing-services/examples/c/play_timeline_with_one_clip.c

Source group: `group-023974-86eaf3a2991d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `assets.c`
- **Purpose:** Minimal async asset-loading demo for `GESUriClipAsset`; prints discovery result/type/duration for one URI.
- **Key symbols/config:** `ges_asset_request_async()`, `asset_loaded_cb()`, `ges_uri_clip_asset_get_info()`, `ges_uri_clip_asset_get_duration()`, `GMainLoop`.
- **Dependencies:** GES core (`ges/ges.h`, `ges-uri-asset.h`), GStreamer discoverer/pbutils, GLib main loop.
- **Integration role:** Teaches the “request asset asynchronously, inspect metadata, then quit loop” pattern used by richer examples.
- **Risks:** No error handling for `ges_asset_request_finish()` returning `NULL`; callback dereferences `mfs` unconditionally.
- **Study notes:** Good reference for async asset APIs and discoverer metadata access before building timelines.

### `concatenate.c`
- **Purpose:** Concatenate multiple input clips into one output render file, choosing output profile from discovered input streams.
- **Key symbols/config:** Globals (`layer`, `pipeline`, `timeline`, counters), `asset_loaded_cb()`, `make_profile_from_info()`, `ges_pipeline_set_render_settings()`, `GES_PIPELINE_MODE_SMART_RENDER`.
- **Dependencies:** GES timeline/layer APIs, GstDiscoverer info tree, encoding profile APIs, bus message loop.
- **Integration role:** End-to-end sample linking async asset loading, timeline composition, encoding-profile creation, and rendering.
- **Risks:** `ges_asset_request_async(..., mainloop)` is called before `mainloop` is created, so callback user-data is `NULL`; error paths calling `g_main_loop_quit(mainloop)` may fail. Limited cleanup/error propagation.
- **Study notes:** `make_profile_from_info()` is a practical recipe for container/audio/video profile derivation from discoverer stream caps.

### `ges-ui.c`
- **Purpose:** Full GTK2 demo editor around GES: clip list, selection-based property editing, playback control, track toggles, and project load/save.
- **Key symbols/config:** Central `App` struct; UI sensitivity updaters; layer/track/bus callbacks; property bridges (`duration`, `in-point`, `text`, `vpattern`, `freq`, `volume`); `create_ui()` builder wiring.
- **Dependencies:** GTK2/Glade (`GtkBuilder`, `GtkAction`), GLib signals/main loop, GES timeline/pipeline/clip types, GStreamer bus/state events.
- **Integration role:** Demonstrates higher-level integration pattern for desktop NLE-like tooling on top of GES.
- **Risks:** Several features are intentionally unfinished (`app_move_selected_up/down`, `app_add_transition`). `app_add_effect_on_selected_clips()` affects all layer clips, not just selected clips. Potential signal disconnect mismatch (`in-point` connection not explicitly disconnected). Legacy GTK2 APIs/deprecations.
- **Study notes:** Most useful file for understanding bidirectional sync between timeline model and UI state, including selection-type-specific property panels.

### `ges-ui.glade`
- **Purpose:** GTK2 UI definition consumed by `ges-ui.c` (`gtk_builder_add_from_file`), including menus, toolbar, timeline tree, and property panes.
- **Key symbols/config:** Action IDs (`add_file`, `play`, `delete`, `move_up/down`, `audio_track`, `video_track`, `add_effect`), signal handlers matching C callbacks, liststores for title alignment, add-effect dialog widgets.
- **Dependencies:** GTK+ 2.16 schema, stock/action system, object IDs expected by `GET_WIDGET` macro in `ges-ui.c`.
- **Integration role:** Declarative UI layer for the editor sample; C side binds behavior and GES state.
- **Risks:** Tight ID coupling with C code (missing/renamed IDs break startup). Legacy stock/action usage and old GTK requirement; not ported to GTK3+.
- **Study notes:** Use as map of UI surface area and callback wiring when tracing editor behavior.

### `gessrc.c`
- **Purpose:** Build a timeline from input files, then play it through regular `playbin` using `ges://` and `source-setup` timeline injection.
- **Key symbols/config:** `source_setup_cb()` sets `timeline` on playbin source; URI normalization (`gst_uri_is_valid` / `gst_filename_to_uri`); sequential `start` accumulation.
- **Dependencies:** GES timeline/layer/clip APIs, GStreamer playbin/bus/main loop.
- **Integration role:** Shows how GES content can be consumed via normal playback pipeline instead of direct `GESPipeline`.
- **Risks:** Start times rely on clip duration availability at construction time; for problematic assets timing may be inaccurate. Minimal error cleanup.
- **Study notes:** Important pattern for bridging GES timelines into generic playback stacks.

### `meson.build`
- **Purpose:** Build script for C examples in this directory.
- **Key symbols/config:** `examples` list, `foreach` `executable(...)`, shared `ges_c_args`, `libges_deps + [ges_dep]`.
- **Dependencies:** Meson build definitions from parent scope; GES/GStreamer deps.
- **Integration role:** Registers each sample as a standalone binary; currently excludes `ges-ui`.
- **Risks:** `ges-ui` intentionally disabled (`TODO Properly port to Gtk 3`), so UI demo may not build in current default config.
- **Study notes:** Quick inventory of officially maintained sample entry points.

### `multifilesrc.c`
- **Purpose:** Play an image sequence via a `multifile:///...` pattern as a GES URI clip asset.
- **Key symbols/config:** CLI options `--pattern-url`, `--duration`; `ges_uri_clip_asset_request_sync`; add asset as video-only.
- **Dependencies:** GLib option parser, GES asset/timeline/pipeline APIs.
- **Integration role:** Demonstrates nonstandard source URI patterns through the same URI-asset flow.
- **Risks:** Parsed `duration` is not used (clip hardcoded to `5 * GST_SECOND` and loop quits after 4s). No robust error check after asset request.
- **Study notes:** Useful for multifile URI syntax and asset-based insertion into a layer.

### `overlays.c`
- **Purpose:** Overlay text on top of a media clip using `ges_text_overlay_clip_new`.
- **Key symbols/config:** `make_source()`, `make_overlay()`, positional alignment (`GES_TEXT_*_POSITION`), CLI options for duration/text/color/x/y.
- **Dependencies:** GES clip/layer/timeline/pipeline, GLib option parser.
- **Integration role:** Example of compositing overlay clip with base media clip in one layer.
- **Risks:** Some CLI-backed variables (`text`, `color`) may be unset if not provided; weak validation and no bus/error handling.
- **Study notes:** Good starting point for property-driven overlay customization.

### `play_timeline_with_one_clip.c`
- **Purpose:** Small “single clip timeline playback” example from GES docs.
- **Key symbols/config:** `ges_timeline_new_audio_video()`, `ges_timeline_append_layer()`, `ges_timeline_commit()`, simple bus wait with `gst_bus_timed_pop_filtered`.
- **Dependencies:** GES + GStreamer bus/state basics.
- **Integration role:** Canonical minimal path: create timeline, add clip, commit, play.
- **Risks:** Blocking wait is fixed at 10s; example-specific and not robust for arbitrary durations.
- **Study notes:** Good first file for newcomers to understand required commit/play sequence.

### `simple1.c`
- **Purpose:** Play one video file segment with configurable in-point, duration, and mute.
- **Key symbols/config:** Options `--inpoint`, `--duration`, `--mute`, `--audiofile`; URI conversion and `GESUriClip` property setting.
- **Dependencies:** GES timeline/pipeline/layer, GLib option parser.
- **Integration role:** Intro sample for clip trimming and basic clip properties.
- **Risks:** `--audiofile` is parsed but never used; timeout-based stop instead of EOS handling.
- **Study notes:** Demonstrates property-level edits (`start`, `in-point`, `duration`, `mute`) on URI clips.

### `test1.c`
- **Purpose:** Construct a simple AV timeline with three `GESTestClip` instances.
- **Key symbols/config:** `ges_asset_request(GES_TYPE_TEST_CLIP)`, repeated `ges_layer_add_asset()`, per-clip property tweak (`freq`, `vpattern`).
- **Dependencies:** GES test clip asset path, pipeline + GLib main loop.
- **Integration role:** Fast smoke-test style sample for synthetic content generation.
- **Risks:** Time-based quit (4s) and little cleanup/error reporting.
- **Study notes:** Shows asset-template reuse for multiple clip insertions.

### `test2.c`
- **Purpose:** Build audio-only timeline from input files with fixed 1-second slices at explicit offsets.
- **Key symbols/config:** Manual `offset += GST_SECOND`; separate audio track in non-AV `GESTimeline`.
- **Dependencies:** GES audio track/layer/URI clip APIs, URI conversion.
- **Integration role:** Demonstrates low-level manual timeline placement.
- **Risks:** Assumes valid files and exactly 1-second duration per inserted clip; minimal validation.
- **Study notes:** Compare with `test3.c` for alternate placement strategy.

### `test3.c`
- **Purpose:** Similar to `test2`, but appends clips by using `ges_layer_get_duration(layer)` dynamically.
- **Key symbols/config:** Start computed from current layer duration rather than manual counter.
- **Dependencies:** Same as `test2`.
- **Integration role:** Shows “append to end” workflow commonly used in simple editors.
- **Risks:** Same timeout/error-handling limitations as other basic demos.
- **Study notes:** Practical pattern when cumulative duration should follow actual inserted clips.

### `test4.c`
- **Purpose:** Render a sequence of audio clips to output URI using configurable container/audio caps (default Ogg/Vorbis).
- **Key symbols/config:** `make_encoding_profile()`, options `--format`/`--aformat`, render setup via `ges_pipeline_set_render_settings()` + `GES_PIPELINE_MODE_SMART_RENDER`.
- **Dependencies:** GES rendering pipeline, GstEncodingProfile/GstCaps APIs, URI/file output handling.
- **Integration role:** Core rendering example for audio timeline export.
- **Risks:** Uses timeout quit with explicit `FIXME` instead of waiting EOS; output URI validation path is narrow.
- **Study notes:** Good template for custom encode profile construction and render-mode switching.

### `text_properties.c`
- **Purpose:** Demonstrate setting a text-related property while playing a media clip timeline.
- **Key symbols/config:** `make_source(..., text)` sets `"text"` on a URI clip; simple timeline with audio+video tracks.
- **Dependencies:** GES clip/timeline/pipeline APIs, GLib option parser.
- **Integration role:** Intended as property-manipulation example adjacent to overlay/text demos.
- **Risks:** Setting `"text"` on `GESUriClip` may be invalid/ineffective depending on class properties; weak argument validation and timeout-only completion.
- **Study notes:** Compare with `overlays.c` for a clearer/safer text-overlay implementation using explicit overlay clip type.

### `thumbnails.c`
- **Purpose:** Test thumbnail extraction APIs (`rgb24`, encoded sample, save-to-file`) on a synthetic test timeline.
- **Key symbols/config:** `ges_pipeline_get_thumbnail_rgb24()`, `ges_pipeline_get_thumbnail()`, `ges_pipeline_save_thumbnail()`, temporary JPEG path.
- **Dependencies:** GES pipeline thumbnail APIs, GStreamer sample/caps, GLib file APIs.
- **Integration role:** Validation-style sample for snapshot functionality in preview mode.
- **Risks:** Uses `g_assert` heavily (test-style crash behavior). `g_timeout_add(1000, ...)` callback returns `FALSE`, so despite message text it fires once, not every second.
- **Study notes:** Useful for API signatures and expected return objects for thumbnail workflows.

### `transition.c`
- **Purpose:** Create timeline with two clips and optional transition clip (e.g., crossfade) between overlap region.
- **Key symbols/config:** `make_timeline()`, `ges_transition_clip_new_for_nick()`, transition start `tstart = aduration - tduration`, debug helper `print_transition_data()`.
- **Dependencies:** GES audio/video tracks, transition clip APIs, GLib option parser.
- **Integration role:** Main transition composition example in this set.
- **Risks:** Argument count check is too weak for later `argv[6]` access; `tdur` appears uninitialized if `-d` not provided; prototype/definition parameter-order mismatch for `make_source()` can mislead maintainers.
- **Study notes:** Strong conceptual example for overlap-based transition placement, but needs hardening before production use.

