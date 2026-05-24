# Research: sources/desktop/gtk/testsuite/css/change/test-css-change.c

Source group: `group-010730-5eac91cefa3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/css/change/meson.build`
- **Purpose:** Defines build and execution of the CSS change test binary for GTK testsuite.
- **Important symbols/configuration:** `changetest_env` sets deterministic test env (`GTK_A11Y=test`, `GSK_RENDERER=cairo`, `GSETTINGS_BACKEND=memory`, `G_ENABLE_DIAGNOSTIC=0`, source/build dir vars). Builds `test-css-change` from `test-css-change.c`. Registers Meson test `change` with TAP protocol and args `--tap -k`.
- **Dependencies:** `common_cflags`, `testutils_lib`, `libgtk_dep` from surrounding build system.
- **Integration role:** Entry point that wires source file into GTK’s `css` test suite and ensures reproducible runtime behavior.
- **Risks:** Strong env forcing can mask backend-specific behavior (only Cairo path exercised).
- **Study notes:** This file is the contract between the generic test harness and the per-case `.ui/.css/.nodes` fixtures.

### `sources/desktop/gtk/testsuite/css/change/test-css-change.c`
- **Purpose:** Core harness that loads UI/CSS fixtures, captures GTK style-context change flags, and compares output against `.nodes` golden files.
- **Important symbols/configuration:**  
  - `GTK_STYLE_PROVIDER_PRIORITY_FORCE` (`G_MAXUINT`) ensures fixture CSS dominates all other providers.  
  - `test_get_other_file()` maps `.ui` to sibling `.css`/`.nodes`.  
  - `style_context_changed()` captures `gtk_style_context_to_string(...PRINT_RECURSE|PRINT_SHOW_CHANGE)`.  
  - `load_ui_file()` loads provider + builder, maps window, waits for output, optionally `--generate`, else diffs against reference via `diff_string_with_file()`.  
  - `add_tests_for_files_in_directory()` auto-discovers `.ui` files and sorts for deterministic order.
  - `main()` sets `GTK_CSS_DEBUG=1`, `GTK_THEME=Empty`, `GSETTINGS_BACKEND=memory`; supports generation mode and normal `g_test_run()`.
- **Dependencies:** GLib/GIO (`GFile`, enumerator, env), GTK (`GtkBuilder`, style context), testsuite utility `diff_string_with_file`.
- **Integration role:** Converts fixture triplets into executable tests; this is the only logic file that all fixture sets depend on.
- **Risks:**  
  - Assumes each `.ui` has matching `.css` (asserts hard).  
  - Relies on `"map"` signal timing and main-context iteration; fragile if event behavior changes.  
  - Uses display-global style provider; leakage avoided by removal, but failures before cleanup could affect subsequent tests.
- **Study notes:** `--generate <ui>` is the regeneration path for expected `.nodes` snapshots.

### `sources/desktop/gtk/testsuite/css/change/test1.css`
- **Purpose:** Minimal selector baseline for harness sanity.
- **Important symbols/configuration:** `box`, `label`, and `label.test2` rules.
- **Dependencies:** Applied to widget tree in `test1.ui`.
- **Integration role:** Verifies basic name/class matching and that unused selector (`label.test2`) does not affect output.
- **Risks:** Low coverage; mostly smoke test.
- **Study notes:** Good first case to validate harness behavior before complex selectors.

### `sources/desktop/gtk/testsuite/css/change/test1.nodes`
- **Purpose:** Golden output snapshot for `test1`.
- **Important symbols/configuration:** Tree shows `window -> box -> labels`; change markers only `name`.
- **Dependencies:** Compared against runtime output from `test-css-change.c`.
- **Integration role:** Baseline expectation proving no extra change flags are emitted.
- **Risks:** Formatting-sensitive snapshot; tiny renderer/serialization shifts can fail test.
- **Study notes:** Confirms simple rules do not trigger state/sibling/parent flags.

