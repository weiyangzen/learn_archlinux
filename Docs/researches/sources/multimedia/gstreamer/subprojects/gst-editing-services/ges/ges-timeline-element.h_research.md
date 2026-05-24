# Research: sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-timeline-element.h

Source group: `group-023981-400f6fce8208`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `ges-timeline-element.c`
**Purpose**
- Implements `GESTimelineElement`, the core time-bounded base object in GES (start/in-point/duration/max-duration/priority/name/timeline/parent), including property plumbing, edit entry points, child-property forwarding, copy/paste hooks, and thread-safety behavior.

**Important symbols/configuration**
- Locking model: `_timeline_element_lock/_unlock`, `_LOCK/_UNLOCK`, `timeline_lock` (`GMutex`) + `api_lock` (`GRecMutex`).
- GObject properties: `parent`, `timeline`, `start`, `in-point`, `duration`, `max-duration`, `priority` (deprecated semantics), `name`, `serialize`.
- Signals: `deep-notify`, `child-property-added`, `child-property-removed`.
- Child-property registry: `ChildPropSpec`, `_find_child_prop`, `_lookup_child`, `ges_timeline_element_add/remove_child_property[_full]`, `set/get_child_property*`.
- Editing APIs: `ges_timeline_element_set_*`, `ges_timeline_element_edit[_full]`, `ripple/roll/trim` wrappers.
- Copy/paste path: `ges_timeline_element_copy(deep)` with `deep_copy` vfunc and one-shot `ges_timeline_element_paste`.
- Name generation: `_set_name` with global `object_name_counts`.

**Dependencies**
- GObject/GStreamer core (`GInitiallyUnowned`, `GParamSpec`, `GValue`, `gst_object_ref/unref`).
- GES internals and collaborators: timeline add/remove/edit functions, clip time conversion helpers, extractable/meta-container interfaces.
- Relies on subclass vfuncs for real behavior (`set_start`, `set_duration`, `paste`, `get_track_types`, etc.).

**Integration role**
- Public façade for timeline element state changes; delegates topology/overlap legality to timeline/timeline-tree logic.
- Bridge between user-facing editing/property API and subclass-specific implementation details.
- Central child-property exposure point for wrapped/internal objects.

**Risks**
- Multiple inline `FIXME` markers indicate known edge cases (name uniqueness, rename/re-add logic, notify duplication, odd ref-sink behavior in `set_parent` error paths).
- Name allocation is process-global (`object_name_counts`), not timeline-scoped; uniqueness is best-effort.
- Locking is subtle: timeline-present elements lock timeline mutex, orphan elements lock local recursive mutex; misuse in subclasses can deadlock or race.
- Some behavior depends on deprecated macros/fields still being read directly in other modules.

**Study notes**
- Track how `GES_TIMELINE_ELEMENT_BEING_EDITED` prevents recursive edit reentry.
- Follow `set_*` flow: validation -> timeline redirect/edit mode -> vfunc -> field update + notify.
- Child-property system is effectively a secondary reflection layer; important for effect/source parameter automation and UI property routing.

---

## `ges-timeline-element.h`
**Purpose**
- Declares `GESTimelineElement` ABI/API, convenience macros, public methods, and subclass vtable contract.

**Important symbols/configuration**
- Type/macro API: `GES_DECLARE_TYPE`, timing/property macros, layer-priority constants.
- MT-safety migration notes: macros like `GES_TIMELINE_ELEMENT_START` now call getters; direct pointer macros (`PARENT`, `TIMELINE`, `NAME`) marked deprecated for MT safety.
- Public struct fields remain visible (legacy ABI), but guidance says read-mostly and notify on writes.
- Vfunc contract in `GESTimelineElementClass`: setters, edit-mode overrides, deep copy/paste hooks, child-property hooks, layer priority, natural framerate.

**Dependencies**
- `glib-object.h`, `gst/gst.h`, `ges-enums.h`, `ges-types.h`.
- Contract depends on timeline, clip, track element, and layer behavior defined elsewhere.

**Integration role**
- Defines what subclasses must override and what callers may rely on.
- Serves as compatibility boundary while moving callers away from direct field/macros toward locked getters/setters.

**Risks**
- Public struct fields plus deprecated direct-access macros increase chance of external unsynchronized access.
- Doc comments mention tri-state setter semantics (`FALSE/TRUE/-1`) while function signatures are boolean, so behavior relies on convention and implementation nuance.

