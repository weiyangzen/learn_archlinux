# Research: sources/desktop/gtk/gtk/gtkpopovermenubarprivate.h

Source group: `group-010546-308ee6b9d8f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gtk/gtkplacesviewrow.c`
- **Purpose:** Implements `GtkPlacesViewRow`, a `GtkListBoxRow` used by places/storage UIs (GTK and Nautilus-shared) to show icon/name/path, mount/eject state, and available space.
- **Important symbols/config:** GObject properties (`icon`, `name`, `path`, `volume`, `mount`, `file`, `is-network`), async space measurement (`measure_available_space*`), busy UI (`gtk_places_view_row_set_busy`), network-specific tooltip/eject semantics.
- **Dependencies:** GIO (`GFile`, `GMount`, `GVolume`, `g_file_query_filesystem_info_async`), GTK template children (`gtkplacesviewrow.ui`), i18n (`dngettext`).
- **Integration role:** Used by higher-level places views to bind storage entities to row UI and expose eject button/mount/volume/file accessors.
- **Risks:** In `measure_available_space`, volume path uses `g_mount_get_root (row->mount)` after resolving local `mount`; this looks inconsistent and can skip/invalidly query when `row->mount` is `NULL`.
- **Study notes:** Track lifecycle of `GCancellable` across repeated property updates; confirm mount-stack visibility rules when mount/busy states toggle.

## FILE: `sources/desktop/gtk/gtk/gtkplacesviewrowprivate.h`
- **Purpose:** Private API declaration for `GtkPlacesViewRow`.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE`, constructor `gtk_places_view_row_new`, getters (`get_mount/volume/file/eject_button`), state mutators (`set_busy`, `set_is_network`), size-group hooks.
- **Dependencies:** GTK widget types (`GtkListBoxRow`, `GtkSizeGroup`) and GIO types (`GMount`, `GVolume`, `GFile`).
- **Integration role:** Internal header for GTK internals (and guarded inclusion path) to consume row behavior.
- **Risks:** Private header but includes direct methods that consumers may treat as stable if leaked.
- **Study notes:** Compare with public places APIs to see where this row is instantiated and property-bound.

## FILE: `sources/desktop/gtk/gtk/gtkpointerfocus.c`
- **Purpose:** Manages pointer-focus tracking object (`GtkPointerFocus`) for a device/sequence in a toplevel.
- **Important symbols/config:** Manual refcounting (`ref/unref`), weak-ref target invalidation (`target_destroyed`), effective target logic with implicit grab, coordinate-based repicking via `gtk_widget_pick`.
- **Dependencies:** GTK widget tree, `GtkWindow`, GDK device/event sequence.
- **Integration role:** Input routing primitive used by pointer/event handling internals.
- **Risks:** Manual refcounting (not `GObject`) increases misuse risk; callers must maintain strict ownership.
- **Study notes:** `get_effective_target` behavior is key for grab semantics; verify call-sites set coordinates before repick.

## FILE: `sources/desktop/gtk/gtk/gtkpointerfocusprivate.h`
- **Purpose:** Private struct and function declarations for pointer focus tracking.
- **Important symbols/config:** `_GtkPointerFocus` fields (`device`, `sequence`, `toplevel`, `target`, `grab_widget`, `x/y`), API for target/grab/coordinates/effective target.
- **Dependencies:** GTK/GDK base types only.
- **Integration role:** Shared internal contract across GTK input subsystems.
- **Risks:** Raw struct exposed privately means tight coupling to layout and direct field semantics.
- **Study notes:** Useful as a map when tracing pointer focus transitions in window event dispatch.

## FILE: `sources/desktop/gtk/gtk/gtkpopcountprivate.h`
- **Purpose:** Private popcount helper with compiler/platform-specific fast paths.
- **Important symbols/config:** `gtk_popcount` via MSVC `__popcnt`, GCC/Clang `__builtin_popcount`, portable bithack fallback.
- **Dependencies:** Compiler intrinsics and `guint32`/`guint`.
- **Integration role:** Micro-utility for bitset-heavy internals requiring efficient population counts.
- **Risks:** Conditional compilation branches may diverge behavior/perf across toolchains.
- **Study notes:** Validate include-order/type availability where this header is used; function-like macro on GCC/Clang path can affect debugging.

## FILE: `sources/desktop/gtk/gtk/gtkpopover.c`
- **Purpose:** Full `GtkPopover` implementation: popup surface creation, anchoring/layout, arrow rendering, focus/keyboard behavior, autohide/modal behavior, mnemonics handling.
- **Important symbols/config:** Private state (`GtkPopoverPrivate`), properties (`pointing-to`, `position`, `autohide`, `default-widget`, `has-arrow`, `mnemonics-visible`, `child`, `cascade-popdown`), signals (`closed`, `activate-default`), `GtkNative` interface hooks, popup layout + flip detection.
- **Dependencies:** Heavy GTK/GDK/GSK/CSS internals, popup surface APIs, event controllers, shortcut manager/buildable interfaces.
- **Integration role:** Core popup primitive used directly and by `GtkPopoverMenu`, menu bar items, and custom attached-popover widgets.
- **Risks:** High complexity around geometry transforms, anchor flipping, and input region shaping; regressions likely in edge cases (RTL, shadows, transformed parents, resize constraints).
- **Study notes:** Follow lifecycle order `show/realize/present/map/layout/snapshot/unmap/unrealize`; examine `present_popup` + `gtk_popover_native_layout` together when debugging position issues.

## FILE: `sources/desktop/gtk/gtk/gtkpopover.h`
- **Purpose:** Public API for `GtkPopover`.
- **Important symbols/config:** Type macros, constructor, child/position/autohide/arrow/mnemonics/offset/cascade APIs, popup/popdown, `gtk_popover_present`.
- **Dependencies:** Public GTK widget and `GdkRectangle`/`GtkPositionType`.
- **Integration role:** Stable consumer-facing contract for popover behavior.
- **Risks:** API includes behavior-sensitive toggles (`autohide`, `offset`, `cascade-popdown`) that can surprise callers if changed at runtime.
- **Study notes:** Cross-check property notifications (`EXPLICIT_NOTIFY`) and runtime side effects in implementation.

## FILE: `sources/desktop/gtk/gtk/gtkpopoverbin.c`
- **Purpose:** Implements `GtkPopoverBin` (since 4.22), a single-child container that owns/presents a popover and optionally handles context-menu-like input.
- **Important symbols/config:** Properties (`child`, `popover`, `menu-model`, `handle-input`), action `menu.popup`, gestures (`click`, `long-press`), keyboard trigger (`Menu`/`Shift+F10`), auto-generated popover from `GMenuModel`.
- **Dependencies:** `GtkPopover`, `GtkPopoverMenu`, controllers/gestures/shortcut APIs, buildable interface.
- **Integration role:** Higher-level convenience wrapper to attach context/popover behavior to arbitrary content widgets.
- **Risks:** Property coupling (`set_menu_model` clears/overrides `popover`) can surprise integrators; input handling installs/removes controllers dynamically.
- **Study notes:** Track `has-open-popup` CSS class toggled by popover map/unmap for styling states.

## FILE: `sources/desktop/gtk/gtk/gtkpopoverbin.h`
- **Purpose:** Public API for `GtkPopoverBin`.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE`, APIs for child/popover/menu-model/popup/popdown/handle-input.
- **Dependencies:** Public GTK types and `GtkPopover`.
- **Integration role:** Consumer entry point for 4.22 popover-bin patterns.
- **Risks:** Menu-model and explicit popover are mutually affecting; callers should avoid contradictory setup.
- **Study notes:** Version guard (`GDK_AVAILABLE_IN_4_22`) indicates newer API surface.

