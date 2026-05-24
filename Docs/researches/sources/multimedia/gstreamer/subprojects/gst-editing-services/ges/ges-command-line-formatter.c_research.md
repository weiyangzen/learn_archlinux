# Research: sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-command-line-formatter.c

Source group: `group-023977-deda21ca0590`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-clip.c`
- **Purpose**: Implements `GESClip` behavior as a specialized `GESContainer` that keeps clip/child timing aligned, manages core track elements vs top effects, and enforces timeline-valid edits.
- **Important symbols/config**:
  - `GESClipPrivate` state flags (`setting_*`, `prevent_*`, `allow_any_*`) prevent re-entrant updates and temporary rule bypass during internal moves.
  - `duration-limit` machinery (`DurationLimitData`, `_calculate_duration_limit`, `_update_duration_limit`) computes clip max playable duration from child in-point/max-duration/active/track/time-effects.
  - Child property sync callbacks (`_child_property_changed_cb`, `_child_time_property_changed_cb`) drive reactive recomputation.
  - Core/top-effect constraints via `_IS_CORE_CHILD`, `_IS_TOP_EFFECT`, track checks (`_find_core_in_track`, `_track_contains_non_core`).
  - Editing/copy/group APIs: split (`ges_clip_split_full`), add/remove/reorder top effects, add child to specific track, group/ungroup transfer helpers.
- **Dependencies**: Deep coupling to `GESTimelineElement`, `GESContainer`, `GESTrackElement`, `GESBaseEffect`, timeline tree helpers (`timeline_tree_*`), layer/track APIs, and extractable/asset APIs.
- **Integration role**: Central policy layer between user-facing clip operations and lower-level track elements/timeline constraints; many higher-level editing features depend on these invariants.
- **Risks**:
  - Complex state flag choreography can hide ordering bugs or missed recomputation.
  - Duration-limit math with time effects is subtle; edge cases around invalid times, inactive elements, and cross-track consistency are high risk.
  - Uses deprecated/non-MT-safe access pattern (`GES_CONTAINER_CHILDREN`) internally; correctness depends on external timeline locking discipline.
- **Study notes**:
  - Trace one full path: property change on a child -> callbacks -> duration-limit/outpoint updates -> possible auto-trim.
  - Review split/group/transfer paths for atomicity and rollback behavior on partial failure.
  - Cross-check time conversion formulas against `GESBaseEffect` contracts (source_to_sink vs sink_to_source reversibility).

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-clip.h`
- **Purpose**: Public API and class contract for `GESClip`.
- **Important symbols/config**:
  - `GESClipClass` extensibility points: `create_track_element`, `create_track_elements`, and `GES_CLIP_CLASS_CAN_ADD_EFFECTS`.
  - Public APIs for track-element management, layer movement, effects stack operations, splitting, and time conversion.
  - MT-safety/deprecation transitions (`*_full` variants, deprecated old APIs).
- **Dependencies**: Exposes types from timeline/container/track/effect ecosystem; consumers must include GES/GStreamer object model expectations.
- **Integration role**: Defines subclass responsibilities and stable ABI surface used by clip subclasses and application code.
- **Risks**:
  - Mixed legacy + new API can cause ownership/threading mistakes if callers use deprecated methods.
  - Effect APIs depend on class flag support; misuse can fail at runtime.
