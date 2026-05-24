# Research: sources/desktop/mutter/src/tests/clutter/accessibility/cally-atkeditabletext-example.c

Source group: `group-011659-0b81e8da191f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/tests/clutter/accessibility/cally-atkcomponent-example.c`
- Purpose: Minimal Clutter scene to exercise ATK component geometry reporting (positions/sizes/depth) via Cally accessibility objects.
- Important symbols/config:
  - Macros: `WIDTH`, `HEIGHT`, `SIZE`, `DEPTH`.
  - Uses a nested actor chain `group[0..3]` plus `button4` to validate relative coordinate computation through parent transforms.
  - `button3` sets `z` via `clutter_actor_set_z_position(..., DEPTH)`.
- Dependencies:
  - Clutter test harness (`clutter_test_get_stage`, `clutter_test_main`, `clutter_test_quit`).
  - Local helper `cally_util_a11y_init()` for bridge loading/a11y setup.
- Integration role: Sanity test/example in accessibility test suite; verifies scene graph configurations likely to stress ATK component extents and hierarchy mapping.
- Risks:
  - No explicit assertions; behavior validated mostly by manual inspection/tooling.
  - Hardcoded dimensions and ordering can hide regressions unless external AT tools are used.
- Study notes:
  - Good reference for parent-relative positioning edge cases.
  - Useful for debugging ATK `Component` extents in nested/depth scenarios.

## `sources/desktop/mutter/src/tests/clutter/accessibility/cally-atkeditabletext-example.c`
- Purpose: Interactive example for `AtkEditableText` operations on `ClutterText` (set/delete/insert, activation toggling, cursor inspection).
- Important symbols/config:
  - Globals: `text_actor`, `text_editable_actor`.
  - Core probes: `test_atk_text()` and button callbacks (`set_text_press_cb`, `delete_text_press_cb`, `insert_text_press_cb`, etc.).
  - Explicit note that copy/paste/cut are “not implemented in cally” but invoked for API-call coverage.
- Dependencies:
  - ATK (`atk_editable_text_*`, `atk_gobject_accessible_for_object`).
  - Clutter + clutter-pango text actors and input events.
  - `cally-examples-util.h` initialization helper.
- Integration role: Demonstrates and smoke-tests editable text accessibility path with UI-triggered mutations and activation signal wiring.
- Risks:
  - Casts `AtkObject` to `AtkEditableText` with limited runtime guard (checks only in one function).
  - Mostly print/callback behavior, no automated pass/fail criteria.
  - Relies on focus/reactive state and fonts availability.
- Study notes:
  - Shows practical ATK editing API usage against Clutter’s accessible wrapper.
  - Helpful for tracing whether text mutations propagate through accessibility layer.

## `sources/desktop/mutter/src/tests/clutter/accessibility/cally-atkevents-example.c`
- Purpose: Exercises ATK key/global event listener registration/removal APIs.
- Important symbols/config:
  - `Data` struct used to distinguish listener instances.
  - `atk_key_listener()` prints keyval + attached data.
  - `window_event_listener()` introspects signal name via `GSignalInvocationHint`.
  - Registers/removes listener IDs (`id_1`, `id_2`, `id_3`) to test lifecycle behavior.
  - Global events subscribed: `AtkWindow:create/destroy/activate/deactivate`.
- Dependencies:
  - ATK listener APIs (`atk_add/remove_key_event_listener`, `atk_add_global_event_listener`).
  - Clutter stage/test loop.
  - Requires successful `cally_util_a11y_init()`; otherwise hard-fails with `g_error`.
- Integration role: Validation sample for event plumbing between Cally/ATK bridge and Clutter app lifecycle/input.
- Risks:
  - No cleanup for global listeners in sample.
  - Event callback assumes first param is `AtkObject` for subscribed signal types.
  - Uses two stages; behavior may vary by backend/windowing environment.
- Study notes:
  - Useful for understanding old-style ATK global event hooks and listener ID management.
  - Good starting point when diagnosing missing key snoop or window event emission.

## `sources/desktop/mutter/src/tests/clutter/accessibility/cally-atktext-example.c`
- Purpose: Broad API exerciser for `AtkText` against static and editable `ClutterText`.
- Important symbols/config:
  - `test_atk_text()` calls many APIs: text retrieval, character/word granularity, caret, selections, run attributes, extents, and offset-at-point.
  - `dump_actor_default_atk_attributes()` dumps default text attributes.
  - Uses markup (`clutter_text_set_markup`) to create styled runs for attribute testing.
- Dependencies:
  - ATK text interfaces and attribute structures.
  - Clutter text, input events, and test loop.
  - Accessibility bridge init helper.