## FILE: `sources/desktop/gtk/gtk/gtkpopovercontent.c`
- **Purpose:** Private `GtkPopoverContent` widget used as `GtkPopover` content container.
- **Important symbols/config:** Overrides `css_changed` to queue parent resize when `box-shadow` changes; finalize unparents all children.
- **Dependencies:** GTK private CSS change APIs and widget internals.
- **Integration role:** Encapsulates popover content area behavior and CSS node naming (`contents`).
- **Risks:** Relies on parent being popover-like for resize semantics.
- **Study notes:** Key for understanding why shadow/style changes trigger full popover re-layout.

## FILE: `sources/desktop/gtk/gtk/gtkpopovercontentprivate.h`
- **Purpose:** Private type declaration for `GtkPopoverContent`.
- **Important symbols/config:** Full type macros, class structs, `gtk_popover_content_new`.
- **Dependencies:** Internal GTK headers (`gtkwidget.h`, `gtkenums.h`).
- **Integration role:** Used by `gtkpopover.c` to instantiate/manage dedicated content widget.
- **Risks:** Legacy-style type macros (not `G_DECLARE_*`) require consistent manual maintenance.
- **Study notes:** Useful for tracing CSS node/class roles in popover rendering.

## FILE: `sources/desktop/gtk/gtk/gtkpopovermenu.c`
- **Purpose:** `GtkPopoverMenu` subclass of `GtkPopover` that builds menu UIs from `GMenuModel`, supports submenu navigation and menu-specific focus behavior.
- **Important symbols/config:** Properties (`visible-submenu`, `menu-model`, `flags`), stack-based submenu container, active item/open submenu tracking, rebuild path `gtk_popover_menu_rebuild_contents`, custom child insertion via `id`.
- **Dependencies:** `GtkStack`, `GtkMenuSectionBox`, menu tracker/action muxer internals, focus/motion controllers, scrolled window/viewport.
- **Integration role:** Primary menu-popover implementation used by menu buttons, popover bins, and menubar submenus.
- **Risks:** Rebuild-on-model/flags updates can reset state; submenu/focus interactions are intricate, especially nested/menubar contexts.
- **Study notes:** Distinguish sliding vs nested behavior via `GtkPopoverMenuFlags`; check `open_submenu("main")` calls on map/unmap for reset semantics.

