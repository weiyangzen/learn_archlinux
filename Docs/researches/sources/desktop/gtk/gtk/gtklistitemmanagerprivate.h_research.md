# Research: sources/desktop/gtk/gtk/gtklistitemmanagerprivate.h

Source group: `group-010539-c8465cd9c850`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/gtklistitemmanager.c`
- **Purpose**: Core virtualization/state engine for list widgets. Maintains a red-black tree of `GtkListTile` nodes (items/headers/footers/removed spans), creates/recycles row/header widgets, and reconciles tree state with `GtkSelectionModel` changes.
- **Important symbols/config**:
  - `GtkListItemManager` fields: `model`, `has_sections`, `items` (`GtkRbTree`), `trackers`, function pointers (`split_func`, `create_widget`, `prepare_section`, `create_header_widget`).
  - `GtkListItemChange`: transient change-set with `deleted_items` hash and recycle queues for item/header widgets.
  - Tile ops: `gtk_list_item_manager_get_nth`, `gtk_list_tile_split`, `gtk_list_item_manager_gc_tiles`, area setters, nearest-tile search.
  - Model callbacks: `items-changed`, `selection-changed`, `notify::n-items`, `sections-changed`.
- **Dependencies / integration role**:
  - Depends heavily on `GtkRbTree` augmentation (`n_items`, bounding `area`, header/footer presence).
  - Bridges `GtkSelectionModel`/`GtkSectionModel` to concrete row/header widget lifecycle.
  - Used by `GtkListBase` subclasses (e.g., `GtkListView`) via callback hooks.
- **Risks**:
  - Complex state transitions (unmatched header/footer, removed tile GC, split/merge) are assertion-heavy and fragile if invariants are broken.
  - Tracker reposition logic under remove/add churn is subtle; wrong math can desync tracked widgets.
  - Recycling/deleted-item matching relies on item identity semantics.
- **Study notes**:
  - Read in phases: tile model/invariants -> change-set recycling -> model signal handlers.
  - Key mental model: many model items may be compressed into one tile until widget materialization is needed.

### `sources/desktop/gtk/gtk/gtklistitemmanagerprivate.h`
- **Purpose**: Private contract for list item manager/tile primitives.
- **Important symbols/config**:
  - `GtkListTileType` (`ITEM`, `HEADER`, `FOOTER`, `UNMATCHED_*`, `REMOVED`).
  - `GtkListTile` (`type`, `widget`, `n_items`, `area`) and `GtkListTileAugment`.
  - Public-private API for tile lookup, splitting, area updates, model/section toggling, and trackers.
- **Dependencies / integration role**:
  - Shared by list-base/list-view internals to manipulate tiles and query geometry.
- **Risks**:
  - Internal-only ABI; consumers must preserve tile invariants.
- **Study notes**:
  - Use this header as glossary before reading manager implementation.

### `sources/desktop/gtk/gtk/gtklistitemprivate.h`
- **Purpose**: Internal structure for `GtkListItem` backing objects used by list factories.
- **Important symbols/config**:
  - `GtkListItem` fields: `owner` (`GtkListItemWidget`), `child`, accessibility label/description, flags (`activatable`, `selectable`, `focusable`).
  - `gtk_list_item_do_notify()` for batched property-notify behavior.
- **Dependencies / integration role**:
  - Connects user-facing `GtkListItem` state to internal row widget (`GtkListItemWidget`).
- **Risks**:
  - Owner/child lifetime coupling can be error-prone if teardown ordering changes.
- **Study notes**:
  - Pair with `gtklistitemwidget.c` to see owner synchronization in practice.

### `sources/desktop/gtk/gtk/gtklistitemwidget.c`
- **Purpose**: Row widget class (`GtkListFactoryWidget` subclass) that hosts a `GtkListItem` object and forwards setup/update/teardown through factories.
- **Important symbols/config**:
  - Focus logic overrides: `focus`, `grab_focus`.
  - Factory hooks: `create_object`, `setup_object`, `update_object`, `teardown_object`.
  - `gtk_list_item_widget_set_child()` reparents current/new row child.
- **Dependencies / integration role**:
  - Sits between list item manager and list item factory/user code.
  - Updates accessibility props and row activatable/selectable/focusable flags.
- **Risks**:
  - Teardown currently force-clears user child (`FIXME` notes potential ownership concern).
  - Manual notify diffing for perf can miss edge cases if base update semantics change.
- **Study notes**:
  - Good place to understand row-object lifecycle and notify timing.

### `sources/desktop/gtk/gtk/gtklistitemwidgetprivate.h`
- **Purpose**: Private type declaration/API for `GtkListItemWidget`.
- **Important symbols/config**:
  - Type macros, trivial struct inheritance, constructors, `set_child`.
- **Dependencies / integration role**:
  - Included by list internals creating row widgets.
- **Risks**:
  - Minimal; mostly structural.
- **Study notes**:
  - Reference header; behavior lives in `.c`.

### `sources/desktop/gtk/gtk/gtklistlistmodel.c`
- **Purpose**: Adapter exposing arbitrary linked-list-like data as `GListModel`.
- **Important symbols/config**:
  - Callback suite: `get_first/get_next/get_previous/get_last/get_item`.
  - Internal position cache (`cache_pos`, `cache_item`) to optimize sequential/random access.
  - Mutation APIs: `item_added(_at)`, `item_removed(_at)`, `item_moved`, `clear`.
- **Dependencies / integration role**:
  - Bridges non-`GListModel` containers into GTK model ecosystem.
- **Risks**:
  - `find`-based mutations are O(n); large lists may degrade.
  - Cache correctness depends on accurate mutation notifications from caller.
- **Study notes**:
  - Important when integrating legacy data structures without rewriting storage.

### `sources/desktop/gtk/gtk/gtklistlistmodelprivate.h`
- **Purpose**: Private header for `GtkListListModel` API.
- **Important symbols/config**:
  - Constructor variants (with/without precomputed size), mutation methods.
- **Dependencies / integration role**:
  - Internal consumers can wrap custom list backends consistently.
- **Risks**:
  - Misusing position/item mutation helpers can desync view/model state.
- **Study notes**:
  - Read alongside `.c` for required callback semantics.

### `sources/desktop/gtk/gtk/gtklistview.c`
- **Purpose**: Main `GtkListView` widget implementation (`GtkListBase` subclass) for linear virtualized lists with optional section headers.
- **Important symbols/config**:
  - Limits: `GTK_LIST_VIEW_MAX_LIST_ITEMS` and `GTK_LIST_VIEW_EXTRA_ITEMS`.
  - Core vfuncs: split, create row/header widgets, allocation mapping, focus movement, rect-hit testing.
  - Public properties/signals: `model`, `factory`, `header-factory`, `show-separators`, `single-click-activate`, `enable-rubberband`, `tab-behavior`; signal `activate`; action `list.activate-item`.
  - Inert mode: disables factory usage when invisible/unrooted.
- **Dependencies / integration role**:
  - Uses `GtkListItemManager` for tile/tree lifecycle and widget materialization.
  - Integrates with `GtkListBase` for anchoring, scrolling, selection/focus behavior.
- **Risks**:
  - Height estimation for unseen rows uses median known row height; heterogeneous row heights can cause imperfect pre-layout/scroll behavior.
  - Factory swapping during root/show transitions requires careful consistency.
- **Study notes**:
  - Read with `GtkListBase` internals to understand full virtualization pipeline.

### `sources/desktop/gtk/gtk/gtklistview.h`
- **Purpose**: Public API for `GtkListView`.
- **Important symbols/config**:
  - Constructor and getter/setter surface for model/factories/separators/activation/rubberband/tab behavior/scroll-to.
  - Availability markers (`GDK_AVAILABLE_IN_*`).
- **Dependencies / integration role**:
  - Stable API boundary for applications.
- **Risks**:
  - Feature availability varies by GTK version (`header_factory`, `tab_behavior`, `scroll_to` since 4.12+).
- **Study notes**:
  - Use this header to verify API-level contracts independent of internals.

### `sources/desktop/gtk/gtk/gtklistviewprivate.h`
- **Purpose**: Private struct layout for `GtkListView`.
- **Important symbols/config**:
  - Internal fields: `item_manager`, `factory`, `header_factory`, booleans.
- **Dependencies / integration role**:
  - Internal implementation detail shared across listview source files.
- **Risks**:
  - Private layout changes are ABI-sensitive internally.
- **Study notes**:
  - Minimal, mostly for cross-file private access.

### `sources/desktop/gtk/gtk/gtkmagnifier.c`
- **Purpose**: Internal magnifier widget that snapshots another widget via `GtkWidgetPaintable`, with configurable magnification, coords, and optional resize-to-content.
- **Important symbols/config**:
  - Properties: `inspected`, `magnification`, `resize`.
  - Rendering: `gtk_magnifier_snapshot()` scales/translates snapshot around selected coordinates.
  - Uses CSS box content/border offsets when mapping magnified coordinates.
- **Dependencies / integration role**:
  - Depends on `GtkWidgetPaintable`, `GtkSnapshot`, CSS box internals.
  - Utility widget likely used in inspector/dev tooling contexts.
- **Risks**:
  - Coordinate clamping and int/double field mix (`x`,`y` stored as ints) may reduce precision.
  - Behavior depends on intrinsic paintable size availability.
- **Study notes**:
  - Snapshot transform ordering (translate/scale/translate) is key to understanding visible region.

### `sources/desktop/gtk/gtk/gtkmagnifierprivate.h`
- **Purpose**: Private API for `GtkMagnifier`.
- **Important symbols/config**:
  - Constructors/getters/setters for inspected widget, coords, magnification, resize.
- **Dependencies / integration role**:
  - Internal consumers manipulate magnifier state via this interface.
- **Risks**:
  - Private-only; no compatibility guarantees externally.
- **Study notes**:
  - Straightforward wrapper declarations over `.c` behavior.

### `sources/desktop/gtk/gtk/gtkmain.c`
- **Purpose**: GTK process-level initialization and central event dispatch machinery.
- **Important symbols/config**:
  - Init controls: `gtk_init`, `gtk_init_check`, `gtk_disable_setlocale`, portal-disabling APIs.
  - Debug flag system per display (`GTK_DEBUG`, `gtk_debug_keys`, `any_display_debug_flags_set`).
  - Locale/direction initialization (`gtk_get_locale_direction`, language/script inspection).
  - Event pipeline: event rewriting for grabs/toplevels, pointer/key target resolution, crossing synthesis, propagate logic, grab add/remove, current-event tracking.
  - Clipboard sync helper (`gtk_main_sync`).
- **Dependencies / integration role**:
  - Deeply tied to GDK/GSK, widget hierarchy, window groups, inspector, input stack.
  - Central choke point for runtime behavior and event semantics.
- **Risks**:
  - Extremely sensitive code paths: grab logic, event rewriting, and crossing synthesis can cause hard-to-debug input bugs.
  - Platform conditionals (Win32/Wayland/Unix) add divergent behavior.
- **Study notes**:
  - Best studied as two subsystems: initialization lifecycle, then event dispatch state machine.

### `sources/desktop/gtk/gtk/gtkmain.h`
- **Purpose**: Public declarations for GTK initialization/locale APIs.
- **Important symbols/config**:
  - `GTK_PRIORITY_RESIZE`, init/init_check/is_initialized, locale and portal toggles.
  - Win32 ABI-check wrappers/macros redefining `gtk_init`/`gtk_init_check`.
- **Dependencies / integration role**:
  - External app entrypoint surface for GTK bootstrap.
- **Risks**:
  - Calls like `gtk_disable_setlocale`/portal toggles must occur before initialization.
- **Study notes**:
  - API-level counterpart to `gtkmain.c`; use for ordering constraints.

### `sources/desktop/gtk/gtk/gtkmaplistmodel.c`
- **Purpose**: `GListModel` adapter that lazily maps each source item through user callback, with optional section passthrough.
- **Important symbols/config**:
  - `GtkMapListModelMapFunc`, backing `model`, map callback/user_data/destroy.
  - Lazy cache structure in `GtkRbTree` (`MapNode` spans with `n_items`; split to single node when mapped object needed).
  - Supports toggling map function at runtime (`has-map` property).
  - Forwards `items-changed` and `sections-changed`.
- **Dependencies / integration role**:
  - Integrates with generic list pipelines where on-demand transformation is needed.
  - Uses weak pointers to drop mapped objects when they die.
- **Risks**:
  - Map function type correctness is caller-enforced (GTK does not validate output type).
  - Mapping can be invoked multiple times for same logical item (by design).
  - Mutation logic over span tree is non-trivial.
- **Study notes**:
  - Key optimization idea: represent unmapped regions as spans, materialize only requested positions.

### `sources/desktop/gtk/gtk/gtkmaplistmodel.h`
- **Purpose**: Public API for `GtkMapListModel`.
- **Important symbols/config**:
  - Final type declaration, map function typedef, constructor, setters/getters.
- **Dependencies / integration role**:
  - Application-facing transformation model in GTK list model stack.
- **Risks**:
  - Contract clarity: callback ownership/type expectations are on caller.
- **Study notes**:
  - Read docs around callback transfer annotations carefully.

### `sources/desktop/gtk/gtk/gtkmarshalers.list`
- **Purpose**: Signature list for generated GLib marshaller functions used in signal invocation.
- **Important symbols/config**:
  - Enumerates argument/return signature combinations (`VOID:OBJECT,UINT`, `BOOLEAN:ENUM,...`, etc.).
- **Dependencies / integration role**:
  - Build-time input to `glib-genmarshal`; supports GTK signal system plumbing.
- **Risks**:
  - Incorrect or missing signature entries can break signal marshalling at runtime/build generation.
- **Study notes**:
  - Useful when adding new custom signal signatures not covered by standard marshallers.

