# Research: sources/desktop/gtk/gtk/gtkcolumnviewcellwidgetprivate.h

Source group: `group-010513-1f33ac4d54e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/gtkcolumnviewcellwidget.c`
- **Purpose:** Implements per-cell widget instances for `GtkColumnView`, as a `GtkListFactoryWidget` subclass that binds a `GtkColumnViewCell` object to a concrete child widget.
- **Important symbols/config:** `GtkColumnViewCellWidget` stores `column`, `next_cell`, `prev_cell` (intrusive unsorted list); key vfuncs are `focus`, `grab_focus`, `measure`, `size_allocate`, `get_request_mode`, plus factory hooks `create/setup/update/teardown_object`.
- **Dependencies:** Uses private column/row/cell internals (`gtkcolumnviewcolumnprivate.h`, `gtkcolumnviewrowwidgetprivate.h`, `gtkcolumnviewcellprivate.h`) and CSS box internals for fixed-width-to-content-width adjustment.
- **Integration role:** Bridges model updates (`position/item/selected`) from list machinery into `GtkColumnViewCell` notifications; registers/unregisters itself in column cell list for width measurement/resizing.
- **Risks:** Manual lifecycle coupling (`unset_column()` must be called before unparent/dispose); comments indicate known architectural gap (`no set_parent vfunc`) and “evil” external notifications during update path.
- **Study notes:** Focus logic is nuanced (widget vs child focus handoff, tab-forward/backward asymmetry); width logic clamps child allocation to `MAX(min,width)` to avoid truncating minimum child width.

### `sources/desktop/gtk/gtk/gtkcolumnviewcellwidgetprivate.h`
- **Purpose:** Private declaration surface for `GtkColumnViewCellWidget`.
- **Important symbols/config:** Constructor `gtk_column_view_cell_widget_new(column, inert)`, child setter, remove helper, intrusive list navigation (`get_next/get_prev`), `unset_column`.
- **Dependencies:** Depends on public `GtkColumnViewColumn` type; consumed by column/row internals.
- **Integration role:** Defines internal contract used by `GtkColumnViewColumn` and `GtkColumnViewRowWidget` to create/reorder/remove cell widgets.
- **Risks:** Exposes low-level ownership-sensitive APIs (`unset_column`, `remove`) that rely on caller ordering.
- **Study notes:** This header is intentionally private; behavior is controlled primarily by corresponding `.c` implementation and callers in column/row internals.

### `sources/desktop/gtk/gtk/gtkcolumnviewcolumn.c`
- **Purpose:** Core column model/controller object for `GtkColumnView`; holds column metadata, rendering factory, sorter, visibility and sizing state.
- **Important symbols/config:** Properties include `factory`, `title`, `sorter`, `visible`, `header-menu`, `resizable`, `expand`, `fixed-width`, `id`; caches `minimum_size_request`/`natural_size_request`; tracks `first_cell` for active row cells.
- **Dependencies:** Integrates with `GtkColumnView`, row widget/title widget, `GtkColumnViewSorter`, list base/update pipeline, and size-distribution/resizing paths.
- **Integration role:** Creates/removes cells when attached to a view and when visibility changes; owns header widget lifecycle; propagates factory/sorter/title/menu changes into existing UI instances.
- **Risks:** Heavy reliance on invariants (`view == NULL` and `first_cell == NULL` at dispose); intrusive cell list consistency is shared across files; factory type check in setter uses `GTK_LIST_ITEM_FACTORY(factory)` macro-style guard that is less explicit than `GTK_IS_LIST_ITEM_FACTORY`.
- **Study notes:** Width logic uses lazy cache invalidation via `gtk_column_view_column_queue_resize`; `fixed-width` bypasses dynamic measurement and affects both header and cells.

### `sources/desktop/gtk/gtk/gtkcolumnviewcolumn.h`
- **Purpose:** Public API for `GtkColumnViewColumn`.
- **Important symbols/config:** Public constructor/getters/setters for factory/title/sorter/visibility/header-menu/fixed-width/resizable/expand/id; versioned availability (`id` since 4.10).
- **Dependencies:** Public GTK types (`GtkColumnView`, `GtkSorter`, `GMenuModel`, `GtkListItemFactory`).
- **Integration role:** Application-facing configuration layer used by code building column views.
- **Risks:** API allows `NULL` in many places (factory/sorter/menu/title/id), so downstream code must handle nullability robustly.
- **Study notes:** Header enforces include discipline via `__GTK_H_INSIDE__`/`GTK_COMPILATION` guard.

