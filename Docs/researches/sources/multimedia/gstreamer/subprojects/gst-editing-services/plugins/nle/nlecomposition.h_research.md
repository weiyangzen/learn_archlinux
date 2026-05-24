# Research: sources/multimedia/gstreamer/subprojects/gst-editing-services/plugins/nle/nlecomposition.h

Source group: `group-023987-0a4bf5bf4dbd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/plugins/nle/gnlmarshal.list`
- Purpose: Declares custom GLib marshaller signatures for this plugin.
- Important symbols/config: `VOID:OBJECT,UINT` (callback returns `void`, args are `GObject*` and `guint`).
- Dependencies: GLib marshalling generation tooling in build system (generated C/H not shown here).
- Integration role: Supports signal/closure dispatch where default marshallers are insufficient.
- Risks/study notes: Signature drift between declaration and actual signal prototype can cause runtime warnings/crashes; search for generated `gnlmarshal` usage when auditing signals.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/plugins/nle/gstnle.c`
- Purpose: Plugin entry point for the NLE module.
- Important symbols/config: `_elements[]` registers `nlesource`, `nlecomposition`, `nleoperation`, `nleurisource`; `GST_PLUGIN_DEFINE(...)`.
- Dependencies: GStreamer core API, type getters from `nle.h`.
- Integration role: Exposes all NLE element factories to GStreamer and initializes ghostpad debug category.
- Risks/study notes: Any failed `gst_element_register` aborts plugin init; rank is `GST_RANK_NONE` so autoplugging priority is low.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/plugins/nle/meson.build`
- Purpose: Build/install recipe for `gstnle` shared plugin.
- Important symbols/config: `nle_sources`, `nle_headers`, deps `[gst_dep, gstbase_dep]`, optional `gstvalidate_dep` adds `validate.c`.
- Dependencies: Meson variables from parent project (`ges_c_args`, `plugins_install_dir`, `plugin_sources`).
- Integration role: Produces installable plugin and wires source lists for docs.
- Risks/study notes: Behavior differs by `gstvalidate_dep` availability; ensure test expectations match build variant.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/plugins/nle/nle.h`
- Purpose: Aggregate internal include for NLE plugin types/components.
- Important symbols/config: Pulls in `nletypes.h`, object/composition/source/operation/uri-source/ghostpad headers.
- Dependencies: GStreamer base headers.
- Integration role: Common umbrella header used by most C units in this plugin.
- Risks/study notes: Include guard comment says `__GST_H__` while guard is `__NLE_H__` (cosmetic inconsistency).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/plugins/nle/nlecomposition.c`
- Purpose: Core timeline compositor (`NleComposition`) that manages NLE object stacks, seeks, relinking, and runtime updates.
- Important symbols/config:
  - `NleCompositionPrivate`: sorted object lists/hashes, pending add/remove queue, current stack tree, segment/seek state, task/action queue, seqnum tracking, flags (`drop-tags`, teardown/suppress flags).
  - Update reasons enum: initialize/commit/eos/seek.
  - Action scheduler: `_add_action*`, `_execute_actions`, task lifecycle (`_start_task/_pause_task/_stop_task`).
  - Stack lifecycle: `get_stack_list` → `get_clean_toplevel_stack` → `update_pipeline` → `_deactivate_stack`/`_relink_new_stack`/`_activate_new_stack`.
  - Event/probe path: `nle_composition_event_handler` + `ghost_event_probe_handler` rewrites/drops FLUSH/SEGMENT/STREAM_START/TAG/EOS by seqnum/state.