### `sources/desktop/gtk/testsuite/css/change/test1.ui`
- **Purpose:** Fixture UI for baseline case.
- **Important symbols/configuration:** `GtkWindow id=window1`; `GtkBox` with two `GtkLabel`, second has class `test`.
- **Dependencies:** Loaded by `GtkBuilder`; paired with `test1.css` and `test1.nodes`.
- **Integration role:** Supplies minimal structure for class/name selector checks.
- **Risks:** Depends on `window1` lookup convention used by harness.
- **Study notes:** `label.test2` in CSS intentionally has no match here.

### `sources/desktop/gtk/testsuite/css/change/test2.css`
- **Purpose:** Exhaustive selector matrix intended to trigger nearly all style change categories.
- **Important symbols/configuration:** Rules cover pseudo-classes (`:hover`, `:focus`, `:disabled`, etc.), child position (`:first-child`, `:nth-child`…), sibling combinators (`~`), parent-descendant relations, ID/class/name variants, and parent-sibling combinations.
- **Dependencies:** Requires dense class setup in `test2.ui` and expected flags in `test2.nodes`.
- **Integration role:** High-coverage regression net for GTK CSS invalidation/change-flag computation.
- **Risks:** Brittle to internal flag taxonomy changes; large surface can make failures noisy.
- **Study notes:** This is the key fixture for understanding GTK’s change-flag granularity.

### `sources/desktop/gtk/testsuite/css/change/test2.nodes`
- **Purpose:** Golden map of expected change-flag combinations for exhaustive selector case.
- **Important symbols/configuration:** Per-label flags like `sibling-*`, `parent-*`, `nth-*`, `state`, `hover`, etc., aligned to class names `a..pp`.
- **Dependencies:** Directly derived from `test2.css` semantics and `test2.ui` structure.
- **Integration role:** Encodes the expected invalidation model in a machine-checkable snapshot.
- **Risks:** Extremely sensitive to any internal rename/reclassification of flags.
- **Study notes:** Useful as a catalog of change-flag meanings and trigger conditions.

### `sources/desktop/gtk/testsuite/css/change/test2.ui`
- **Purpose:** Large synthetic widget tree to exercise selector-change combinations.
- **Important symbols/configuration:** One `GtkBox` named `box` with class `test`; many `GtkLabel` children with classes `a` through `pp`.
- **Dependencies:** Must stay aligned with selectors in `test2.css` and entries in `test2.nodes`.
- **Integration role:** Structural backbone for exhaustive invalidation coverage.
- **Risks:** Manual maintenance burden; class/order drift breaks many expectations at once.
- **Study notes:** Child order is critical for `nth-*` and sibling-related assertions.

### `sources/desktop/gtk/testsuite/css/change/test3.css`
- **Purpose:** Tests combined state-driven changes (multiple pseudo-classes overlapping).
- **Important symbols/configuration:** Base `box` color plus `label:hover`, `label:backdrop`, `label:disabled`, `label:focus`.
- **Dependencies:** Paired with two-label UI in `test3.ui`.
- **Integration role:** Validates accumulation/coexistence of state-related change flags.
- **Risks:** State naming/representation changes in GTK can alter expected flags.
- **Study notes:** Focus is on combined state invalidation, not complex combinators.

### `sources/desktop/gtk/testsuite/css/change/test3.nodes`
- **Purpose:** Expected snapshot for combined state case.
- **Important symbols/configuration:** Both labels include `name|state|hover|disabled|backdrop`.
- **Dependencies:** Compared against output from `test3.ui` + `test3.css`.
- **Integration role:** Confirms multi-state flags are all reported.
- **Risks:** Snapshot ties to exact flag serialization.
- **Study notes:** Demonstrates that class presence (`label.test`) does not change the same state-flag set here.