### `sources/desktop/gtk/gtk/gtkcolumnviewcolumnprivate.h`
- **Purpose:** Private operational API for column internals.
- **Important symbols/config:** Hooks for binding to a view, position reorder, cell add/remove/list traversal, measurement/allocation, factory inert update, sort-notify.
- **Dependencies:** Couples column internals to `GtkColumnViewCellWidget` and view layout code.
- **Integration role:** Enables non-public coordination among view, row, header, and sorter subsystems.
- **Risks:** Private API exposes stateful operations that require strict call ordering (e.g., set view before creating cells, remove before dispose).
- **Study notes:** This file is the seam where public `GtkColumnViewColumn` object becomes mutable layout runtime state.

### `sources/desktop/gtk/gtk/gtkcolumnviewprivate.h`
- **Purpose:** Private API for `GtkColumnView` orchestration.
- **Important symbols/config:** Inert-mode query, header/list accessors, cross-axis measure/distribute helpers, focused-column state API.
- **Dependencies:** Row widget internals, sorter internals, list view and size request infrastructure.
- **Integration role:** Called by row/column/title widgets for measurement, focus tracking, and inert/factory behavior.
- **Risks:** Cross-file dependence on private functions means refactors must preserve semantics across multiple internal widgets.
- **Study notes:** Focus-column APIs are central to horizontal cell focus navigation in row widgets.

### `sources/desktop/gtk/gtk/gtkcolumnviewrow.c`
- **Purpose:** `GtkColumnViewRow` object (since 4.12) for row-level behavior and accessibility metadata, separate from individual cell content.
- **Important symbols/config:** Properties: `activatable`, `focusable`, `selectable`, `item`, `position`, `selected`, `accessible-label`, `accessible-description`; owner pointer links to runtime row widget.
- **Dependencies:** `GtkListItemBase` state via owner row widget, accessibility APIs, list factory widget toggles.
- **Integration role:** Exposes row policy controls to users/factories; syncs these flags into row widget behavior when bound.
- **Risks:** Owner-coupled behavior means many getters/setters are no-ops/unbound fallbacks when `owner == NULL`; selected state is model-driven and not directly settable.
- **Study notes:** `gtk_column_view_row_do_notify()` mirrors item/position/selected diffs for external observers and is invoked from row-widget update lifecycle.

### `sources/desktop/gtk/gtk/gtkcolumnviewrow.h`
- **Purpose:** Public API for `GtkColumnViewRow`.
- **Important symbols/config:** Accessors for bound item/position/selected plus row interaction flags and accessibility strings; declared as internal type but exposed API since 4.12.
- **Dependencies:** Core GTK types only.
- **Integration role:** Intended for row factory setup/bind callbacks to configure row behavior.
- **Risks:** Consumers must account for unbound state (`item == NULL`, invalid position).
- **Study notes:** Strongly complements `GtkColumnViewColumn` API: row-level policy vs column/cell rendering policy.

### `sources/desktop/gtk/gtk/gtkcolumnviewrowprivate.h`
- **Purpose:** Private struct definition and internals for `GtkColumnViewRow`.
- **Important symbols/config:** Struct stores `owner`, accessibility strings, and three boolean flags; private ctor and notify helper.
- **Dependencies:** Depends on row widget private type.
- **Integration role:** Shared state contract between row object and row widget lifecycle.
- **Risks:** Ownership comment (“owner has a reference”) highlights ref/lifecycle sensitivity.
- **Study notes:** Minimal private API; most logic is in `gtkcolumnviewrow.c` and row-widget binding code.

### `sources/desktop/gtk/gtk/gtkcolumnviewrowwidget.c`
- **Purpose:** Runtime row container widget for both data rows and header row; also a `GtkListFactoryWidget`.
- **Important symbols/config:** Distinguishes header via CSS name `"header"`; custom focus traversal (`gtk_column_view_next_focus_widget`, `focus`, `grab_focus`, `set_focus_child`), row/object bind hooks, measure/allocate by column allocations.
- **Dependencies:** `GtkColumnView` private APIs (focused column, tab behavior, width distribution), cell/title widgets, list item base/factory internals.
- **Integration role:** Hosts per-column children in each row; propagates list item updates to child cells; aligns children using column header allocations.
- **Risks:** Behavior depends on CSS-name sentinel for header detection; focus logic is complex and tightly coupled to `GtkColumnView` focus-column state.
- **Study notes:** Keyboard model intentionally supports lateral navigation with Left/Right key bindings and RTL-aware direction mapping.

