# Research: sources/desktop/gtk/gtk/gtkstyleanimationprivate.h

Source group: `group-010555-5f8d0c34a60a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/gtkstringfilter.c`
- **Purpose**: Implements `GtkStringFilter` (`GtkFilter` subclass) that evaluates a `GtkExpression` to get item text and matches it against a search term.
- **Key symbols/config**: `search` vs `search_prepared`; `ignore_case`; `GtkStringFilterMatchMode` (`EXACT`, `SUBSTRING`, `PREFIX`); properties `expression`, `ignore-case`, `match-mode`, `search`.
- **Dependencies**: `GtkFilter`, `GtkExpression`, GLib UTF-8 helpers (`g_utf8_normalize`, `g_utf8_casefold`), `GtkFilterChange` strictness signaling.
- **Integration role**: Used in list/filter models; emits precise `gtk_filter_changed()` change kinds (`MORE_STRICT`, `LESS_STRICT`, etc.) to optimize downstream refiltering.
- **Risks**: `set_search()` strictness heuristics use raw prefix checks (`g_str_has_prefix`) on unprepared strings; locale/casefold edge cases may not perfectly match actual prepared comparison behavior.
- **Study notes**: Review how `GTK_FILTER_CHANGE_DIFFERENT_REWATCH` is consumed in model pipelines when expression changes.

### `sources/desktop/gtk/gtk/gtkstringfilter.h`
- **Purpose**: Public API for `GtkStringFilter` and match mode enum.
- **Key symbols/config**: `GtkStringFilterMatchMode`; constructor/getters/setters; availability annotations.
- **Dependencies**: `gtkexpression.h`, `gtkfilter.h`.
- **Integration role**: Defines stable API surface for app-side string filtering configuration.
- **Risks**: API expects expression value type `G_TYPE_STRING`; misuse fails via runtime checks.
- **Study notes**: Pair with `.c` strictness semantics to understand performance implications of each setter.

### `sources/desktop/gtk/gtk/gtkstringlist.c`
- **Purpose**: Implements `GtkStringObject` and `GtkStringList` (`GListModel`) backed by dynamic array storage.
- **Key symbols/config**: `GtkStringObject:string` property; `GtkStringList` methods `append`, `take`, `remove`, `splice`, `get_string`, `find`; construct-only `strings` property.
- **Dependencies**: `GListModel`, `GtkBuildable` custom `<items>` parser, private array helper from `gdkarrayimpl.c`.
- **Integration role**: Lightweight model for string-backed UIs (`DropDown`, list views, expression bindings).
- **Risks**: `gtk_string_list_find()` uses `strcmp(string, ...)` without null-check on input `string`; passing `NULL` would be unsafe.
- **Study notes**: Buildable support warns that `<items>` is deprecated in favor of `strings`; verify builder docs for migration.

### `sources/desktop/gtk/gtk/gtkstringlist.h`
- **Purpose**: Public declarations for `GtkStringObject` and `GtkStringList`.
- **Key symbols/config**: Final types; API for creation and mutation; `gtk_string_list_find()` gated `GDK_AVAILABLE_IN_4_18`.
- **Dependencies**: `gio/gio.h`, `gdk/gdk.h`.
- **Integration role**: Public model API for applications needing a simple string list model.
- **Risks**: Exposes const string views; callers must not assume mutability/lifetime beyond model ownership.
- **Study notes**: Check when `GtkStringObject` is preferable over raw `const char*` in expression-heavy list UIs.

### `sources/desktop/gtk/gtk/gtkstringpair.c`
- **Purpose**: Private/internal `GObject` storing an `id` + `string` pair.
- **Key symbols/config**: Properties `id`, `string`; getters; constructor `gtk_string_pair_new`.
- **Dependencies**: GLib object system.
- **Integration role**: Utility data carrier where paired identifier/text values are needed internally.
- **Risks**: Getter functions return raw internal pointers; no extra safety checks in getters.
- **Study notes**: Find call sites to determine whether `id` uniqueness or immutability is expected.

### `sources/desktop/gtk/gtk/gtkstringpairprivate.h`
- **Purpose**: Private header for `GtkStringPair`.
- **Key symbols/config**: Type declaration + constructor/getters.
- **Dependencies**: `glib-object.h`.
- **Integration role**: Internal-only contract for string-pair objects.
- **Risks**: Private API stability not guaranteed.
- **Study notes**: Track include graph to identify subsystem ownership.