- Dependencies: `NleObject`, `NleOperation`, ghostpad helpers, GStreamer task/event/query/message APIs, GLib threading primitives.
- Integration role: Main orchestration engine for non-linear playback; computes active stack at each time range and maps upstream/downstream control events.
- Risks/study notes:
  - High concurrency complexity (task thread + object lock + action lock + pad probe callbacks); deadlock/race potential.
  - Heavy seqnum gating for flush/eos restart logic is correctness-critical.
  - Gaps in timeline are treated as errors (“application must fill them”).
  - Signal spelling is `commited` (legacy typo); keep API compatibility in mind.
  - Study entry points: `update_pipeline`, `seek_handling`, `nle_composition_change_state`, `ghost_event_probe_handler`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/plugins/nle/nlecomposition.h`
- Purpose: Public/internal type declaration for `NleComposition`.
- Important symbols/config: struct fields include `GstTask *task`, `GRecMutex task_rec_lock`, private pointer.
- Dependencies: `nleobject.h`, GStreamer types.
- Integration role: Defines subclass surface and utility lookup API `nle_find_object_in_bin_recurse`.
- Risks/study notes: Macro `NLE_IS_COMPOSITION_CLASS(obj)` uses `klass` token, likely typo in macro body.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/plugins/nle/nleghostpad.c`
- Purpose: Custom `GstGhostPad` subclass that translates seek/segment/query times between composition-time and media-time.
- Important symbols/config:
  - `NleGhostPad` stores original ghost/internal event/query function pointers.
  - Translation helpers: `nle_object_translate_incoming_seek`, `translate_outgoing_seek`, incoming/outgoing segment and position translators.
  - Interception hooks: `ghostpad_event_function/query_function`, `internalpad_event_function/query_function`.
  - Creation APIs: `nle_object_ghost_pad`, `_no_target`, `_set_target`.
- Dependencies: `NleObject` time conversion APIs; GstProxyPad/GhostPad internals.
- Integration role: Time-coordinate glue for all NLE object pads, enabling timeline semantics over wrapped elements.
- Risks/study notes:
  - Relies on internal proxy-pad behavior and stored original callbacks; sensitive to GStreamer internals.
  - Direction-specific translation paths are subtle (`SRC` vs `SINK`), especially with time effects.
  - `pending_seek` handling is minimal; inspect for stale-event corner cases if extending behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/plugins/nle/nleghostpad.h`
- Purpose: Declarations for ghostpad helper APIs.
- Important symbols/config: creation/removal/retarget APIs and seek translation API.
- Dependencies: `nletypes.h`, GStreamer.
- Integration role: Shared interface used by object/composition/source/operation implementations.
- Risks/study notes: Internal-only (`G_GNUC_INTERNAL`) API; cross-module ABI assumptions should stay local to plugin.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/plugins/nle/nleobject.c`
- Purpose: Abstract base class for all NLE elements; owns timing model, commit semantics, and common state handling.
- Important symbols/config:
  - Properties: `start`, `duration`, computed `stop`, `inpoint`, `priority`, `active`, `caps`, `expandable`, deprecated `media-duration-factor`.
  - Commit path: pending_* fields + `commit_needed`; `nle_object_commit()` and virtual `commit`.
  - Time conversion: `nle_object_to_media_time` and `nle_media_to_object_time`.
  - State hooks: `prepare`, `cleanup`, overridden `change_state`.
  - Message hook `nle_bin_handle_message` handles parent-query message and drops stream-collection messages.
- Dependencies: `nleghostpad`, optional `validate.c` init via `HAVE_GST_VALIDATE`.
- Integration role: Shared contract layer that composition/source/operation build on.
- Risks/study notes:
  - Property updates are staged until commit; callers must not assume immediate effect.
  - Time-effect assumptions are documented in code comments and must be respected by wrappers.
  - Deprecated property is accepted but ignored (warns if not 1.0).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/plugins/nle/nleobject.h`
- Purpose: Type/macro/struct definition for abstract `NleObject`.
- Important symbols/config: object flags (`SOURCE`, `OPERATION`, `EXPANDABLE`, `COMPOSITION`), direct-field accessor macros, virtual method table.
- Dependencies: GStreamer base types.
- Integration role: Central ABI for plugin-internal inheritance.
- Risks/study notes: Class-check macro uses `klass` token in macro body (`NLE_IS_OBJECT_CLASS`) which looks inconsistent/typo-prone.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/plugins/nle/nleoperation.c`
- Purpose: `NleOperation` wraps filter/effect/mixer elements and manages sink ghostpads.
- Important symbols/config:
  - `sinks` property controls requested sink count (`-1` means automatic).
  - `dynamicsinks`, `realsinks`, `sinks` list, controlled element pointer.
  - Pad management: `add_sink_pad`, `remove_sink_pad`, `synchronize_sinks`, request/release pad overrides.
  - Event behavior: seek events are broadcast to all children (`nle_object_seek_all_children`).
  - Signal: `input-priority-changed`.
