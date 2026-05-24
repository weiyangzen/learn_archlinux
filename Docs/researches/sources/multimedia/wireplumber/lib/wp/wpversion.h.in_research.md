# Research: sources/multimedia/wireplumber/lib/wp/wpversion.h.in

Source group: `group-026361-af320556f582`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/wireplumber/lib/wp/spa-pod.c`
- **Purpose:** Implements `WpSpaPod`, `WpSpaPodBuilder`, and `WpSpaPodParser` as WirePlumber wrappers over PipeWire SPA PODs, adding ownership/refcount semantics, typed constructors/getters/setters, varargs builder/parser helpers, filtering/fixation, and iteration.
- **Important symbols/config:** `FLAG_NO_OWNERSHIP`, `FLAG_CONSTANT`, `WpSpaPodType` (`REGULAR/PROPERTY/CONTROL`), `WP_SPA_POD_BUILDER_REALLOC_STEP_SIZE`, builder overflow callback, object-property key fallback buffer (`id-%08x`).
- **Dependencies:** GLib (`g_ref_count`, rc boxes, `GValue`, boxed types), SPA pod APIs (`builder/parser/filter`), WirePlumber type/id table helpers (`spa-type.*`), WirePlumber iterator API.
- **Integration role:** Core serialization/deserialization layer for SPA data across WirePlumber APIs and bindings; used to construct/inspect format objects, sequences, metadata-like structures, and interoperability with native `struct spa_pod *`.
- **Risks/edge cases:**
  - Non-owning wrappers (`new_wrap`) can dangle if backing SPA memory lifetime is shorter than wrapper use.
  - `FLAG_CONSTANT` blocks setters, but callers can still obtain mutable wrappers elsewhere; ownership discipline is required.
  - Varargs format mini-language in `builder_add_valist` / `parser_get_valist` is powerful but fragile (format/key mismatches fail at runtime).
  - Iterator returns raw pointers (`G_TYPE_POINTER`) for array/choice elements; consumers must know child layout/size externally.
  - `wp_spa_pod_filter` uses stack builder buffer; relies on SPA filter building within available/realloc logic path.
- **Study notes:** Focus on lifecycle patterns (`wrap` vs `copy` vs `ensure_unique_owner`), object/sequence special handling (`PROPERTY`/`CONTROL` pseudo-types), and custom varargs tokens (`K`, `?`, choice prefixes).

## FILE: `sources/multimedia/wireplumber/lib/wp/spa-pod.h`
- **Purpose:** Public API surface for SPA POD wrappers/builders/parsers and pod iterator/fixate/filter helpers.
- **Important symbols/config:** `WP_TYPE_SPA_POD`, `WP_TYPE_SPA_POD_BUILDER`, `WP_TYPE_SPA_POD_PARSER`; constructor/getter/setter families; varargs APIs with `G_GNUC_NULL_TERMINATED`; autoptr cleanup macros.
- **Dependencies:** `gio/gio.h`, WirePlumber `defs.h`, `iterator.h`, `spa-type.h`.
- **Integration role:** Primary contract consumed by other WirePlumber modules and language bindings for typed POD IO.
- **Risks:** API breadth is high; misuse of varargs formats or ownership transfer annotations can cause subtle runtime bugs.
- **Study notes:** Keep this header as canonical reference for callable surface and ownership semantics.

## FILE: `sources/multimedia/wireplumber/lib/wp/spa-type.c`
- **Purpose:** Implements SPA type/id-table introspection and lookup utilities, plus dynamic type/id-table registration.
- **Important symbols/config:** `static_id_tables`, `_spa_type_find_by_name`, `wp_spa_type_*`, `wp_spa_id_table_*`, `wp_spa_id_value_*`, dynamic registries `extra_types`/`extra_id_tables`, vendor range base `0x03000000`.
- **Dependencies:** SPA type/debug tables (`spa/utils/type-info.h`, `spa/debug/types.h`), PipeWire headers, GLib arrays/iterators, WirePlumber iterator API.
- **Integration role:** Shared type metadata backbone for `spa-pod` parsing/building and object field/id resolution by short/full names.
- **Risks/edge cases:**
  - Dynamic registration stores raw pointers; caller must keep names/value arrays alive until deinit.
  - Global mutable registries are process-wide; initialization/deinitialization ordering matters.
  - Lookup behavior differs between full SPA types and enum/object-field tables; wrong table names quietly resolve to `NULL`.
- **Study notes:** Distinguish “type” vs “id value table”; object-field value typing via `wp_spa_id_value_get_value_type` is key for generic tooling.

## FILE: `sources/multimedia/wireplumber/lib/wp/spa-type.h`
- **Purpose:** Public declarations for SPA type/id-table/id-value APIs and dynamic registration.
- **Important symbols/config:** `WpSpaType` (`guint32`), `WpSpaIdTable`/`WpSpaIdValue` as opaque pointers, `WP_SPA_TYPE_INVALID`, dynamic registration functions.
- **Dependencies:** WirePlumber `defs.h`, `iterator.h`.
- **Integration role:** Stable type-system API contract used across WirePlumber library and plugins.
- **Risks:** Opaque-pointer model is efficient but unsafe if callers assume struct layout or lifetime guarantees.
- **Study notes:** Header is compact; pair with `spa-type.c` to understand semantics of each lookup helper.

## FILE: `sources/multimedia/wireplumber/lib/wp/state.c`
- **Purpose:** Implements file-backed state persistence (`WpState`) and metadata-backed synchronized state (`WpStateMetadata`) with delayed-save debouncing.
- **Important symbols/config:** `DEFAULT_TIMEOUT_MS=1000`, custom escape/compress mapping for keys (`\s`, `\e`, `\o`, `\c`, `\\`), state path under `XDG_STATE_HOME` or `~/.local/state/wireplumber`.
- **Dependencies:** GLib/GObject, key files (`GKeyFile`), WirePlumber `WpProperties`, `WpCore`, `WpObject` activation/transition framework, `WpImplMetadata`.
- **Integration role:** Persists runtime/session key-value state and bridges persisted state into live metadata objects that emit/consume metadata changes.
- **Risks/edge cases:**
  - Save-after-timeout keeps a ref to `WpProperties` without deep copy; in-place mutations before timeout affect persisted result.
  - File IO failures are mostly logged; load path intentionally degrades to empty state (silent recovery behavior).
  - Custom key escaping must stay symmetric; unknown escape patterns in file may round-trip unexpectedly.
  - `wp_state_metadata_clear`/set/get are no-ops when feature not loaded; callers must activate/check features.
- **Study notes:** Track two layers separately: plain file state (`WpState`) vs activated metadata mirror (`WpStateMetadata`).

## FILE: `sources/multimedia/wireplumber/lib/wp/state.h`
- **Purpose:** Public API for `WpState` and `WpStateMetadata`.
- **Important symbols/config:** `WP_STATE_METADATA_LOADED` feature flag; constructors/get/set/clear APIs; timeout-based save API.
- **Dependencies:** `properties.h`, `core.h`, `WpObject` inheritance via declarations.
- **Integration role:** Entry point for components needing durable key-value state or metadata-backed persistence.
- **Risks:** Feature-gated behavior can lead to silent no-op if activation lifecycle is skipped.
- **Study notes:** Use in tandem with object activation flow for `WpStateMetadata`.

## FILE: `sources/multimedia/wireplumber/lib/wp/transition.c`
- **Purpose:** Implements `WpTransition`, an async-result-compatible state-machine task primitive for multi-step asynchronous operations.
- **Important symbols/config:** private fields (`started/completed/finished/step/error`), `completed` property, `wp_transition_advance`, `wp_transition_return_error`, `wp_transition_finish`, async-result interface hooks.
- **Dependencies:** GLib/GObject/GIO async primitives (`GAsyncResult`, `GCancellable`, `GClosure`), WirePlumber error/log domains.
- **Integration role:** Foundation for feature activation and other staged async flows across WirePlumber objects.
- **Risks/edge cases:**
  - `wp_transition_new_closure` checks `G_IS_OBJECT(source_object)` although docs say nullable; passing `NULL` may fail unexpectedly.
  - Transition auto-unrefs itself after callback; retaining references requires explicit ref.
  - `finish` enforces strict invariants (started/completed/once), turning misuse into explicit errors.
  - Progress depends on explicit `wp_transition_advance` calls from async callbacks; missed advance stalls state machine.
- **Study notes:** Understand callback lifecycle and error path (`STEP_ERROR` executes rollback step once, then returns).

## FILE: `sources/multimedia/wireplumber/lib/wp/transition.h`
- **Purpose:** Public API and subclass contract for transition state machines.
- **Important symbols/config:** `WpTransitionStep` (`NONE`, `ERROR`, `CUSTOM_START`), virtuals `get_next_step` / `execute_step`, creation/data/tag/result APIs.
- **Dependencies:** `gio/gio.h`, WirePlumber `defs.h`.
- **Integration role:** Defines how subsystem-specific transitions plug into common async orchestration.
- **Risks:** Incorrect subclass step logic can deadlock or trigger invariant errors at `finish`.
- **Study notes:** Treat as contract: `get_next_step` decides progression, `execute_step` performs work, caller advances.

## FILE: `sources/multimedia/wireplumber/lib/wp/wp.c`
- **Purpose:** Library bootstrap and version query implementation.
- **Important symbols/config:** `wp_init(WpInitFlags)`, optional `pw_init`, optional SPA dynamic type init, gettext domain setup, `g_type_ensure` for proxy subclasses, version getters.
- **Dependencies:** PipeWire core init, WirePlumber logging/type system, gettext, generated build dirs/version macros.
- **Integration role:** Central one-time initialization entrypoint ensuring logging, runtime type registry, and proxy class availability.
- **Risks:** Global side effects and init ordering matter; flags determine partial initialization behavior.
- **Study notes:** For embedding, choose `WpInitFlags` carefully to avoid double-initialization conflicts with external PipeWire setup.

## FILE: `sources/multimedia/wireplumber/lib/wp/wp.h`
- **Purpose:** Umbrella public header aggregating most WirePlumber APIs and defining init flags.
- **Important symbols/config:** `WpInitFlags` (`PIPEWIRE`, `SPA_TYPES`, `SET_PW_LOG`, `SET_GLIB_LOG`, `ALL`), `wp_init`, version getters.
- **Dependencies:** Broad include set across the library (`core`, `object`, `spa-*`, `state`, `transition`, etc.).
- **Integration role:** Single include for application/plugin consumers.
- **Risks:** Heavy include surface can increase compile coupling; flag misuse changes global logging/init behavior.
- **Study notes:** Prefer module-specific headers in low-level code; use umbrella in app-level code.

## FILE: `sources/multimedia/wireplumber/lib/wp/wpversion.h.in`
- **Purpose:** Build-time template for version macros.
- **Important symbols/config:** `WIREPLUMBER_VERSION`, `WIREPLUMBER_API_VERSION` placeholders (`@version@`, `@api_version@`).
- **Dependencies:** Build system substitution (Meson/autotools pipeline).
- **Integration role:** Feeds `wp_get_library_version()` and API compatibility reporting.
- **Risks:** Incorrect substitution during packaging/build would misreport runtime/library API versions.
- **Study notes:** Verify generated `wpversion.h` when debugging version mismatch issues.