### `sources/desktop/gtk/gtk/gtkstringsorter.c`
- **Purpose**: Implements `GtkStringSorter` (`GtkSorter` subclass) comparing strings derived from `GtkExpression`.
- **Key symbols/config**: `ignore_case`; `GtkCollation` (`NONE`, `UNICODE`, `FILENAME`); sort-key path via `GtkSortKeys`.
- **Dependencies**: `GtkSorter`, `GtkExpression`, GLib collation key funcs, internal `gtksorterprivate.h`.
- **Integration role**: Provides locale-aware and filename-aware sort behavior in list/sort models; pushes key-based change notifications for efficient resorting.
- **Risks**: `gtk_string_sort_keys_is_compatible()` always returns `FALSE`, potentially reducing key-reuse optimizations.
- **Study notes**: Compare runtime `compare()` path vs precomputed `GtkSortKeys` path for large models.

### `sources/desktop/gtk/gtk/gtkstringsorter.h`
- **Purpose**: Public API for `GtkStringSorter` and `GtkCollation`.
- **Key symbols/config**: constructor, expression/case/collation setters/getters; collation enum docs.
- **Dependencies**: `gtkexpression.h`, `gtksorter.h`.
- **Integration role**: Application-facing sorter configuration.
- **Risks**: Locale-dependent ordering unless `GTK_COLLATION_NONE`.
- **Study notes**: Verify behavior expectations for reproducible tests across locales.

### `sources/desktop/gtk/gtk/gtkstyleanimation.c`
- **Purpose**: Small polymorphic dispatcher/refcount wrapper for internal `GtkStyleAnimation`.
- **Key symbols/config**: vfunc dispatchers `_advance`, `_apply_values`, `_is_finished`, `_is_static`; manual `ref/unref`.
- **Dependencies**: `gtkstyleanimationprivate.h`.
- **Integration role**: Common abstraction used by CSS/style animation implementations.
- **Risks**: Manual refcounting (non-`GObject`) requires strict ownership discipline.
- **Study notes**: Inspect concrete animation subclasses for lifecycle guarantees.

### `sources/desktop/gtk/gtk/gtkstyleanimationprivate.h`
- **Purpose**: Defines internal `GtkStyleAnimation` struct and vtable contract.
- **Key symbols/config**: `GtkStyleAnimationClass` vfuncs (`free`, `is_finished`, `is_static`, `apply_values`, `advance`).
- **Dependencies**: `gtkcssanimatedstyleprivate.h`.
- **Integration role**: Internal ABI for style-transition engines.
- **Risks**: No runtime type system checks beyond caller discipline.
- **Study notes**: Map which animation types implement `is_static` to optimize style invalidation.

### `sources/desktop/gtk/gtk/gtkstylecascade.c`
- **Purpose**: Implements internal cascading style-provider chain with priorities and optional parent cascade.
- **Key symbols/config**: `GtkStyleProviderData {provider, priority, changed_signal_id}`; provider iterator that merges across cascade levels by highest priority.
- **Dependencies**: `GtkStyleProvider` interface/private APIs, `GtkStyleCascade` private struct, `GArray`, change signal plumbing.
- **Integration role**: Core CSS/style resolution combiner for settings/theme/app/user providers.
- **Risks**: Iterator assumes stable provider arrays during traversal; mutation during callbacks could be subtle.
- **Study notes**: Verify precedence behavior when equal priorities exist across parent/local cascades.

### `sources/desktop/gtk/gtk/gtkstylecascadeprivate.h`
- **Purpose**: Private type/API for style cascade object.
- **Key symbols/config**: parent pointer, `providers` array, `scale`; add/remove provider APIs.
- **Dependencies**: `gtkstyleproviderprivate.h`, GObject/GDK.
- **Integration role**: Internal style-resolution infrastructure boundary.
- **Risks**: Legacy-style macros and internal exposure can make refactors brittle.
- **Study notes**: Check all callers of `_set_parent` for lifecycle/signal disconnect correctness.

### `sources/desktop/gtk/gtk/gtkstyleproperty.c`
- **Purpose**: Abstract base for CSS style properties and global property-name lookup registry.
- **Key symbols/config**: construct-only `name`; class hash table `klass->properties`; parse dispatch `_gtk_style_property_parse_value`.
- **Dependencies**: CSS parser/tokenizer internals; style/shorthand property initializers.
- **Integration role**: Central registry and parser hook used by GTK CSS engine.
- **Risks**: Finalizer warns on property object destruction (“how could this happen?”), indicating assumed process-lifetime objects; unexpected teardown may signal deeper bugs.
- **Study notes**: Understand init ordering in `_gtk_style_property_init_properties()` (style props before shorthands).

### `sources/desktop/gtk/gtk/gtkstylepropertyprivate.h`
- **Purpose**: Private declarations for style-property base class and parse API.
- **Key symbols/config**: class vfunc `parse_value`; lookup/get-name/parse entry points.
- **Dependencies**: internal CSS parser/value headers.
- **Integration role**: Shared internal contract for concrete CSS property types.
- **Risks**: Internal-only; direct consumers must track CSS engine changes closely.
- **Study notes**: Locate implementations of `parse_value` in concrete subclasses for grammar coverage.