### `sources/desktop/gtk/gtk/gtkcolumnviewrowwidgetprivate.h`
- **Purpose:** Private type/API declaration for row widget.
- **Important symbols/config:** Constructor `gtk_column_view_row_widget_new(factory, is_header)` and child add/reorder/remove operations.
- **Dependencies:** `GtkListFactoryWidget` private base.
- **Integration role:** Called by view/column code to manage header and row child composition.
- **Risks:** Child removal has side effects (cell unsets column) implemented in `.c`; callers must use provided helper, not raw unparenting.
- **Study notes:** Very small API, but central structural primitive for `GtkColumnView` rendering tree.

### `sources/desktop/gtk/gtk/gtkcolumnviewsorter.c`
- **Purpose:** Implements `GtkColumnViewSorter`, a composite sorter that tracks primary/secondary column sort stack and inversion state.
- **Important symbols/config:** Internal `Sorter` tuple `{column, sorter, inverted, changed_id}` stored in `GSequence`; properties `primary-sort-column` and `primary-sort-order`; compare/order virtuals delegate through sequence.
- **Dependencies:** `GtkSorter` base class, column private API (`get_sorter`, `notify_sort`), GSequence and signal wiring.
- **Integration role:** Powers column-header click sorting behavior and persistence/restore of multi-column sort precedence.
- **Risks:** Strong lifecycle invariant: sequence must be empty at dispose (columns expected gone first); signal-disconnect correctness in `free_sorter` is critical.
- **Study notes:** `add_column()` toggles inversion if same column already primary; otherwise moves column to front, preserving secondary sort columns for tie-breaking.

### `sources/desktop/gtk/gtk/gtkcolumnviewsorter.h`
- **Purpose:** Public API for interrogating active column-view sorting state.
- **Important symbols/config:** Get primary column/order, count of sort columns, and nth sort column with order (since 4.10).
- **Dependencies:** Public `GtkSorter`, `GtkColumnViewColumn`, `GtkSortType`.
- **Integration role:** Enables apps to persist/restore user sort configurations.
- **Risks:** `get_nth_sort_column` requires valid `sort_order` output pointer in caller usage patterns.
- **Study notes:** Read-only API by design; mutation occurs via `GtkColumnView` interactions, not through this header directly.

### `sources/desktop/gtk/gtk/gtkcolumnviewsorterprivate.h`
- **Purpose:** Private mutating API for column-view sorter.
- **Important symbols/config:** Constructor plus add/remove/set/clear/get current sort column helpers.
- **Dependencies:** Tied to column private behavior.
- **Integration role:** Used by view/title internals to implement header-click sorting and column lifecycle cleanup.
- **Risks:** External misuse could desync header indicators without paired notify/update calls.
- **Study notes:** Distinguishes “set single column state” (`set_column`) from “stacked behavior” (`add_column`).

### `sources/desktop/gtk/gtk/gtkcolumnviewtitle.c`
- **Purpose:** Column header widget implementation (`GtkColumnViewTitle`) showing title text, sort indicator, and optional context menu.
- **Important symbols/config:** Holds `column`, internal box/label/sort icon, lazily-created popover menu; click gesture: primary toggles sort, secondary opens menu.
- **Dependencies:** Column/view/sorter private APIs, CSS box sizing helpers, built-in icon widget, popover menu, gesture controller.
- **Integration role:** Visual/interactive header endpoint for sorting and per-column menu actions; updates indicator classes (`ascending/descending/unsorted`) based on sorter state.
- **Risks:** Menu model changes invalidate popup via `set_menu` clearing only; menu recreated lazily on next open; relies on column having a live view for sorter interaction.
- **Study notes:** Measurement/allocation mirrors cell widget fixed-width behavior to keep header and cells width-compatible.

### `sources/desktop/gtk/gtk/gtkcolumnviewtitleprivate.h`
- **Purpose:** Private declarations for column header widget internals.
- **Important symbols/config:** Constructor, setters for title/menu, sort-state updater, back-reference getter to owning column.
- **Dependencies:** Column public type.
- **Integration role:** Used by column and row-widget internals when creating/reordering header cells.
- **Risks:** Private API assumes caller manages lifecycle in sync with column/view attachment.
- **Study notes:** Thin declaration layer; behavior concentrated in title `.c`.

