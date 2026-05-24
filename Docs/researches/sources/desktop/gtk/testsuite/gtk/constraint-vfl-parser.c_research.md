# Research: sources/desktop/gtk/testsuite/gtk/constraint-vfl-parser.c

Source group: `group-010757-70b42347c981`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/testsuite/gtk/a11y.c`
- **Purpose:** Verifies every `GtkAccessibleRole` enum value has a non-NULL ARIA-ish name mapping via `gtk_accessible_role_to_name(..., "gtk40")`.
- **Important symbols/config:** `test_role_to_name`, `GTK_TYPE_ACCESSIBLE_ROLE`, `g_type_class_ref/unref`, private include `gtkaccessibleprivate.h`.
- **Dependencies:** GLib type system + GTK accessibility internals.
- **Integration role:** Guards accessibility role table completeness when enum values evolve.
- **Risks:** Uses private API/header and fixed namespace string (`"gtk40"`), so internal renames/versioning could break test.
- **Study notes:** Pair with accessibility role definition tables to confirm expected naming policy per toolkit version.

## `sources/desktop/gtk/testsuite/gtk/accel.c`
- **Purpose:** Regression tests for accelerator parsing, labeling, accessible labels, and round-trip accelerator-name serialization.
- **Important symbols/config:** `test_one_accel`, `gtk_accelerator_parse_with_keycode`, `gtk_accelerator_get_label_with_keycode`, `gtk_accelerator_get_accessible_label`, `gtk_accelerator_name_with_keycode`; locale forced to `en_GB.UTF-8`.
- **Dependencies:** GTK accelerator APIs, GDK key symbols/modifier masks, default display.
- **Integration role:** Validates user-visible shortcut strings and accessibility text consistency.
- **Risks:** Locale-sensitive output and keymap/display behavior can make expectations brittle outside controlled env.
- **Study notes:** If failures occur, check backend/keymap and locale setup first.

## `sources/desktop/gtk/testsuite/gtk/accessor-apis.c`
- **Purpose:** Enforces naming convention: readable/writable GObject properties should have discoverable getter/setter symbols in the loaded module.
- **Important symbols/config:** exception tables (`exceptions`, `type_exceptions`), mangling helpers (`type_name_mangle`, `property_name_mangle`), `get_potential_names`, runtime symbol lookup via `g_module_symbol`.
- **Dependencies:** GObject introspection APIs, `GModule`, GTK test type registry (`gtk_test_register_all_types`, `gtk_test_list_all_types`).
- **Integration role:** API hygiene test across all instantiable GTK object types.
- **Risks:** High maintenance burden for exception lists; false positives/negatives when naming deviates intentionally.
- **Study notes:** Keep comments in sync with related builder name-mangling logic as file warns.

## `sources/desktop/gtk/testsuite/gtk/action.c`
- **Purpose:** Exercises action group inheritance, overlap resolution, sensitivity updates, class-action precedence, introspection, enable/disable, and reparenting behavior.
- **Important symbols/config:** `gtk_widget_insert_action_group`, `gtk_widget_activate_action`, actionable sensitivity checks, custom `MyGtkActionable` type, `gtk_widget_class_query_action`.
- **Dependencies:** GTK widget hierarchy/action muxer machinery, `GSimpleActionGroup`, `GActionEntry`.
- **Integration role:** Core behavioral contract test for actions in widget trees and dynamic hierarchy changes.
- **Risks:** Subtle stateful behavior; easy to regress during internal muxer/inheritance refactors.
- **Study notes:** Focus on `test_inheritance4` and overlap tests for historical bug coverage.

## `sources/desktop/gtk/testsuite/gtk/adjustment.c`
- **Purpose:** Validates `GtkAdjustment` getters/setters, signal emission semantics, value clamping, and page clamping logic.
- **Important symbols/config:** tests `basic`, `signals`, `clamp`, `clamp_page`; counters for `"changed"` and `"value-changed"`.
- **Dependencies:** GTK adjustment object + GLib signal system.
- **Integration role:** Protects scroll/range model correctness used by many widgets.
- **Risks:** Float equality checks can be sensitive if implementation precision/ordering changes.
- **Study notes:** Signal count expectations are key compatibility behavior.

## `sources/desktop/gtk/testsuite/gtk/autotestkeywords.cc`
- **Purpose:** Compile-time include smoke test ensuring platform backend headers are includable under feature macros.
- **Important symbols/config:** conditional includes for Broadway/macOS/Wayland/Win32/X11; trivial `main`.
- **Dependencies:** Build configuration macros (`GDK_WINDOWING_*`, `HAVE_OBJC`).
- **Integration role:** Catches header/API visibility breaks in backend-specific public headers.
- **Risks:** Only compile coverage; no runtime behavior validation.
- **Study notes:** Useful sentinel for CI matrix/backends packaging issues.

## `sources/desktop/gtk/testsuite/gtk/bitmask.c`
- **Purpose:** Tests internal/private `GtkBitmask` implementation for parsing, equality, set/get, union/intersection/subtraction, invert-range, and randomized consistency.
- **Important symbols/config:** private header `gtkbitmaskprivate.h`; `N_RUNS`, `N_TRIES`, `MAX_INDEX`; hardcoded binary-string fixtures and custom `assert_cmpmasks`.
- **Dependencies:** GTK private bitmask API + GLib test random helpers.
- **Integration role:** Protects low-level bitmap semantics relied on by internal subsystems.
- **Risks:** Private API test tightly coupled to internal representation/semantics; randomized tests can be harder to debug.
- **Study notes:** Hardcoded intersection/subtract/invert cases provide deterministic oracle for regressions.

## `sources/desktop/gtk/testsuite/gtk/bitset.c`
- **Purpose:** Comprehensive tests for public `GtkBitset` operations, iterators, rectangle helpers, splice/shift, and set algebra.
- **Important symbols/config:** fixture creators (`create_powers_of_10`, ranges, rectangle), iteration APIs (`GtkBitsetIter`), overflow/splice regression test.
- **Dependencies:** GTK public bitset API.
- **Integration role:** Validates correctness/performance-oriented container used by selection models and list/grid infra.
- **Risks:** Large loops over wide ranges can become expensive; boundary/overflow behavior is subtle.
- **Study notes:** `test_splice_overflow` and forward/reverse iterator test are valuable edge-case references.

## `sources/desktop/gtk/testsuite/gtk/border.c`
- **Purpose:** Minimal sanity test for `GtkBorder` allocate/copy/free correctness.
- **Important symbols/config:** `gtk_border_new`, struct assignment, `gtk_border_copy`, `memcmp`.
- **Dependencies:** GTK boxed type utilities for `GtkBorder`.
- **Integration role:** Lightweight guard for boxed copy semantics.
- **Risks:** Very narrow coverage; only checks raw byte equality on one sample.
- **Study notes:** Low-priority file; mainly a smoke test.

## `sources/desktop/gtk/testsuite/gtk/builder.c`
- **Purpose:** Large end-to-end suite for `GtkBuilder`: parser errors, object construction, signals, templates, custom buildables, property parsing/binding, models/stores, menus, expressions, file/URI resolution, and many widget-specific XML contracts.
- **Important symbols/config:** helper `builder_new_from_string`; many exported callbacks for signal autoconnect; custom types (`MyGtkGrid`, `MyGtkBox`, `MyGtkBuildable`); extensive XML buffers; many `g_test_add_func` endpoints.
- **Dependencies:** Broad GTK stack (widgets/models/actions/expressions/templates), GObject, Pango, GMenu, GFile, translation hooks.
- **Integration role:** Primary regression umbrella for Builder language and runtime integration paths.
- **Risks:** High complexity and stateful globals (`normal`, `after`, etc.); easy to introduce inter-test coupling if not reset carefully.
- **Study notes:** Best entry points are `test_parser`, `test_types`, `test_template`, `test_expressions`, `test_picture` for major feature areas.

## `sources/desktop/gtk/testsuite/gtk/builderparser.c`
- **Purpose:** Golden-file parser harness for `.ui` samples in test `ui/` directory, comparing parse result text against `.expected`.
- **Important symbols/config:** `test_file`, `test_parse`, `.ui` -> `.expected` mapping, optional CLI mode for generating expected output.
- **Dependencies:** GtkBuilder parser, GLib file/dir APIs.
- **Integration role:** Data-driven parser conformance testing separate from widget behavior.
- **Risks:** Expected-file drift can hide real behavior changes if baselines are updated without review.
- **Study notes:** Useful when adding parser features: generate output mode helps author new fixtures.

## `sources/desktop/gtk/testsuite/gtk/calendar.c`
- **Purpose:** Validates `GtkCalendar` date property and set/get helpers for `date`, `year`, `month`, `day`.
- **Important symbols/config:** uses `GDateTime` ISO strings; sets day before month/year mutations to avoid invalid-date edge cases.
- **Dependencies:** GTK Calendar API + GLib `GDateTime`.
- **Integration role:** Ensures consistency between direct API and GObject property accessors.
- **Risks:** Uses unusual historical/future years; behavior may depend on calendar normalization rules.
- **Study notes:** Good reference for property-vs-method equivalence checks.

## `sources/desktop/gtk/testsuite/gtk/cellarea.c`
- **Purpose:** Tests `cell-area` handling across deprecated `GtkCellLayout`-based widgets (icon view, combo box, cell view, tree view column, entry completion), including subclass init timing.
- **Important symbols/config:** `*_new`, `*_new_with_area`, `g_object_new(... "cell-area" ...)`, custom `MyComboBox`.
- **Dependencies:** GTK cell area/cell layout APIs, some deprecated paths enabled.
- **Integration role:** Backward-compatibility checks for legacy cell-renderer architecture.
- **Risks:** Deprecated API surface can regress silently during modernization.
- **Study notes:** `test_combobox_subclass2` is key for constructor/init ordering expectations.

## `sources/desktop/gtk/testsuite/gtk/check-icon-names.c`
- **Purpose:** Verifies required icon names used by GTK code/templates are available in active icon theme.
- **Important symbols/config:** static `icon_names[]`; per-icon test via `gtk_icon_theme_lookup_icon(... GTK_ICON_LOOKUP_NONE)`.
- **Dependencies:** GTK icon theme subsystem, current display/theme settings.
- **Integration role:** Prevents runtime missing-icon regressions in default UI assets.
- **Risks:** Theme/environment dependent; failures may be packaging/theme issues rather than code defects.
- **Study notes:** Test logs active icon theme name to aid triage.

## `sources/desktop/gtk/testsuite/gtk/colorutils.c`
- **Purpose:** Round-trip numeric validation for color-space conversion helpers (HSV, HWB, OKLab, linear sRGB).
- **Important symbols/config:** private include `gtkcolorutilsprivate.h`; fixed test vectors; per-space epsilon tolerances.
- **Dependencies:** GTK color utility conversion functions.
- **Integration role:** Guards mathematical correctness/stability of color transforms used in rendering/style pipelines.
- **Risks:** Tolerance choice can cause fragile failures if algorithms change precision.
- **Study notes:** OKLab tests use looser epsilon (`1e-3`), indicating expected floating-point approximation variance.

## `sources/desktop/gtk/testsuite/gtk/composetable.c`
- **Purpose:** Tests compose-sequence table parser, printed representation, include-cycle/no-file/size errors, matching behavior (custom and builtin), and algorithmic dead-key composition fallback.
- **Important symbols/config:** private headers (`gtkcomposetable.h`, `gtkimcontextsimpleseqs.h`), `gtk_compose_table_check`, subprocess trap assertions for stderr failures.
- **Dependencies:** GTK IM context/compose infrastructure, test fixture files under `compose/`.
- **Integration role:** Critical for keyboard compose input correctness and parser robustness.
- **Risks:** Locale/Unicode edge cases and parser recursion/size handling are error-prone.
- **Study notes:** `--generate` mode plus expected-file diffs are central for maintaining fixture updates.

## `sources/desktop/gtk/testsuite/gtk/constraint-solver.c`
- **Purpose:** Validates internal Cassowary-like constraint solver behavior: equalities/inequalities, stays, edit variables, expression building, and non-unique solution handling.
- **Important symbols/config:** private solver/expression headers; `GtkConstraintExpressionBuilder`; strength constants (`REQUIRED`, `WEAK`, `STRONG`).
- **Dependencies:** GTK internal constraint engine APIs.
- **Integration role:** Core correctness net for layout constraint solving internals.
- **Risks:** Numerical stability and tie-breaking can produce multiple valid solutions (`constraint_solver_cassowary` explicitly allows two).
- **Study notes:** Distinguish strict invariant tests from intentionally non-deterministic solution cases.

## `sources/desktop/gtk/testsuite/gtk/constraint-vfl-parser.c`
- **Purpose:** Data-driven validation of Visual Format Language parser for constraints, including expected parser error categories.
- **Important symbols/config:** private `gtkconstraintvflparserprivate.h`; `vfl_valid[]`/`vfl_invalid[]` tables with expected views/metrics and error IDs.
- **Dependencies:** GTK constraint VFL parser internals, hash tables for declared views/metrics.
- **Integration role:** Ensures parser grammar and diagnostics remain stable.
- **Risks:** Grammar evolution requires coordinated fixture updates; invalid-case expectations are tightly coupled to exact error typing.
- **Study notes:** Good map of supported VFL features (priority, metrics, attributes, operators).

## `sources/desktop/gtk/testsuite/gtk/cssprovider.c`
- **Purpose:** Tests CSS provider parse error section availability and media-query feature evaluation/update behavior.
- **Important symbols/config:** `parsing-error` signal callbacks; media features set via provider properties (`prefers-color-scheme`, `prefers-contrast`, `prefers-reduced-motion`); render validation via `gtk_css_provider_to_string`.
- **Dependencies:** GTK CSS parser/provider internals and media feature machinery.
- **Integration role:** Verifies style selection logic for user preference media queries.
- **Risks:** String-based assertions on rendered CSS may be brittle if serialization format changes.
- **Study notes:** Includes explicit undefined-feature warning path (`GTK_CSS_PARSER_WARNING_SYNTAX`).

## `sources/desktop/gtk/testsuite/gtk/defaultvalue.c`
- **Purpose:** Repository-wide reflective test ensuring newly created objects return property values matching declared `GParamSpec` defaults (with many documented exceptions).
- **Important symbols/config:** `test_type`, `check_property`, exhaustive exception filters per type/property, type enumeration via `gtk_test_list_all_types`.
- **Dependencies:** Broad GTK/GDK/GSK type system, display availability, environment setup (`GSETTINGS_BACKEND=memory`, diagnostic flags).
- **Integration role:** Detects constructor/init side effects that violate default-value contracts.
- **Risks:** Exception list is large and maintenance-heavy; environment-dependent properties require careful skipping.
- **Study notes:** When failures appear, first decide whether property should be exempt or actual default contract regression.

## `sources/desktop/gtk/testsuite/gtk/displayclose.c`
- **Purpose:** Reproduces/guards behavior around display lifecycle: failed init without `DISPLAY`, manual open, widget realization, then `gdk_display_close`.
- **Important symbols/config:** forces `x11` backend, temporary unsets `DISPLAY`, `gtk_init_check`, `gtk_test_widget_wait_for_draw`.
- **Dependencies:** GDK display manager, GTK windowing, X11 backend availability.
- **Integration role:** Smoke/regression test for safe shutdown and display-close handling.
- **Risks:** Backend/environment dependent; silently exits if display cannot be opened.
- **Study notes:** Primarily a crash-prevention test, not functional assertion-heavy.