### `sources/desktop/gtk/testsuite/css/change/test3.ui`
- **Purpose:** Simple two-label UI for multi-state coverage.
- **Important symbols/configuration:** Similar to `test1.ui`, second label has class `test`.
- **Dependencies:** Used with `test3.css`/`test3.nodes`.
- **Integration role:** Minimal tree isolating state-flag behavior.
- **Risks:** Low; mostly harness compatibility.
- **Study notes:** Reuses familiar shape to reduce structural confounders.

### `sources/desktop/gtk/testsuite/css/change/test4.css`
- **Purpose:** Exercises `:not(...)` negation interactions with states and ancestor conditions.
- **Important symbols/configuration:** Selectors like `label.a:not(:hover)`, `box:not(:hover):backdrop label.d`, and class-negation `label.e:not(.f)`.
- **Dependencies:** Requires classes `a..f` from `test4.ui`.
- **Integration role:** Ensures negated conditions still produce correct change dependencies.
- **Risks:** Negation semantics are subtle; parser/engine changes can regress behavior.
- **Study notes:** Especially useful for verifying invalidation dependencies include negated state inputs.

### `sources/desktop/gtk/testsuite/css/change/test4.nodes`
- **Purpose:** Golden flags for negation scenario.
- **Important symbols/configuration:** Includes hover/backdrop and parent-hover/parent-backdrop dependencies; `label.e.f` shows class-negation test still tracks parent conditions.
- **Dependencies:** Derived from `test4.css` over `test4.ui` tree.
- **Integration role:** Captures expected dependency graph for negated selectors.
- **Risks:** Highly coupled to internal interpretation of `:not`.
- **Study notes:** Good reference when debugging negation-related invalidation bugs.

### `sources/desktop/gtk/testsuite/css/change/test4.ui`
- **Purpose:** Compact fixture for negation selectors.
- **Important symbols/configuration:** Five labels with classes `a,b,c,d,e+f`.
- **Dependencies:** Aligned with `test4.css` selector targets and `test4.nodes` expectations.
- **Integration role:** Provides class combinations to validate `:not(state)` and `:not(.class)`.
- **Risks:** Class arrangement is intentionally precise; edits can invalidate test meaning.
- **Study notes:** `e` also has `f` specifically to test failed class-negation matching path.

### `sources/desktop/gtk/testsuite/css/change/test5.css`
- **Purpose:** Tests CSS custom property (`--test`) propagation and state-triggered variable mutation.
- **Important symbols/configuration:** `box` defines `--test` and consumes via `var(--test, green)`; `label:hover` overrides var; `label:active` resets to `initial`.
- **Dependencies:** Requires label in `test5.ui`; expected flags in `test5.nodes`.
- **Integration role:** Covers variable-based invalidation, not just direct property selectors.
- **Risks:** Variable resolution semantics can evolve; fallback/initial handling is subtle.
- **Study notes:** Important for regressions where custom properties fail to trigger restyle propagation.

### `sources/desktop/gtk/testsuite/css/change/test5.nodes`
- **Purpose:** Golden output for variable-change scenario.
- **Important symbols/configuration:** Label shows `name|state|hover` dependencies.
- **Dependencies:** Compared with output from `test5.ui` + `test5.css`.
- **Integration role:** Asserts that variable-affecting states are tracked in change flags.
- **Risks:** If active-state tracking is represented differently, this snapshot may need regeneration.
- **Study notes:** Minimal expectation focused on state/hover sensitivity for variable updates.

### `sources/desktop/gtk/testsuite/css/change/test5.ui`
- **Purpose:** Minimal UI for custom-property test.
- **Important symbols/configuration:** Single `GtkLabel` with class `a` inside a `GtkBox`.
- **Dependencies:** Paired with `test5.css` and `test5.nodes`.
- **Integration role:** Keeps structure simple to isolate variable propagation behavior.
- **Risks:** Low structural complexity; mostly semantic dependence on CSS engine.
- **Study notes:** Best entry point for debugging var() invalidation with least fixture noise.