- Dependencies: `NleObject`/ghostpad helpers, pad template inspection, request-pad APIs.
- Integration role: Internal node type for composition stack tree when effects/mixing are present.
- Risks/study notes:
  - Comment notes missing lock around `sinks` list; thread safety risk.
  - Dynamic/static sink detection and pad selection heuristics can fail with unusual element layouts.
  - Hard cleanup forcibly unlinks peers; verify state transitions around teardown.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/plugins/nle/nleoperation.h`
- Purpose: Declarations for `NleOperation`.
- Important symbols/config: struct fields for sink accounting and controlled element; exported helpers.
- Dependencies: `nleobject.h`.
- Integration role: Shared definition for composition relinking logic (`get_unlinked_sink_ghost_pad`, priority change signal helper).
- Risks/study notes:
  - Macro `NLE_IS_OPERATION_CLASS` uses `klass` token mismatch pattern.
  - Declares `nle_operation_update_base_time` but implementation is not visible in provided file set.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/plugins/nle/nlesource.c`
- Purpose: `NleSource` wraps a single source element and manages pad selection/linking plus initial seek behavior.
- Important symbols/config:
  - Private state: dynamic-pad signal handlers, ghosted/static pad refs, seek mutex/event, flush seqnum/probe, internal `identity` element.
  - `reverse` property (committed via overridden commit) toggles identity `single-segment`.
  - `prepare` links valid src pad and optionally installs blocking probe to inject initial seek when standalone.
  - Handles dynamic source pads via `pad-added`/`pad-removed` callbacks.
- Dependencies: `NleObject`/ghostpad APIs, `identity` element availability.
- Integration role: Leaf source container in composition stacks; provides reverse-playback wiring and controlled startup seek.
- Risks/study notes:
  - Probe/flush-seqnum logic is race-sensitive.
  - Assumes one controlled element at a time.
  - Behavior differs based on `in_composition` flag (standalone vs composition-managed).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/plugins/nle/nlesource.h`
- Purpose: Type declaration for `NleSource`.
- Important symbols/config: adds `reverse` and `pending_reverse`, controlled element pointer, private pointer.
- Dependencies: `nleobject.h`.
- Integration role: Base for concrete sources (e.g., URI source).
- Risks/study notes: Macro `NLE_IS_SOURCE_CLASS` has `klass` token mismatch pattern.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/plugins/nle/nletypes.h`
- Purpose: Forward declarations for all NLE core types.
- Important symbols/config: typedefs for object/composition/operation/source/uri-source classes.
- Dependencies: GLib.
- Integration role: Breaks include cycles and keeps headers lighter.
- Risks/study notes: Minimal risk; keep type names consistent with cast macros in concrete headers.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/plugins/nle/nleurisource.c`
- Purpose: `NleURISource` convenience source that internally uses `uridecodebin`.
- Important symbols/config:
  - `uri` property proxied to decodebin.
  - Internal bin with no-target ghost src; decodebin `pad-added` sets ghost target.
  - Sets `expose-all-streams=FALSE` to choose one stream.
  - `prepare` applies object caps to decodebin when caps are constrained.
- Dependencies: `NleSource` base class, `uridecodebin`.
- Integration role: High-level ingest element for file/URI media in NLE timelines.
- Risks/study notes:
  - Dynamic pad handling is simplistic (only `pad-added` path shown).
  - Stream selection behavior depends on decodebin/autoplugger decisions and caps constraints.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/plugins/nle/nleurisource.h`
- Purpose: Declarations for `NleURISource`.
- Important symbols/config: struct with `decodebin` and `uri` field.
- Dependencies: `nlesource.h`.
- Integration role: Header for URI-based source element type.
- Risks/study notes: Cast macro/class names use `NleURIsource` spelling while struct is `NleURISource` (case mismatch risk).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/plugins/nle/validate.c`
- Purpose: Optional GstValidate integration for scenario-driven mutation of NLE graphs.
- Important symbols/config:
  - Registers action type `nle-add-child`.
  - `_add_object` parses a bin description, finds target NLE object by name recursively, optionally auto-ghosts src/sink on bin children, and adds child.
  - Uses `REPORT_UNLESS` macro for structured error reporting.
- Dependencies: `gst-validate` APIs; compiled only when validate dependency is found.
- Integration role: Test/validation tooling hook, initialized from `nle_object_class_init` under `HAVE_GST_VALIDATE`.
- Risks/study notes:
  - Runtime action input (`desc`) can fail in many ways; error path is reported but not deeply recovered.
  - Recursive lookup helper is critical for nested compositions in test scenarios.

