# Research: sources/desktop/gtk/gtk/gtklistfactorywidgetprivate.h

Source group: `group-010538-e9b5f3063435`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtklistbox.c`
- **Purpose:** Full `GtkListBox`/`GtkListBoxRow` implementation: row lifecycle, filtering/sorting/headers, selection, focus/navigation, measuring/allocation, gestures, model binding, and accessibility/CSS integration.
- **Important symbols/config:** `GtkListBox` state (`children` as `GSequence`, `header_hash`, `selected_row`, `cursor_row`, `bound_model`, callbacks for sort/filter/header); `GtkListBoxRowPrivate` (`iter`, `header`, `selected/visible/activatable/selectable`, geometry cache `y/height`); properties (`selection-mode`, `activate-on-single-click`, `accept-unpaired-release`, `show-separators`, `tab-behavior`); signals (`row-selected`, `selected-rows-changed`, `row-activated`, cursor move/toggle/select actions).
- **Dependencies:** Core GTK widget/event system, `GtkGestureClick`, `GtkScrollable`/`GtkAdjustment`, `GtkBuildable`, `GtkActionable` + `GtkActionHelper`, accessibility APIs, GLib containers (`GSequence`, `GHashTable`, `GListModel`).
- **Integration role:** Legacy/manual list container path (non-factory) with direct child rows, plus optional `GListModel` binding (`gtk_list_box_bind_model`) and create-widget callback; emits keybinding/action signals consumed by app code.
- **Risks:** Complex state coupling (selection + cursor + visibility + headers); model-binding mode is incompatible with sort/filter funcs (warning-only guard); header ownership/hash bookkeeping is subtle; reentrancy around activation handled partly via `g_object_ref()` in click release.
- **Study notes:** Track invariants around `ROW_PRIV(row)->iter`, `visible` vs `child_visible`, and when headers are reparented/unparented; keyboard behavior is driven via `move-cursor` signal bindings plus `tab_behavior`; size allocation caches row Y/height for hit-testing and page movement.

## `sources/desktop/gtk/gtk/gtklistbox.h`
- **Purpose:** Public API contract for `GtkListBox` and `GtkListBoxRow`.
- **Important symbols/config:** Callback typedefs (`GtkListBoxFilterFunc`, `SortFunc`, `UpdateHeaderFunc`, `CreateWidgetFunc`), selection/sort/filter/header invalidation APIs, model binding API, row child/header/selectable/activatable APIs, tab behavior API (since 4.18), visibility/version macros (`GDK_AVAILABLE_IN_*`).
- **Dependencies:** `GtkWidget`, `GtkAdjustment`, `GListModel`, GTK type system/macros.
- **Integration role:** Main consumer-facing header for applications and language bindings.
- **Risks:** API allows multiple interaction styles (manual rows vs model binding); docs indicate constraints but enforcement is mostly runtime checks/warnings.
- **Study notes:** Version tags highlight feature timeline (`remove_all` 4.12, tab behavior 4.18); useful map for ABI compatibility audits.

## `sources/desktop/gtk/gtk/gtklistfactorywidget.c`
- **Purpose:** Internal widget (`GtkListItemBase` subclass) that hosts factory-managed list item objects and translates user input to list actions.
- **Important symbols/config:** Private fields (`factory`, `object`, `single_click_activate`, `selectable`, `activatable`); class virtuals (`create_object/setup_object/update_object/teardown_object`); action hooks (`listitem.select`, `listitem.scroll-to`); activation keybinding signal (`activate-keybinding`).
- **Dependencies:** `GtkListItemFactory` internals, `GtkListItemBase`, gesture/motion controllers, `GtkListBase` action namespace (`list.select-item`, `list.activate-item`, `list.scroll-to-item`).
- **Integration role:** Input/event bridge between row-like widgets and list container actions in factory-driven views (e.g., list/grid views).
- **Risks:** Selection/activation semantics depend on modifier state and platform (`Ctrl`/`Meta`); hover-triggered selection when single-click-activate is enabled can surprise if not expected by containing view.
- **Study notes:** Update path uses factory `update` with unbind/bind flags based on item identity changes; object ownership relies on setup/teardown symmetry assertions.

## `sources/desktop/gtk/gtk/gtklistfactorywidgetprivate.h`
- **Purpose:** Private type/class definition for `GtkListFactoryWidget`.
- **Important symbols/config:** Class vfunc contract for object lifecycle (`create/setup/update/teardown`) and `activate_signal`; setters/getters for factory and behavior flags.
- **Dependencies:** `gtklistitembaseprivate.h`, `GtkListItemFactory`.
- **Integration role:** Extension point for internal list widgets that need specialized per-item wrapper objects.
- **Risks:** Internal ABI only; misuse of vfunc contract could desync `priv->object` lifecycle.
- **Study notes:** Parameter name in `set_selectable` declaration uses `activatable` identifier (name typo only, type is `gboolean`).

## `sources/desktop/gtk/gtk/gtklistheader.c`
- **Purpose:** `GtkListHeader` object implementation representing section headers for list widgets.
- **Important symbols/config:** Properties `child`, `item`, `start`, `end`, `n-items`; `owner` link to `GtkListHeaderWidget`; `gtk_list_header_do_notify()` for selective property notifications.
- **Dependencies:** `GtkListHeaderBase` getters via owner, GTK widget ownership for header child.
- **Integration role:** Public-facing header model object managed through list item factories, analogous to `GtkListItem` but for sections.
- **Risks:** Owner coupling is strict (`dispose` asserts `owner == NULL`); incorrect bind/unbind sequencing would leak or assert.
- **Study notes:** `n-items` derived dynamically from `end - start`; unbound state returns invalid position/`NULL`.

## `sources/desktop/gtk/gtk/gtklistheader.h`
- **Purpose:** API declaration for `GtkListHeader`.
- **Important symbols/config:** Internal-type declaration macro, getters for item/start/end/count, child setter/getter.
- **Dependencies:** GTK types, widget type for child.
- **Integration role:** Exposes section-header API surface to toolkit consumers/factory code.
- **Risks:** Minimal; behavior depends on backing owner lifecycle not visible in this header.
- **Study notes:** Marked `GDK_AVAILABLE_IN_4_12`; helps identify when section-header factory support entered GTK4.

## `sources/desktop/gtk/gtk/gtklistheaderbase.c`
- **Purpose:** Base widget class storing section metadata (`item/start/end`) with overridable update behavior.
- **Important symbols/config:** Private state fields, virtual `update` method, `gtk_list_header_base_update()` change guard.
- **Dependencies:** GTK widget base class, GObject ownership helpers.
- **Integration role:** Shared infrastructure for concrete header widgets (`GtkListHeaderWidget`).
- **Risks:** Derived classes must keep base state consistent when overriding `update`.
- **Study notes:** Default update only mutates stored state; no notifications here (delegated to higher layer).

## `sources/desktop/gtk/gtk/gtklistheaderbaseprivate.h`
- **Purpose:** Private class contract for header-base widgets.
- **Important symbols/config:** Type macros, class vfunc `update`, state accessors (`get_start/get_end/get_item`), update entrypoint.
- **Dependencies:** `GtkWidget`.
- **Integration role:** Internal abstraction used by header widget/factory pipeline.
- **Risks:** Private ABI; callers must treat this as internal-only.
- **Study notes:** Mirrors `GtkListItemBase` pattern for section metadata.

## `sources/desktop/gtk/gtk/gtklistheaderprivate.h`
- **Purpose:** Private struct definition for `GtkListHeader`.
- **Important symbols/config:** Concrete fields: `owner` (`GtkListHeaderWidget*`, owning ref noted) and `child`; helper declarations (`gtk_list_header_new`, `gtk_list_header_do_notify`).
- **Dependencies:** `gtklistheaderwidgetprivate.h`.
- **Integration role:** Binds public header object to internal widget instance.
- **Risks:** Tight bidirectional relationship; requires disciplined teardown to avoid stale owner pointers.
- **Study notes:** Useful for tracing why public getters proxy through owner/base.

## `sources/desktop/gtk/gtk/gtklistheaderwidget.c`
- **Purpose:** Concrete widget for displaying section headers using a `GtkListItemFactory`.
- **Important symbols/config:** Private fields (`factory`, `header`), setup/teardown/update glue callbacks, overridden `GtkListHeaderBase::update`, `set_child`, CSS name `header`, accessible role `ROW_HEADER`.
- **Dependencies:** `GtkListHeaderBase`, `GtkListHeader`, `GtkListItemFactory`, `GtkBinLayout`, list-base metadata.
- **Integration role:** Runtime adapter that keeps `GtkListHeader` object and visible widget child in sync during bind/rebind/unbind.
- **Risks:** Manual notification diffing in update path is performance-motivated but easy to regress; lifecycle symmetry enforced via assertions.
- **Study notes:** Update computes per-property notify flags before mutating base state, then emits targeted notifications on the `GtkListHeader` object.

## `sources/desktop/gtk/gtk/gtklistheaderwidgetprivate.h`
- **Purpose:** Private declarations for `GtkListHeaderWidget`.
- **Important symbols/config:** Constructor `gtk_list_header_widget_new(factory)`, factory setter, child setter.
- **Dependencies:** `GtkListHeaderBase`, `GtkListItemFactory`.
- **Integration role:** Internal API used by list implementations to create/manage section header widgets.
- **Risks:** None beyond standard private-API coupling.
- **Study notes:** Thin header; behavior lives entirely in `.c`.

## `sources/desktop/gtk/gtk/gtklistitem.c`
- **Purpose:** `GtkListItem` object implementation used by factory-based list/grid widgets.
- **Important symbols/config:** Properties for binding (`item`, `position`, `selected`), behavior flags (`selectable`, `activatable`, `focusable`), content (`child`), accessibility text (`accessible-label/description`), helper notify function.
- **Dependencies:** `GtkListItemBase` owner linkage, `GtkListFactoryWidget` setters, `GtkColumnViewCell` special-case path, accessibility property updates.
- **Integration role:** Application-facing per-item handle populated in factory setup/bind signals; drives child widget reuse and row behavior.
- **Risks:** State split between `GtkListItem` and owner widget can desync if owner lifecycle is mishandled; non-selectable items may still remain selected by model (explicitly documented).
- **Study notes:** `set_child()` includes compatibility workaround adjusting focusability when not explicitly set.

## `sources/desktop/gtk/gtk/gtklistitem.h`
- **Purpose:** Public API declaration for `GtkListItem`.
- **Important symbols/config:** Getter/setter surface for item metadata, child widget, selectable/activatable/focusable, accessible label/description.
- **Dependencies:** GTK type macros and widget types.
- **Integration role:** Main contract apps use inside `GtkListItemFactory` callbacks.
- **Risks:** Semantics (especially selection ownership by model/view) are behavioral, not enforced by type system.
- **Study notes:** `focusable` and accessibility text APIs are versioned at 4.12.

## `sources/desktop/gtk/gtk/gtklistitembase.c`
- **Purpose:** Internal base widget carrying current list item binding (`item`, `position`, `selected`) with virtual update hook.
- **Important symbols/config:** `gtk_list_item_base_update()` guard and state-flag sync (`GTK_STATE_FLAG_SELECTED`), a11y selected-state update.
- **Dependencies:** `GtkWidget`, accessibility state API, GObject ref management.
- **Integration role:** Shared low-level state carrier used by `GtkListFactoryWidget` and similar internals.
- **Risks:** Reentrancy concern noted in code (`selected` local not trusted post-update); subclasses must preserve invariants.
- **Study notes:** A11y selected state is always pushed after update for side effects, relying on a11y layer deduplication.

## `sources/desktop/gtk/gtk/gtklistitembaseprivate.h`
- **Purpose:** Private declaration of `GtkListItemBase`.
- **Important symbols/config:** Type macros, class vfunc `update(position,item,selected)`, update function and state accessors.
- **Dependencies:** `GtkWidget`.
- **Integration role:** Internal polymorphic base for list item wrapper widgets.
- **Risks:** Internal ABI only.
- **Study notes:** Structural twin of `GtkListHeaderBase` for item rows.

## `sources/desktop/gtk/gtk/gtklistitemfactory.c`
- **Purpose:** Base `GtkListItemFactory` implementation and virtual dispatch wrappers.
- **Important symbols/config:** Class methods `setup/teardown/update`; default implementations call optional callback `func`.
- **Dependencies:** Factory private header and `GtkListItem` internals.
- **Integration role:** Core abstraction used by list/grid widgets and concrete factories (`BuilderListItemFactory`, `SignalListItemFactory`, etc.).
- **Risks:** Minimal in base class; correctness is delegated to subclasses overriding lifecycle methods.
- **Study notes:** `update()` wrapper enforces `G_IS_OBJECT(item)`; setup/teardown allow bind/unbind semantics via boolean flags.

## `sources/desktop/gtk/gtk/gtklistitemfactory.h`
- **Purpose:** Public type declaration for `GtkListItemFactory`.
- **Important symbols/config:** Type macros + `gtk_list_item_factory_get_type()`, autoptr cleanup.
- **Dependencies:** GDK/GTK core types.
- **Integration role:** Public anchor type used by list view APIs to accept factories.
- **Risks:** API is intentionally minimal; concrete behavior hidden in subclasses.
- **Study notes:** No direct public setup/update APIs exposed here (those are private/internal).

## `sources/desktop/gtk/gtk/gtklistitemfactoryprivate.h`
- **Purpose:** Private class layout and internal dispatch API for `GtkListItemFactory`.
- **Important symbols/config:** Vfunc signatures with bind/unbind flags and callback trampoline, internal wrappers `gtk_list_item_factory_setup/teardown/update`.
- **Dependencies:** `gtklistitem.h`, `gtklistitemwidgetprivate.h`.
- **Integration role:** Internal contract concrete factories and item/header widgets rely on for lifecycle orchestration.
- **Risks:** Requires strict pairing of setup/teardown and correct bind/unbind flags to avoid stale bindings or leaked child state.
- **Study notes:** Good starting point for tracing factory-driven widget reuse paths end-to-end.

