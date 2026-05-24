# Research: sources/multimedia/wireplumber/tests/wp/component-loader.conf

Source group: `group-026398-d185770dd5ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/wireplumber/tests/wp/component-loader.c`
- **Purpose:** Unit-tests `wp_core_load_component()` behavior with a custom in-test component loader and plugin.
- **Important symbols/config:** `WpTestPlugin` (`enable` sets `WP_PLUGIN_FEATURE_ENABLED` or fails for name `"fail"`), `WpTestCompLoader` (`supports_type("test")`, async `load` via `GTask`, `history` tracking), tests `/wp/comploader/*`.
- **Dependencies:** `WpPlugin`, `WpComponentLoaderInterface`, `WpCore`, `WpTransition`, `WpBaseTestFixture`.
- **Integration role:** Verifies success path, failure propagation, feature flag activation, plugin non-registration on failure, and dependency-driven load ordering (with `component-loader.conf`).
- **Risks:** Assertions depend on exact load order and async loop sequencing; `"fail"` name is a hardcoded trigger.

### `sources/multimedia/wireplumber/tests/wp/component-loader.conf`
- **Purpose:** Test fixture config for component/profile dependency resolution.
- **Important symbols/config:** `wireplumber.profiles` (`test` inherits `test_inherited`), `wireplumber.components` with `requires`/`wants`/`before`/`after`, and `wireplumber.components.rules` using `merge` and `override`.
- **Dependencies:** Consumed by `component-loader.c` dependency test through `G_TEST_SRCDIR`.
- **Integration role:** Encodes DAG-like loading constraints and rule-based rewrites to validate resolver behavior.
- **Risks:** Expected ordering is intentionally strict; invalid placeholders (`INVALID`) are present to force rule correction paths.

### `sources/multimedia/wireplumber/tests/wp/conf.c`
- **Purpose:** Validates `WpConf` section loading and `WpSpaJson` parsing/merge/override semantics.
- **Important symbols/config:** `wp_conf_new_open`, `wp_conf_get_section`, tests for arrays/objects, merge (`section-merged`, `section-nested-merged`) and override behavior, `as-section` property mode.
- **Dependencies:** `WpConf`, `WpSpaJson`, GLib test framework.
- **Integration role:** Guards config parsing behavior used by higher-level features (components, settings, policies).
- **Risks:** Heavy value-by-value assertions can be brittle if formatting/merge implementation changes.

### `sources/multimedia/wireplumber/tests/wp/core.c`
- **Purpose:** Tests core connection lifecycle and clone independence.
- **Important symbols/config:** `WP_BASE_TEST_FLAG_DONT_CONNECT`, signal handlers for `"connected"`/`"disconnected"`, object-manager client tracking, `wp_core_clone`.
- **Dependencies:** `WpCore`, `WpObjectManager`, test server fixture.
- **Integration role:** Verifies disconnect handling when server dies vs explicit client disconnect, plus separate connection state for cloned cores.
- **Risks:** Event ordering assumptions around main-loop runs and object-manager population.

### `sources/multimedia/wireplumber/tests/wp/events.c`
- **Purpose:** Exercises event dispatcher ordering, dependency constraints, async hooks, and stop-processing semantics.
- **Important symbols/config:** `wp_simple_event_hook_new`, `wp_async_event_hook_new`, hook `before`/`after` arrays (including glob patterns), event priorities, `wp_event_stop_processing`.
- **Dependencies:** `WpEventDispatcher`, `WpEventHook`, `WpTransition`, base fixture.
- **Integration role:** Validates execution ordering logic across priority + dependency graph and async transition continuation.
- **Risks:** Sequence assertions are exact and sensitive to scheduler/order algorithm changes.

### `sources/multimedia/wireplumber/tests/wp/factory.c`
- **Purpose:** Simple enumeration test for `WpFactory` proxies.
- **Important symbols/config:** Object-manager interest in `WP_TYPE_FACTORY`; checks `PW_KEY_FACTORY_NAME == "client-node"`.
- **Dependencies:** `WpObjectManager`, `WpFactory`, PipeWire global properties.
- **Integration role:** Confirms factory globals are discovered and readable through proxy properties.
- **Risks:** Assumes `client-node` factory is present in test runtime.

### `sources/multimedia/wireplumber/tests/wp/json-utils.c`
- **Purpose:** Tests JSON rule matching and action application helpers.
- **Important symbols/config:** `wp_json_utils_match_rules_update_properties`, `wp_json_utils_match_rules`, callback-dispatched actions (`update-props`, `set-answer`, `generate-error`, `set-description`).
- **Dependencies:** `WpSpaJson`, `WpProperties`, WirePlumber library error domain.
- **Integration role:** Validates policy-rule execution, property mutation counts, null/deletion handling, and fail-fast error propagation.
- **Risks:** Behavior depends on rule ordering (later rule matching mutated state).

### `sources/multimedia/wireplumber/tests/wp/meson.build`
- **Purpose:** Registers wp test executables with common deps/env.
- **Important symbols/config:** `common_deps`, `G_TEST_SRCDIR`, `G_TEST_BUILDDIR`, `test()` entries.
- **Dependencies:** Meson, GLib/GIO/WirePlumber/PipeWire deps.
- **Integration role:** Central test-suite wiring; ensures fixture files are discoverable via env vars.
- **Risks:** Missing test registration here silently drops coverage in CI.