**Study notes**
- Compare each exported function to `.c` implementation to see which ones lock and which rely on upstream locks.
- For subclassing, map required vfuncs for correct move/trim/ripple semantics and child-property behavior.

---

## `ges-timeline-tree.c`
**Purpose**
- Implements timeline edit engine over a `GNode` hierarchy of timeline elements: tracking tree structure, computing legal edits (move/trim/ripple/roll), snapping, overlap validation, transition auto-creation, and duration/layer activity updates.

**Important symbols/configuration**
- Core edit state structs: `EditData`, `PositionData`, `SnappedPosition`, `TreeIterationData`.
- Edit modes internal enum: `EDIT_MOVE`, `EDIT_TRIM_START`, `EDIT_TRIM_END`, `EDIT_TRIM_INPOINT_ONLY`.
- Safety math helpers: `_clock_time_plus/minus/minus_diff`, overflow/underflow handling.
- Snapping pipeline: `timeline_tree_snap`, `find_snap`, marker-based snapping via `GESMarkerList` with `GES_MARKER_FLAG_SNAPPABLE`.
- Overlap validation: `check_overlap_with_element`, full-overlap/triple-overlap error generation per track+layer.
- Edit staging pipeline:
  - Build edit table (`add_element_edit`)
  - Expand to moving track elements
  - Apply offsets/layer shifts
  - Compute concrete start/duration/in-point/layer values
  - Validate overlaps
  - Execute edits with transition/control-source freezing
- Group handling: group edits translated into clip-level edits (`replace_group_with_clip_edits`), including non-core child in-point adjustments.
- Post-edit maintenance: auto transitions, timeline duration recompute.

**Dependencies**
- Heavy coupling to `GESTimeline`, `GESClip`, `GESTrackElement`, `GESLayer`, marker/meta APIs, and auto-transition APIs.
- Uses direct field/macro access (`element->start`, `parent`, deprecated macros) in many hot paths.

**Integration role**
- This is the policy/mechanics core behind `ges_timeline_element_edit` behavior.
- Encodes timeline validity constraints (no invalid overlaps, no negative times/layers, internal-content bounds) before mutating objects.
- Coordinates user-visible snapping and transition generation side effects.

**Risks**
- Complex multi-phase mutable state across hash tables/lists; high bug surface for partial-failure paths.
- Direct field access mixed with newer MT-safe APIs may cause concurrency consistency issues if called outside expected locks.
- Group-to-clip expansion and special cases (`EDIT_TRIM_INPOINT_ONLY`) are nuanced and easy to regress.
- Transition/layer logic depends on assumptions about layer gaps and auto-transition toggles.

**Study notes**
- Read in control-flow order: `timeline_tree_* (move/trim/ripple/roll)` -> snap -> set edit values -> overlap check -> perform edits.
- Focus on error constructors to understand user-facing failure reasons.
- Validate mental model with edge cases: negative offset, layer shift into gaps, clip duration-limit break, triple-overlap scenarios.

---

## `ges-timeline-tree.h`
**Purpose**
- Declares timeline-tree operations and cross-module hooks used by timeline editing and transition management.

**Important symbols/configuration**
- Public edit entry points: `timeline_tree_move`, `trim`, `ripple`, `roll`, `can_move_element`.
- Tracking lifecycle: `timeline_tree_track_element`, `timeline_tree_stop_tracking_element`.
- Transition APIs and callback typedef: `GESTreeGetAutoTransitionFunc`, create/find transition hooks.
- Timeline maintenance helpers: `timeline_tree_get_duration`, `timeline_update_duration`, `reset_layer_active`, `set_smart_rendering`.
- Debug bootstrap: `timeline_tree_init_debug`, `timeline_tree_debug`.

**Dependencies**
- Includes `<ges/ges.h>` and `ges-auto-transition.h`.
- Exposes internals-like functions shared across timeline implementation units.

**Integration role**
- Contract surface between timeline core and tree-based edit engine.
- Enables pluggable auto-transition lookup/creation behavior via callback.

**Risks**
- Header exposes many non-namespaced helper functions that look semi-internal; misuse outside intended call graph can bypass invariants.
- API consumers must coordinate locking and object lifetime; header itself does not enforce usage constraints.

**Study notes**
- Pair each declaration with implementation in `ges-timeline-tree.c` to map required preconditions.
- Useful starting point for understanding where timeline edit requests are ultimately executed.