## FILE: `sources/desktop/gtk/gtk/gtkpopovermenu.h`
- **Purpose:** Public API for `GtkPopoverMenu`.
- **Important symbols/config:** Constructors from model, model setters/getters, flags setters/getters, custom child add/remove.
- **Dependencies:** Public `GtkPopover` and `GMenuModel`.
- **Integration role:** Consumer-facing menu-model-driven popover API.
- **Risks:** `add_child` requires matching `custom` IDs in model; failures are runtime (`FALSE`).
- **Study notes:** `new_from_model_full` is the explicit path when controlling submenu behavior flags.

## FILE: `sources/desktop/gtk/gtk/gtkpopovermenubar.c`
- **Purpose:** Implements `GtkPopoverMenuBar`, a horizontal menubar built from `GMenuModel`, with per-item popover submenus.
- **Important symbols/config:** Internal `GtkPopoverMenuBarItem` class, tracker callbacks (`tracker_insert/remove`), active item state machine, window-level registry of viewable menu bars, focus left/right navigation.
- **Dependencies:** `GtkPopoverMenu`, `GtkMenuTracker`, action muxer internals, motion/click controllers, accessibility relations/states.
- **Integration role:** Bridges menu models to desktop-style menubar interaction and submenu popovers.
- **Risks:** Window data-key list bookkeeping and active-item/popover-map state transitions are easy regression points.
- **Study notes:** `gtk_popover_menu_bar_get_viewable_menu_bars` is an important private utility for global menubar navigation logic.

## FILE: `sources/desktop/gtk/gtk/gtkpopovermenubar.h`
- **Purpose:** Public API for `GtkPopoverMenuBar`.
- **Important symbols/config:** Constructor from model, model get/set, custom child add/remove.
- **Dependencies:** Public GTK/GMenuModel types.
- **Integration role:** Consumer-facing menubar widget surface.
- **Risks:** Model is expected to contain top-level submenus; unsupported model structures are not handled generically.
- **Study notes:** Pairs with `GtkPopoverMenu` for submenu content behavior.

## FILE: `sources/desktop/gtk/gtk/gtkpopovermenubarprivate.h`
- **Purpose:** Private menubar helpers.
- **Important symbols/config:** `gtk_popover_menu_bar_select_first`, `gtk_popover_menu_bar_get_viewable_menu_bars`.
- **Dependencies:** `GtkPopoverMenuBar`, `GtkWindow`, `GList`.
- **Integration role:** Enables cross-component keyboard/menu orchestration.
- **Risks:** Exposes window-global query behavior that depends on correct root/unroot registration.
- **Study notes:** Read with menubar root/unroot implementation to understand list maintenance invariants.

## FILE: `sources/desktop/gtk/gtk/gtkpopovermenuprivate.h`
- **Purpose:** Private API for `GtkPopoverMenu` internals.
- **Important symbols/config:** active/open submenu getters/setters, parent-menu wiring, submenu open/add helpers, stack accessor.
- **Dependencies:** `GtkPopoverMenu` and widget types.
- **Integration role:** Used by sibling internals (e.g., menu bar and model button code paths) to coordinate nested submenu state.
- **Risks:** Direct state mutators can bypass higher-level invariants if misused.
- **Study notes:** Key header when tracing submenu cascades and parent/child popover relationships.

## FILE: `sources/desktop/gtk/gtk/gtkpopoverprivate.h`
- **Purpose:** Minimal private hook for `GtkPopover`.
- **Important symbols/config:** `gtk_popover_get_contents_widget`.
- **Dependencies:** `GtkPopover`.
- **Integration role:** Allows internals to access the dedicated contents container without exposing it publicly.
- **Risks:** Tight coupling to popover internal structure.
- **Study notes:** Used where style/layout operations must target `contents` rather than popover root.

## FILE: `sources/desktop/gtk/gtk/gtkprintdialog.c`
- **Purpose:** Implements `GtkPrintDialog` async printing/setup APIs and `GtkPrintSetup` boxed type, with portal-based and Unix-dialog fallback flows.
- **Important symbols/config:** `GtkPrintSetup` (manual refcount + settings/page setup/printer/token), `GtkPrintDialog` properties (`accept-label`, `page-setup`, `modal`, `print-settings`, `title`), async methods (`setup`, `print`, `print_file` + finish variants), `PrintTaskData`, portal request/response handlers, `GtkPrintOutputStream` close-waits for print completion.
- **Dependencies:** GObject/GTask/GIO async patterns, D-Bus portal interfaces, Unix FD APIs, `GtkPrintUnixDialog`/`GtkPrintJob` fallback under `HAVE_GIO_UNIX`.
- **Integration role:** Central modern GTK printing entry point abstracting backend differences and user interaction.
- **Risks:** Complex async state machine (cancellable, portal handle export, signal unsubscribe, fd lifetime); potential API-contract mismatch where setters enforce non-NULL even though getters/docs mention nullable settings.
- **Study notes:** Trace by backend branch first (`gdk_display_should_use_portal`); for stream printing, result success is finalized on output-stream `close()`, not only async finish.