### `sources/multimedia/wireplumber/tests/wp/metadata.c`
- **Purpose:** End-to-end metadata sync test between exported impl and client proxy cores.
- **Important symbols/config:** `WP_BASE_TEST_FLAG_CLIENT_CORE`, `WpImplMetadata` export activation, iterators over `WpMetadataItem`, `"changed"` signals, `wp_metadata_find`.
- **Dependencies:** `WpMetadata`, `WpObjectManager`, async activation callbacks.
- **Integration role:** Verifies replication, bidirectional updates, typing (`string`, `Spa:Int`), and lifecycle removal propagation.
- **Risks:** Very stateful/event-count-driven; assumptions on iteration order and timing.

### `sources/multimedia/wireplumber/tests/wp/object-interest.c`
- **Purpose:** Comprehensive constraint engine tests for `WpObjectInterest`.
- **Important symbols/config:** Custom test GObject types with typed properties; verbs `= ! c ~ # + -`; PW/global property matching; validation-error matrix.
- **Dependencies:** `WpObjectInterest`, GLib GObject properties, constraint enums/verbs.
- **Integration role:** Defines expected matching semantics across type conversion, range/list/glob, presence/absence, and validation invariants.
- **Risks:** Floating-point exactness and permissive behavior around unknown properties can surprise downstream users.

### `sources/multimedia/wireplumber/tests/wp/object-manager.c`
- **Purpose:** Tests object-manager filtering and safe mutation during iteration.
- **Important symbols/config:** `test_om_interest_on_pw_props` (global + runtime property constraints), `test_om_iterate_remove` (remove matching session items while iterating).
- **Dependencies:** `WpObjectManager`, `WpSessionItem`, test server modules (`adapter`, `audiotestsrc`).
- **Integration role:** Confirms constraint matching across property namespaces and iterator robustness under removals.
- **Risks:** External module availability may skip test; mutation-in-iteration behavior is sensitive.

### `sources/multimedia/wireplumber/tests/wp/properties.c`
- **Purpose:** Verifies `WpProperties` ownership/wrapping/copying and basic map operations.
- **Important symbols/config:** `new_wrap_dict` vs `new_copy_dict`, `new_wrap` vs `new_take`, `to_pw_properties`, iterator over `WpPropertiesItem`.
- **Dependencies:** PipeWire `pw_properties` + `spa_dict`, WirePlumber wrappers.
- **Integration role:** Guards conversion/ownership contracts used across most APIs.
- **Risks:** Iterator order assumptions; ownership semantics are subtle and easy to misuse outside tests.

### `sources/multimedia/wireplumber/tests/wp/proxy.c`
- **Purpose:** Tests proxy activation, PipeWire object inspection, and error paths.
- **Important symbols/config:** client proxy basic binding; node creation from factory; `get_native_info`, `get_param_info`, async `enum_params`; expected failures in link activation and enum unknown param.
- **Dependencies:** `WpProxy`, `WpPipewireObject`, `WpNode`, server modules (`adapter`, `link-factory`, `audiotestsrc`).
- **Integration role:** Validates minimal-feature activation and metadata/param APIs over live PipeWire objects.
- **Risks:** Environment-dependent factories/modules; async tests can be timing-sensitive.

### `sources/multimedia/wireplumber/tests/wp/session-item.c`
- **Purpose:** Tests `WpSessionItem` subclass lifecycle: configure, activate/export, failure handling, reset, registration/removal.
- **Important symbols/config:** `TestSiDummy` with async `enable_active`/`enable_exported` via `wp_core_idle_add`; `fail` property drives transition errors; object-manager lookup by exported properties.
- **Dependencies:** `WpSessionItem`, `WpTransition`, `WpObjectManager`, base fixture with client core.
- **Integration role:** Confirms feature-state transitions and registry visibility semantics for session items.
- **Risks:** `sscanf("%u", &self->fail)` on boolean config is permissive; file begins with BOM (can be tooling-sensitive).

### `sources/multimedia/wireplumber/tests/wp/settings.c`
- **Purpose:** Full-stack settings tests backed by metadata + schema + persistent metadata.
- **Important symbols/config:** Parses `wireplumber.settings` and `wireplumber.settings.schema` from config; activates `WpSettings`; tests get/set/save/reset/delete (single/all), type validation (bool/int/float/string/array/object), subscription callbacks.
- **Dependencies:** `WpSettings`, `WpSettingsSpec`, `WpImplMetadata`, `WpSpaJson`, config fixture.
- **Integration role:** Verifies runtime settings model, schema enforcement, persistence mechanics, and notification API.
- **Risks:** Large monolithic test with shared mutable callback state; typo in function name (`test_subscribe_unsibscribe`) is harmless but noisy.

### `sources/multimedia/wireplumber/tests/wp/spa-json.c`
- **Purpose:** Extensive coverage of `WpSpaJson` constructors, parsers, builders, iterators, ownership, and relaxed SPA syntax handling.
- **Important symbols/config:** `WpSpaJsonBuilder`, `WpSpaJsonParser` (array/object/undefined), nested iteration, `ensure_unique_owner`, `to_string`.
- **Dependencies:** `WpSpaJson` API, iterators, GLib tests.
- **Integration role:** Core validation for data representation used by config, settings, and rule systems.
- **Risks:** Many assertions depend on exact serialized formatting/spacing; file starts with BOM (tooling edge case).