### `sources/desktop/gtk/gtk/gtkstyleprovider.c`
- **Purpose**: Implements `GtkStyleProvider` interface boilerplate and helper API, plus display-global add/remove provider functions.
- **Key symbols/config**: private `"gtk-private-changed"` signal; wrappers `get_color/get_keyframes/lookup/get_settings/get_scale`.
- **Dependencies**: `gtkstyleproviderprivate.h`, settings/style cascade internals.
- **Integration role**: Dispatch layer between style contexts/cascades and concrete providers (e.g., `GtkCssProvider`, settings).
- **Risks**: Relies on private changed signal for propagation; misuse by custom providers can break invalidation behavior.
- **Study notes**: Follow path from `gtk_style_context_add_provider_for_display()` into `_gtk_settings_get_style_cascade()`.

### `sources/desktop/gtk/gtk/gtkstyleprovider.h`
- **Purpose**: Public style-provider API and priority constants.
- **Key symbols/config**: priority levels (`FALLBACK`, `THEME`, `SETTINGS`, `APPLICATION`, `USER`); add/remove provider-for-display API.
- **Dependencies**: `gdk`, GTK base enums/types.
- **Integration role**: Defines precedence contract for style sources in applications.
- **Risks**: Using priorities above `USER` can undermine user overrides.
- **Study notes**: Tie constants to actual cascade ordering logic in `gtkstylecascade.c`.

### `sources/desktop/gtk/gtk/gtkstyleproviderprivate.h`
- **Purpose**: Private interface definition with extra vfuncs not in public header.
- **Key symbols/config**: `lookup`, `emit_error`, `has_section`, private priority `INSPECTOR=1000`.
- **Dependencies**: internal CSS structures (`GtkCssNode`, `GtkCssLookup`, etc.).
- **Integration role**: Internal engine-facing contract for style resolution and diagnostics.
- **Risks**: Split public/private interface can cause confusion for external implementers.
- **Study notes**: Check which providers implement `has_section` for precise error routing.

### `sources/desktop/gtk/gtk/gtksvgwidget.c`
- **Purpose**: `GtkWidget` wrapper around internal `GtkSvg` renderer, adding focus navigation, link activation, tooltip lookup, and SVG event handling.
- **Key symbols/config**: properties `resource`, `state`, `stylesheet`; signals `error`, `activate`; callbacks for activate/hover/error; focus logic adapted from widget focus flow.
- **Dependencies**: internal SVG subsystem (`gtksvgprivate`, renderer, event controller, element/href APIs), CSS snapshot APIs.
- **Integration role**: High-level interactive SVG widget for UI files/runtime data (Since 4.24).
- **Risks**: `state` property spec allows `0..G_MAXUINT` while docs say `0..63`; potential mismatch with renderer expectations.
- **Study notes**: Validate tooltip/focus behavior with nested SVG elements and link ancestry.

### `sources/desktop/gtk/gtk/gtksvgwidget.h`
- **Purpose**: Public API for `GtkSvgWidget`.
- **Key symbols/config**: constructor, `load_from_bytes`, stylesheet accessors, state accessors; `GDK_AVAILABLE_IN_4_24`.
- **Dependencies**: `GtkWidget`, event controller includes.
- **Integration role**: Application entrypoint for interactive SVG embedding.
- **Risks**: Stylesheet must be set before loading SVG (documented in implementation comments/API docs).
- **Study notes**: Check builder/property support for `resource` in UI templates.

### `sources/desktop/gtk/gtk/gtkswitch.c`
- **Purpose**: Implements interactive on/off `GtkSwitch` widget with click/pan gestures, optional animation, actionable integration, and delayed backend state support.
- **Key symbols/config**: properties `active`, `state`, `action-name`, `action-target`; signals `activate`, `state-set`; gesture handlers; animation duration `100ms`.
- **Dependencies**: gestures, custom layout manager, `GtkProgressTracker`, `GtkActionHelper`, accessibility/state APIs, settings (`gtk-show-status-shapes`).
- **Integration role**: Core toggle control in GTK with separate UI state (`active`) vs backend state (`state`).
- **Risks**: `gtk_switch_get_action_name/target` call through `action_helper` without null-check; relies on helper internals tolerating null in other paths.
- **Study notes**: Reconcile animation path (`activate` toggles `active`) with `state-set` interception pattern for async backend updates.

### `sources/desktop/gtk/gtk/gtkswitch.h`
- **Purpose**: Public API for `GtkSwitch`.
- **Key symbols/config**: constructor; `set/get_active`; `set/get_state`; autoptr cleanup.
- **Dependencies**: `gtkwidget.h`.
- **Integration role**: Stable widget contract for applications.
- **Risks**: Distinction between `active` and `state` is easy to misuse.
- **Study notes**: Pair with `::state-set` docs to implement delayed toggles correctly.