- Integration role: Coverage-style sample for ATK text semantics and coordinate mapping in Cally.
- Risks:
  - Memory hygiene gap: returned `AtkAttributeSet` lists are iterated but not freed in this sample.
  - No hard assertions; output-based/manual verification.
  - UTF-8/offset assumptions can be fragile (`text[5]` byte access vs Unicode).
- Study notes:
  - Most complete single-file reference here for ATK text API behavior.
  - Especially relevant for debugging selection/caret and extents translation (`ATK_XY_WINDOW` vs `ATK_XY_SCREEN`).

## `sources/desktop/mutter/src/tests/clutter/accessibility/cally-clone-example.c`
- Purpose: Tests accessibility behavior with cloned actors (`ClutterClone`) and transformed composite widgets.
- Important symbols/config:
  - Builds a `full_entry` actor (label + editable text + background rectangle).
  - Rectangle size follows editable via `clutter_bind_constraint_new(..., CLUTTER_BIND_SIZE, 0)`.
  - Clones `full_entry` with `clutter_clone_new`, applies different position/scale.
- Dependencies:
  - Clutter clone/constraint APIs, text actor APIs.
  - ATK headers included (indirect relevance through accessibility runtime).
  - Shared a11y initializer.
- Integration role: Ensures cloned/transformed actor trees remain manageable in accessibility object mapping.
- Risks:
  - No explicit ATK queries/assertions; primarily structural setup.
  - Clone accessibility semantics may differ by backend/version; this sample won’t flag subtle regressions automatically.
- Study notes:
  - Good minimal repro pattern for clone-related a11y bugs.
  - Demonstrates interaction of constraints + scaling + cloning in scene graph.

## `sources/desktop/mutter/src/tests/clutter/accessibility/cally-examples-util.c`
- Purpose: Common helper that initializes Clutter test runtime and explicitly loads ATK bridge module.
- Important symbols/config:
  - Build-time macro `ATK_BRIDGE_DEFAULT_MODULE_DIRECTORY` uses `PREFIXDIR`.
  - CLI option `--atk-bridge-dir` parsed by `_a11y_check_custom_bridge()`.
  - Module loading via `_a11y_invoke_module()` looking for:
    - `gnome_accessibility_module_init`
    - `gnome_accessibility_module_shutdown` (only selected, not invoked by public API here)
  - Public API: `cally_util_a11y_init(int *argc, char ***argv)`.
- Dependencies:
  - GLib module loading (`g_module_open`, `g_module_symbol`, `g_module_build_path`).
  - Clutter test init and accessibility-enabled check.
- Integration role: Central bootstrap used by all examples; without this, ATK listeners/interfaces may not be active in tests.
- Risks:
  - Uses deprecated-path assumptions (`gtk-2.0/modules`) and deprecated warning suppression.
  - `_search_for_bridge_module()` ignores `module_name` and returns fixed dir.
  - No corresponding public shutdown helper; lifecycle is init-focused.
- Study notes:
  - Key file for understanding how these tests force accessibility bridge presence.
  - Option parsing can alter `argc/argv`; relevant when adding more CLI flags.

## `sources/desktop/mutter/src/tests/clutter/accessibility/cally-examples-util.h`
- Purpose: Header exposing shared accessibility init helper for example binaries.
- Important symbols/config:
  - Includes `tests/clutter-test-utils.h`.
  - Declares `gboolean cally_util_a11y_init (int *argc, char ***argv);`.
- Dependencies:
  - Depends on Clutter test utility header path/layout.
- Integration role: Lightweight contract used by each example `main()` before stage/UI setup.
- Risks:
  - Very thin API; any init contract changes ripple across all examples.
- Study notes:
  - Confirms examples are expected to run under clutter test harness, not standalone raw Clutter init.

## `sources/desktop/mutter/src/tests/clutter/accessibility/meson.build`
- Purpose: Build wiring for accessibility example test executables.
- Important symbols/config:
  - Common sources: `cally-examples-util.c/.h`.
  - C args:
    - `-DPREFIXDIR="@0@"` from `libdir` (used by bridge path logic).
    - `-DGETTEXT_PACKAGE`.
    - `clutter_debug_c_args` appended.
  - Test list:
    - Always: `cally-atkcomponent-example`.
    - If `have_fonts`: adds text-heavy examples (`atkeditabletext`, `atkevents`, `atktext`, `clone`).
- Dependencies:
  - `libmutter_test_dep`.
  - `clutter_test_utils`, `clutter_includes`.
- Integration role: Governs which accessibility samples are compiled in current environment and provides compile-time path config for bridge loading.
- Risks:
  - Font gating means some accessibility coverage silently drops when fonts are unavailable.
  - `PREFIXDIR`/runtime module-path assumptions can diverge from modern install layouts.
- Study notes:
  - This file explains why only a subset may appear in certain CI/local builds.
  - Critical link between runtime bridge discovery and build-time `libdir`.