- **Study notes**:
  - For subclassing, map which method to implement (`create_track_element` vs `create_track_elements`).
  - For app usage, prefer `*_full` APIs and check return ownership annotations carefully.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-command-line-formatter.c`
- **Purpose**: Parses/executes `ges:` command-line timeline descriptions and serializes timelines back into command-line form.
- **Important symbols/config**:
  - `options[]` table defines commands (`clip`, `effect`, `test-clip`, `title`, `track`, `keyframes`, `set-`) and property mappings.
  - `_cleanup_fields` normalizes short/long property names and performs type conversion (`_convert_to_clocktime`).
  - `_load` parses structures then dispatches by option callback; `_can_load` validates URI/parse viability.
  - Serialization helpers: `_sanitize_argument`, `_serialize_object_properties`, `_serialize_clip_effects`, `ges_command_line_formatter_get_timeline_uri`.
- **Dependencies**: `GESFormatter` interface, structure parser/lexer (`ges-parse-lex`), structured action helpers (`_ges_add_clip_from_struct`, `_ges_set_child_property_from_struct`, etc.), timeline/layer/track APIs.
- **Integration role**: Bridge between CLI tooling (`ges-launch`) and runtime timeline graph manipulation.
- **Risks**:
  - `_can_load` scheme check appears inverted (`if (!g_strcmp0 (scheme, "ges:"))` logs “Wrong scheme”); likely rejects valid `ges:` URIs.
  - `ges_command_line_formatter_get_timeline_uri` has unreachable code after early `return`, suggesting stale/unfinished refactor.
  - Property serialization/deserialization has many implicit conversions; malformed inputs can fail late.
- **Study notes**:
  - Verify parser grammar expectations for quoting/frame syntax (`f...` timestamps).
  - Add tests around URI scheme acceptance and round-trip serialization parity.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-command-line-formatter.h`
- **Purpose**: Public declaration for command-line formatter type and helper APIs.
- **Important symbols/config**:
  - Declares `GESCommandLineFormatter` GType.
  - Exposes `ges_command_line_formatter_get_help` and `ges_command_line_formatter_get_timeline_uri`.
- **Dependencies**: Inherits `GESFormatter`; used by tooling or apps that want textual timeline descriptions.
- **Integration role**: Thin public entry point to the parser/serializer implementation in `.c`.
- **Risks**:
  - API surface is small; main risk is behavior drift if `.c` parser/serializer changes without matching docs/tests.
- **Study notes**:
  - Treat this as stable facade; behavior details are implementation-driven in `.c`.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-container.c`
- **Purpose**: Implements `GESContainer` base class for timeline elements that control child elements and propagate timing/child-property behavior.
- **Important symbols/config**:
  - `ChildMapping` tracks per-child start/duration offsets and signal handlers.
  - Child lifecycle APIs (`ges_container_add/remove`) with notify freeze/thaw, parent assignment, mapping bookkeeping, and signal emission.
  - Temporal sync callbacks (`_child_start_changed_cb`, `_child_duration_changed_cb`) driven by `GESChildrenControlMode`.
  - Grouping/ungrouping dispatch uses subclass virtuals and grouping priority ordering.
- **Dependencies**: Core `GESTimelineElement` locking/property model, GLib signals/hash/list, subclass hooks (`add_child/remove_child/group/ungroup`).
- **Integration role**: Foundational coordination layer used by clips/groups; provides common child control semantics and property forwarding.
- **Risks**:
  - Complex signal/notify ordering during add/remove can cause subtle re-entrancy issues.
  - Grouping behavior depends on subclass virtual contracts; partial failures could leave temporary inconsistencies if not handled carefully upstream.
  - Deprecated direct child-list macro usage elsewhere can bypass safer getter semantics.
- **Study notes**:
  - Focus on `children_control_mode` transitions to understand when container vs child is authoritative.
  - Audit add/remove paths with failure injection (e.g., subclass `add_child` failures).

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-container.h`
- **Purpose**: Public/semipublic API contract for `GESContainer`.
- **Important symbols/config**:
  - Declares `GESChildrenControlMode` for subclasses.
  - Exposes child management, grouping/ungrouping, and height access.
  - Documents MT-safety shift: `GES_CONTAINER_HEIGHT` now function-backed; `GES_CONTAINER_CHILDREN` deprecated.
- **Dependencies**: Base timeline element and track/type declarations.
- **Integration role**: Shared contract for all container-like timeline elements (`GESClip`, `GESGroup`, etc.).
- **Risks**:
  - Direct struct fields/macros still visible for compatibility, so consumers may continue unsafe patterns.
  - Deprecated edit API (`ges_container_edit`) can mislead new code paths.
- **Study notes**:
  - Prefer function APIs (`ges_container_get_children`, `ges_timeline_element_edit`) in new code.
  - For subclass work, align with virtual method expectations and control-mode semantics.