### `sources/desktop/gtk/gtk/gtkcomposetable.c`
- **Purpose:** Parses/normalizes compose-key sequences, builds compact lookup tables, and caches serialized compose data for GTK IM context.
- **Important symbols/config:** `GtkComposeParser` with hash of sequence→UTF-8 value; `MAX_COMPOSE_LEN=20`; cache format magic/version (`GtkComposeTable`, version `4`); include substitution tokens `%H/%L/%S`.
- **Dependencies:** GLib/GIO/GDK keyval utilities, UTF-8 normalization, filesystem APIs, builtin compose table symbol, `gtk_check_algorithmically()` dead-key composition.
- **Integration role:** Supplies fast compose sequence resolution (`gtk_compose_table_check`, prefix probing, foreach export) used by input method handling.
- **Risks:** File parsing and include recursion handling are defensive but still sensitive to malformed compose files; rewrite heuristic for old caches modifies user files; many size/overflow boundaries use 16-bit storage and can reject large tables.
- **Study notes:** Table encoding is two-part (index + packed sequence/value tail) with short-value inline optimization and string pool fallback via high-bit marker.

### `sources/desktop/gtk/gtk/gtkcomposetable.h`
- **Purpose:** Public/internal header defining `GtkComposeTable` layout and compose-table APIs.
- **Important symbols/config:** Structure fields (`data`, `char_data`, sizing metadata, `id`); constructors from file/data; lookup and iteration APIs; algorithmic compose helper.
- **Dependencies:** GLib types; consumed by IM context code.
- **Integration role:** Contract for producing and querying precomputed compose mappings.
- **Risks:** Exposes raw struct fields (not opaque), so ABI/layout stability is sensitive.
- **Study notes:** Header comments document packed representation clearly; useful when tracing binary search logic in `.c`.

### `sources/desktop/gtk/gtk/gtkconfig.h.meson`
- **Purpose:** Meson template generating `gtkconfig.h` with compile-time feature flags.
- **Important symbols/config:** `#mesondefine GTK_ACCESSIBILITY_ATSPI`; include guards and GTK include-discipline guard.
- **Dependencies:** Meson configure step and GLib basics.
- **Integration role:** Central generated config header consumed during GTK compilation to toggle optional accessibility backend support.
- **Risks:** Misconfigured Meson option propagates broadly via generated header.
- **Study notes:** Minimal file, but important for feature gating and reproducible build configs.

### `sources/desktop/gtk/gtk/gtkconstraint.c`
- **Purpose:** Implements `GtkConstraint` object and `GtkConstraintTarget` interface for linear constraint relations in `GtkConstraintLayout`.
- **Important symbols/config:** Construct-only properties define equation terms: target/source + attributes + relation + multiplier + constant + strength; helper constructors for full relation or constant-only relation.
- **Dependencies:** Constraint solver private API (`attach/detach` path), widget/type enums, GObject property system.
- **Integration role:** Immutable semantic constraint descriptors that get attached to solver rows/refs by layout engine.
- **Risks:** `detach()` depends on valid solver/reference pairing; property values are set directly in construct path, so caller validation is crucial.
- **Study notes:** Public API is intentionally read-only after creation; mutation happens by replacing constraints, not editing in place.

### `sources/desktop/gtk/gtk/gtkconstraint.h`
- **Purpose:** Public declarations for `GtkConstraint` and `GtkConstraintTarget`.
- **Important symbols/config:** Interface and final type declarations; constructors; getters; state predicates (`is_required`, `is_attached`, `is_constant`).
- **Dependencies:** GTK enum/type headers.
- **Integration role:** Application-facing entry point for defining constraint equations in layouts.
- **Risks:** Callers can pass `NULL` source/target in constructors; semantics rely on layout default target/source behavior.
- **Study notes:** Strength is numeric and supports symbolic constants; useful for soft vs required constraints.

### `sources/desktop/gtk/gtk/gtkconstraintexpression.c`
- **Purpose:** Private algebra layer for constraint solver: variables, variable sets/pairs, linear expressions, iterators, and expression builder utilities.
- **Important symbols/config:** Variable kinds (`dummy/objective/slack/regular`), reference-counted boxed structs, term hash+linked-list representation, mutation-age guards on iterators, builder op state (`PLUS/MINUS/MULTIPLY/DIVIDE`).
- **Dependencies:** Constraint solver private callbacks (`note_added_variable`, `note_removed_variable`), GLib hash/sequence/rc-box utilities.
- **Integration role:** Core manipulation primitives used by simplex/tableau solving: substitution, pivot subject changes, coefficient updates, expression combination.
- **Risks:** Numeric tolerance (`G_APPROX_VALUE(..., 0.001)`) affects term elimination stability; iterator age assertions will abort on concurrent mutation; `sort_by_variable_id` returns `va->_id - vb->_id` as `int` (possible overflow/truncation for very large ids); `gtk_constraint_variable_init` sets interned prefix then resets `prefix` to `NULL` (looks suspicious and may discard intended metadata).
- **Study notes:** Expression stores both hash (fast lookup) and linked order list (deterministic iteration); builder is simple and stateful, not a full parser, so call ordering matters.