### `sources/desktop/gtk/gtk/gtksymbolicpaintable.c`
- **Purpose**: Implements `GtkSymbolicPaintable` interface defaults and helper snapshot APIs with color padding and optional font weight.
- **Key symbols/config**: default symbolic palette (foreground/error/warning/success/accent); `snapshot_symbolic`; `snapshot_with_weight` fallback behavior.
- **Dependencies**: `GdkPaintable`, `GdkSnapshot`, GTK symbolic color enum indexes.
- **Integration role**: Enables theme-aware symbolic icon rendering with consistent minimum color set.
- **Risks**: Hardcoded fallback palette may diverge from theme expectations if caller passes too few colors.
- **Study notes**: Verify consumers pass >=5 colors when they need full control over semantic tones.

### `sources/desktop/gtk/gtk/gtksymbolicpaintable.h`
- **Purpose**: Public interface declaration for symbolic paintables.
- **Key symbols/config**: vfuncs `snapshot_symbolic`, `snapshot_with_weight` (since 4.22); snapshot API functions.
- **Dependencies**: `gtktypes.h`, `GdkPaintable`.
- **Integration role**: Extension point for icon/paintable implementations that support symbolic recoloring.
- **Risks**: Implementers may omit `snapshot_with_weight`; callers should tolerate fallback to non-weighted rendering.
- **Study notes**: Inspect implementations (icons/SVG paintables) to see how weight is applied visually.

### `sources/desktop/gtk/gtk/gtktestatcontext.c`
- **Purpose**: Test accessibility context (`GtkTestATContext`) and utility assertions/helpers for validating accessible roles/properties/states/relations.
- **Key symbols/config**: debug logging hooks for state/platform changes; signals `update-caret-position`, `update-selection-bound`, `update-text-contents`; `gtk_test_accessible_check_*` helpers.
- **Dependencies**: `GtkATContext` internals, `GtkAccessible`/`GtkAccessibleText` internals, debug subsystem.
- **Integration role**: Test harness support for accessibility conformance and AT event validation.
- **Risks**: Check helpers assume `gtk_accessible_get_at_context()` non-null in some paths; misuse in partially initialized widgets can fail.
- **Study notes**: Useful for building regression tests around text caret/selection events and accessible value serialization.

### `sources/desktop/gtk/gtk/gtktestatcontext.h`
- **Purpose**: Public testing utilities/macros for accessibility assertions.
- **Key symbols/config**: assert macros for role/property/relation/state; check/has functions.
- **Dependencies**: `gtkatcontext.h`, accessible enums/types.
- **Integration role**: Ergonomic test API layered on `gtktestatcontext.c`.
- **Risks**: Macros evaluate varargs into formatted assertion messages; ensure expected value expressions are side-effect free.
- **Study notes**: Prefer these macros in GTK test suites for consistent failure diagnostics.

### `sources/desktop/gtk/gtk/gtktestatcontextprivate.h`
- **Purpose**: Private header for constructing `GtkTestATContext`.
- **Key symbols/config**: final type declaration; `gtk_test_at_context_new`.
- **Dependencies**: public test header + private AT context header.
- **Integration role**: Internal creation path for test accessibility backend.
- **Risks**: Private API, not for external use.
- **Study notes**: Find where GTK test setup selects this AT context implementation.

### `sources/desktop/gtk/gtk/gtktestutils.c`
- **Purpose**: GTK test utility implementations (init, draw synchronization, type registration listing).
- **Key symbols/config**: `gtk_test_init` (forces locale `en_US.UTF-8`), `gtk_test_widget_wait_for_draw`, `gtk_test_register_all_types` using generated `gtktypefuncs.inc`.
- **Dependencies**: GTK core init, GLib test framework, frame clock tick callbacks, generated type registration include.
- **Integration role**: Deterministic test environment bootstrap and helper utilities for GTK test binaries.
- **Risks**: Locale assumption may fail on systems missing `en_US.UTF-8`; warns but continues.
- **Study notes**: `wait_for_draw` pumps main context until a tick callback runs; good for async rendering sync points.

### `sources/desktop/gtk/gtk/gtktestutils.h`
- **Purpose**: Public declarations for GTK test utility API.
- **Key symbols/config**: `gtk_test_init`, `gtk_test_register_all_types`, `gtk_test_list_all_types`, `gtk_test_widget_wait_for_draw`.
- **Dependencies**: widget/spinbutton headers.
- **Integration role**: Header consumed by GTK tests and potentially external integration tests.
- **Risks**: Test-only utilities, not runtime app logic.
- **Study notes**: Use with GLib test harness (`g_test_*`) for end-to-end widget tests.

