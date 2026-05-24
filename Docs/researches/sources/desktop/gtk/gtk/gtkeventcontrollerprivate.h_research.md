# Research: sources/desktop/gtk/gtk/gtkeventcontrollerprivate.h

Source group: `group-010524-8e500c828768`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/gtkeventcontroller.c`
- **Purpose:** Abstract base implementation for GTK event controllers; owns propagation configuration, widget attachment, and dispatch plumbing for event/crossing handling.
- **Important symbols/config:** `GtkEventControllerPrivate` (`widget`, `phase`, `limit`, `name`, transient `target`/`event`), properties (`widget`, `propagation-phase`, `propagation-limit`, `name`), defaults `GTK_PHASE_BUBBLE` + `GTK_LIMIT_SAME_NATIVE`.
- **Dependencies:** `GtkWidget` sensitivity/parent traversal APIs, `GdkEvent` accessors, `GtkNative` boundary logic, GObject property/signals/type system.
- **Integration role:** Called by widget event pipeline via internal `gtk_event_controller_handle_event()` / `gtk_event_controller_handle_crossing()`, then delegates to subclass vfuncs (`filter_event`, `handle_event`, `handle_crossing`, `reset`).
- **Risks:** Event filtering is strict (`insensitive widget`, `same-native` limit), so mis-set limit/phase can silently suppress controllers; `current_event/target` are only valid during active dispatch; mixed static/dynamic name ownership must stay consistent.
- **Study notes:** Key lifecycle: attach/unset widget -> reset on detach -> filter -> set transient current event/target -> subclass vfunc -> cleanup.

### `sources/desktop/gtk/gtk/gtkeventcontroller.h`
- **Purpose:** Public API for `GtkEventController` base class.
- **Important symbols/config:** Type macros, propagation phase/limit getters/setters, current-event introspection (`get_current_event_*`), naming APIs (`set_name`, `set_static_name`).
- **Dependencies:** `gdk/gdk.h`, GTK enum/types headers.
- **Integration role:** Contract consumed by all concrete controllers and app code attaching controllers to widgets.
- **Risks:** API users may assume current-event access works outside callbacks; it generally returns `NULL`/`0` then.
- **Study notes:** Version gates matter (`set_static_name` available since 4.8).

### `sources/desktop/gtk/gtk/gtkeventcontrollerfocus.c`
- **Purpose:** Concrete controller tracking keyboard focus transitions for a widget subtree.
- **Important symbols/config:** State bits `is_focus` / `contains_focus`, signals `enter`/`leave`, properties `is-focus` / `contains-focus`, crossing handler gated to `GTK_CROSSING_FOCUS` and `GTK_CROSSING_ACTIVE`.
- **Dependencies:** Internal crossing model (`GtkCrossingData`) and base event-controller crossing dispatch.
- **Integration role:** Gives widgets/property bindings a higher-level focus-state feed without manual focus event parsing.
- **Risks:** Signal/property ordering is nuanced (leave emitted before updates, enter after updates), so handlers relying on strict ordering should verify behavior.
- **Study notes:** `contains_focus` changes drive `enter/leave`; `is_focus` distinguishes widget itself vs descendant focus.

### `sources/desktop/gtk/gtk/gtkeventcontrollerfocus.h`
- **Purpose:** Public API for `GtkEventControllerFocus`.
- **Important symbols/config:** Constructor `gtk_event_controller_focus_new()`, query helpers `contains_focus()` and `is_focus()`.
- **Dependencies:** Base event controller and IM context headers.
- **Integration role:** Lightweight focus-tracking controller for widgets that need focus-aware UI state.
- **Risks:** Query functions are snapshots; reactive behavior should still use signals/properties.
- **Study notes:** Type is final-style in practice (dedicated class, narrow API).

### `sources/desktop/gtk/gtk/gtkeventcontrollerkey.c`
- **Purpose:** Handles keyboard input events and optional IM filtering.
- **Important symbols/config:** Signals `key-pressed` (boolean handled accumulator), `key-released`, `modifiers`, `im-update`; fields `im_context`, `pressed_keys`, `state`, `current_event`.
- **Dependencies:** `GdkEvent` key accessors, `GtkIMContext`, widget controller runner (`gtk_widget_run_controllers`) for forwarding.
- **Integration role:** Central keyboard controller used by key-driven widgets and text-entry flows; supports forwarding events to other widgets.
- **Risks:** `pressed_keys` tracks by `keyval` only (not full physical key identity); release handling and repeat/keyboard-layout edge cases require care. `forward()` is only valid during key/modifier signal handling.
- **Study notes:** IM context can consume keypress before normal key signals and emits `im-update` instead.

### `sources/desktop/gtk/gtk/gtkeventcontrollerkey.h`
- **Purpose:** Public API for key event controller.
- **Important symbols/config:** Constructor, IM context setters/getters, `forward()`, and `get_group()` (keyboard layout group for current event).
- **Dependencies:** Base controller + `GtkIMContext`.
- **Integration role:** App/widgets hook keyboard semantics without using raw GDK handlers.
- **Risks:** `get_group()` depends on in-flight current event.
- **Study notes:** API exposes both low-level forwarding and high-level IM integration.

### `sources/desktop/gtk/gtk/gtkeventcontrollerlegacy.c`
- **Purpose:** Minimal controller exposing raw `GdkEvent` stream as a single `event` signal.
- **Important symbols/config:** Signal `event` returns handled boolean (accumulator short-circuits propagation).
- **Dependencies:** Base controller, GDK marshalers.
- **Integration role:** Escape hatch when specialized controllers/gestures are insufficient.
- **Risks:** Bypasses higher-level abstractions; easy to create brittle event handling.
- **Study notes:** Pure adapter: `handle_event` just emits signal.

### `sources/desktop/gtk/gtk/gtkeventcontrollerlegacy.h`
- **Purpose:** Public declaration for legacy raw-event controller.
- **Important symbols/config:** Type macros, constructor.
- **Dependencies:** Base event controller.
- **Integration role:** Opt-in compatibility/fallback API.
- **Risks:** Encourages raw event dependence; future behavior changes in raw events can impact consumers.
- **Study notes:** Small surface by design.

### `sources/desktop/gtk/gtk/gtkeventcontrollermotion.c`
- **Purpose:** Tracks pointer presence/motion over widget/subtree.
- **Important symbols/config:** Signals `enter`, `leave`, `motion`; properties `is-pointer`, `contains-pointer`; crossing processing only for `GTK_CROSSING_POINTER`.
- **Dependencies:** Base controller, crossing infrastructure, GDK motion events.
- **Integration role:** Supplies hover-state and pointer-motion notifications to interactive widgets.
- **Risks:** Enter/leave semantics are subtree-based; callers must choose between `is-pointer` and `contains-pointer` correctly.
- **Study notes:** Emits `motion` on `GDK_MOTION_NOTIFY`, then chains to parent handler.

### `sources/desktop/gtk/gtk/gtkeventcontrollermotion.h`
- **Purpose:** Public API for motion controller.
- **Important symbols/config:** Constructor and boolean query helpers for pointer-in-self vs pointer-in-subtree.
- **Dependencies:** Base controller.
- **Integration role:** Standard hover/motion controller for widget logic.
- **Risks:** State queries are instantaneous; combine with signals for robust UI updates.
- **Study notes:** Mirrors focus-controller API shape (focus vs pointer analog).

### `sources/desktop/gtk/gtk/gtkeventcontrollerprivate.h`
- **Purpose:** Internal event-controller contracts and crossing-event data model.
- **Important symbols/config:** `GtkCrossingType`, `GtkCrossingDirection`, `GtkCrossingData`, internal class vfuncs (`set_widget`, `handle_event`, `handle_crossing`, `filter_event`, etc.), internal dispatch functions.
- **Dependencies:** `GtkEventController` public base plus GDK crossing/drop types.
- **Integration role:** Core private ABI connecting widget event routing to all controller subclasses.
- **Risks:** Private struct/vfunc layout is sensitive; ABI breaks here affect all internal controllers.
- **Study notes:** Crossing events unify focus, pointer, active-window, and DnD target transitions under one struct.

### `sources/desktop/gtk/gtk/gtkeventcontrollerscroll.c`
- **Purpose:** Scroll controller handling smooth/discrete scrolling, axis filtering, kinetic deceleration, and touchpad hold transitions.
- **Important symbols/config:** Flags property (`GtkEventControllerScrollFlags`), signals `scroll-begin`, `scroll`, `scroll-end`, `decelerate`; history window (`SCROLL_CAPTURE_THRESHOLD_MS=150`), hold timeout (`50ms`), discrete mapping (`SURFACE_UNIT_DISCRETE_MAPPING=10`).
- **Dependencies:** GDK scroll/touchpad APIs, GLib arrays/timeouts, base event controller.
- **Integration role:** Converts heterogeneous device scroll streams into normalized widget scroll signals with optional kinetic metadata.
- **Risks:** Discrete accumulation/sign-reset logic can feel device-specific; velocity calculation/reporting units need careful interpretation; active-state and stop-event interactions affect propagation.
- **Study notes:** `GTK_EVENT_CONTROLLER_SCROLL_DISCRETE` alters emitted units/behavior significantly; `get_unit()` (4.8+) exposes last emitted unit.

### `sources/desktop/gtk/gtk/gtkeventcontrollerscroll.h`
- **Purpose:** Public API + flags enum for scroll controller behavior.
- **Important symbols/config:** Axis flags, `DISCRETE`, `KINETIC`, `PHYSICAL_DIRECTION` (since 4.20), convenience `BOTH_AXES`.
- **Dependencies:** Base event controller, GDK scroll units.
- **Integration role:** Configurable scroll abstraction point for widgets.
- **Risks:** Invalid flag combinations (e.g., no axis flags) produce no scroll emission.
- **Study notes:** `gtk_event_controller_scroll_get_unit()` is versioned (`4.8`) and relevant when interpreting `scroll` deltas.

### `sources/desktop/gtk/gtk/gtkexpander.c`
- **Purpose:** `GtkExpander` widget implementation: collapsible section with title/arrow and optional child content.
- **Important symbols/config:** Properties (`expanded`, `label`, `use-underline`, `use-markup`, `label-widget`, `resize-toplevel`, `child`), action signal `activate`, drag-expand timeout (`TIMEOUT_EXPAND=500`), custom focus-site navigation state machine.
- **Dependencies:** Internal widget stack (`GtkBox`, `GtkLabel`, built-in icon), gesture/drop controllers, accessible APIs, buildable interface.
- **Integration role:** Composite widget managing child ownership/visibility, keyboard/mouse activation, focus traversal, and accessibility state/relations.
- **Risks:** Child reference ownership flips between expander and internal box based on expanded state; regressions here can cause leaks or invalid refs. Focus traversal and RTL direction logic are easy to break.
- **Study notes:** Collapsed state keeps child referenced but not parented; expanded state reparents into internal box and updates accessibility `controls` relation.

### `sources/desktop/gtk/gtk/gtkexpander.h`
- **Purpose:** Public `GtkExpander` API.
- **Important symbols/config:** Constructors (`new`, `new_with_mnemonic`) and full property setter/getter set for expansion, label/markup/mnemonic behavior, toplevel resize policy, and child management.
- **Dependencies:** `GtkWidget` base.
- **Integration role:** External contract for creating and controlling expand/collapse UI sections.
- **Risks:** `set_label()` replaces label widget semantics; mixed use of `label` and `label-widget` can surprise consumers.
- **Study notes:** API maps closely to internal property model in `.c`.

### `sources/desktop/gtk/gtk/gtkexpression.c`
- **Purpose:** Full implementation of GTK expression system (typed evaluatable graphs, watches, and property binding).
- **Important symbols/config:** Fundamental `GtkExpression` type with custom refcount; subclass vfunc contract (`evaluate`, `is_static`, `watch/unwatch`); expression subtypes (`Constant`, `Object`, `Property`, `Closure`, `CClosure`, `Try`); `GtkExpressionWatch`; `gtk_expression_bind`; GValue/ParamSpec integration (`GTK_TYPE_EXPRESSION`, `gtk_param_spec_expression`).
- **Dependencies:** GObject type/value internals, closures, weak refs, signal notify infrastructure, atomic refcount/RC box helpers.
- **Integration role:** Core data-binding primitive used by builder bindings and list/model UI components; supports deferred lookup, fallback evaluation, and watch-driven updates.
- **Risks:** Complex watch lifetime logic (weak refs, guard objects, auto-unwatch) is correctness-critical; misuse can cause missed updates or leaks. Binding updates are “may-have-changed” notifications and can trigger redundant property sets.
- **Study notes:** Property-expression watch chains rebuild notify closures when upstream object expression changes; `TryExpression` (since 4.22) provides evaluation fallbacks.

### `sources/desktop/gtk/gtk/gtkexpression.h`
- **Purpose:** Public expression API surface.
- **Important symbols/config:** Base evaluate/watch/bind/ref APIs, all expression constructors and subtype type IDs, watch boxed type, GValue helpers, param-spec helpers.
- **Dependencies:** GTK types + GObject value/property system.
- **Integration role:** Declares expression language used by widgets, builders, and binding code.
- **Risks:** Ownership conventions vary (`transfer full` for many constructors/bind); callers must follow ref semantics carefully.
- **Study notes:** Header documents both runtime expression APIs and GObject property integration path.

### `sources/desktop/gtk/gtk/gtkfilechoosercell.c`
- **Purpose:** Internal file chooser list cell widget with context-menu and drag-source behavior.
- **Important symbols/config:** Properties `item` (`GFileInfo`) and `list-item` (`GtkListItem`), right-click/long-press popup actions, drag `prepare` callback creating `GDK_TYPE_FILE_LIST` content and drag icon.
- **Dependencies:** File chooser internals (`GtkFileChooserWidget` private APIs), icon theme lookup, gesture/drag controllers, list-item selection actions.
- **Integration role:** Row-level interaction layer inside GTK file chooser list implementation.
- **Risks:** Stores raw object pointers from properties without local refs; assumes owning model/factory lifetime. Popup/drag actions rely on specific ancestor/action names (tight coupling).
- **Study notes:** Adds `dim-label` CSS class based on `filechooser::selectable` attribute, signaling non-selectable rows visually.

### `sources/desktop/gtk/gtk/gtkfilechoosercellprivate.h`
- **Purpose:** Private declaration for `GtkFileChooserCell`.
- **Important symbols/config:** Final type declaration macro and constructor.
- **Dependencies:** `GtkWidget`, includes `gtkexpression.h` (likely for nearby private integration consistency).
- **Integration role:** Internal header for file chooser implementation units.
- **Risks:** Private header; external use would be unstable.
- **Study notes:** Very small surface, no extra behavior beyond type exposure.

### `sources/desktop/gtk/gtk/gtkfilechooserdialog.c`
- **Purpose:** Deprecated `GtkFileChooserDialog` implementation wrapping `GtkFileChooserWidget` inside `GtkDialog` and delegating `GtkFileChooser` interface.
- **Important symbols/config:** Private flags `response_requested`, `search_setup`, `has_entry`; template resource `/org/gtk/libgtk/ui/gtkfilechooserdialog.ui`; accept-response IDs (`ACCEPT/OK/YES/APPLY`); geometry persisted via GSettings `SETTINGS_KEY_WINDOW_SIZE`.
- **Dependencies:** Deprecated dialog/filechooser internals, header bar/title widgets, chooser widget delegate helpers, GSettings.
- **Integration role:** Legacy compatibility layer coordinating dialog responses, header-bar search/save UI, default-response behavior, and property forwarding to embedded chooser widget.
- **Risks:** Response interception logic is subtle (`response_requested` gate + `should_respond`) and easy to regress; deprecated path may receive less scrutiny; header-bar conditional UI setup adds state complexity.
- **Study notes:** `response` is handled via callback (not virtual override) to run before user handlers and optionally stop emission when chooser wants folder navigation instead of close.

