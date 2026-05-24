# Research: sources/desktop/gtk/gtk/gtkcolorchooserwidgetprivate.h

Source group: `group-010511-cabfe668424a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/gtkbuilderscope.h`
- **Purpose:** Public API for `GtkBuilderScope`, which controls how `GtkBuilder` resolves types and callback closures from UI definitions.
- **Important symbols/configuration:** `GtkBuilderScope` interface; `GtkBuilderClosureFlags` (`GTK_BUILDER_CLOSURE_SWAPPED`); `GtkBuilderCScope` concrete type; callback symbol registration/lookup APIs; convenience macro `gtk_builder_cscope_add_callback`.
- **Dependencies:** GObject type/interface system, `GtkBuilder`, `GClosure`, callback symbols (`GCallback`), availability annotations.
- **Integration role:** Extension point for custom builder environments (e.g., sandboxed lookup rules, pre-registered callbacks) and default C-scope behavior.
- **Risks:** Interface docs explicitly warn future flag expansion; third-party implementations must reject unknown flags with builder errors.
- **Study notes:** Distinguish `get_type_from_name` vs `get_type_from_function`; understand when `GtkBuilderCScope` is enough vs writing a custom `GtkBuilderScope`.

### `sources/desktop/gtk/gtk/gtkbuilderscopeprivate.h`
- **Purpose:** Internal wrapper entry points that dispatch to `GtkBuilderScope` vfuncs.
- **Important symbols/configuration:** `gtk_builder_scope_get_type_from_name`, `_get_type_from_function`, `_create_closure`.
- **Dependencies:** Public `gtkbuilderscope.h`, `GtkBuilder`, GObject types.
- **Integration role:** Keeps internal call sites uniform and centralizes vfunc dispatch/fallback behavior.
- **Risks:** Private API, not ABI-stable for external consumers.
- **Study notes:** Trace these helpers in builder parsing code to see default/failure behavior in practice.

### `sources/desktop/gtk/gtk/gtkbuiltinicon.c`
- **Purpose:** Minimal internal widget for rendering GTK builtin icons via CSS style data.
- **Important symbols/configuration:** `GtkBuiltinIcon` final widget; `snapshot`, `measure`, `css_changed`; `gtk_builtin_icon_new`, `gtk_builtin_icon_set_css_name`.
- **Dependencies:** CSS node/style internals, snapshot/render helpers, widget private APIs.
- **Integration role:** Reusable indicator/icon primitive used by higher-level widgets (e.g., check-like controls).
- **Risks:** Size and redraw fully CSS-driven; wrong css node name/style state will produce incorrect icon or sizing.
- **Study notes:** `measure` reads `style->icon->icon_size`; css-change handling splits resize vs redraw paths.

### `sources/desktop/gtk/gtk/gtkbuiltiniconprivate.h`
- **Purpose:** Private declaration surface for `GtkBuiltinIcon`.
- **Important symbols/configuration:** type macro/decl, constructor, css-name setter.
- **Dependencies:** `GtkWidget`, private CSS types.
- **Integration role:** Lets internal widgets instantiate and retarget the icon node name.
- **Risks:** Private header; callers must manage style semantics.
- **Study notes:** Main value is the css-name mutator for different indicator node semantics.

### `sources/desktop/gtk/gtk/gtkbutton.c`
- **Purpose:** Core `GtkButton` implementation (properties, signals, input handling, child/content modes, actionable integration).
- **Important symbols/configuration:** Private state (`child`, `action_helper`, gesture, `activate_timeout`, `use_underline`, `can_shrink`); properties (`label`, `icon-name`, `child`, `has-frame`, `can-shrink`, actionable props); signals `clicked` and action signal `activate`; keyboard activation timeout `ACTIVATE_TIMEOUT=250`.
- **Dependencies:** Gesture/key controllers, `GtkActionHelper`, `GtkBuildable`, `GtkActionable`, `GtkLabel`, `GtkImage`, CSS classes/state flags, accessibility relation APIs.
- **Integration role:** Fundamental clickable control used across GTK; bridges UI events to app actions; applies style classes (`text-button`, `image-button`, `flat`, `keyboard-activating`) for theme behavior.
- **Risks:** Click/keyboard state machine complexity (`button_down` + timeout); signal handler rewiring for action-name may surprise custom signal chains; accessibility labeling responsibility shifts to user when custom child is used.
- **Study notes:** Focus on `gtk_button_do_release`, `gtk_real_button_activate`, child-type tracking, and `can-shrink` ellipsization behavior (text-only impact).

### `sources/desktop/gtk/gtk/gtkbutton.h`
- **Purpose:** Public `GtkButton` API and class contract.
- **Important symbols/configuration:** Constructors; setters/getters for frame, label, underline, icon, child, shrink behavior (`since 4.12`); class vfuncs/signals `clicked`/`activate`.
- **Dependencies:** `GtkWidget`, GObject type macros.
- **Integration role:** Stable app-facing entry point for button creation/configuration.
- **Risks:** `activate` is action-style/internal semantic; app code should prefer `clicked`.
- **Study notes:** API exposes both content convenience (`label`/`icon-name`) and full child replacement.

### `sources/desktop/gtk/gtk/gtkbuttonprivate.h`
- **Purpose:** Internal-only accessors for button internals.
- **Important symbols/configuration:** `gtk_button_get_gesture`, `gtk_button_get_action_helper`.
- **Dependencies:** `GtkGesture`, `GtkActionHelper`.
- **Integration role:** Enables adjacent internals/tests to inspect or coordinate with button internals.
- **Risks:** Tight coupling to implementation details.
- **Study notes:** Useful for tracing event-controller interactions and action wiring.

### `sources/desktop/gtk/gtk/gtkcalendar.c`
- **Purpose:** Full `GtkCalendar` widget implementation with month grid rendering, selection, navigation, marking, keyboard/mouse/scroll/drag-drop behavior, and locale-sensitive labels.
- **Important symbols/configuration:** Date bounds (`YEAR_MIN=1`, `YEAR_MAX=9999`); static month lengths/leap logic; signals (`day-selected`, prev/next month/year); properties (`date`, deprecated `year/month/day`, visibility toggles); internal day grid arrays and mark tracking.
- **Dependencies:** `GDateTime`, `GDate`, locale/time APIs (`nl_langinfo`, `strftime`, Windows locale APIs), many GTK widgets/controllers (`GtkGrid`, `GtkButton`, drag/drop, key/focus/scroll).
- **Integration role:** Composite date picker/display widget with styling hooks and backward-compatible property surface.
- **Risks:** Locale/translation-dependent behavior for week start and formatting; legacy deprecated props still active; drag parsing depends on localized date string parseability; boundary logic at year min/max is intricate.
- **Study notes:** Key flow is `calendar_select_day_internal` -> recompute grid -> update labels/buttons/state -> emit notify/signals. Watch how focus row/col and `day_month` drive navigation/selection across adjacent months.

### `sources/desktop/gtk/gtk/gtkcalendar.h`
- **Purpose:** Public API for calendar widget creation, date selection/getters, mark management, and visibility toggles.
- **Important symbols/configuration:** Deprecated `gtk_calendar_select_day` (4.20); modern `set_date/get_date`; day/month/year APIs (`since 4.14`); show-* toggles.
- **Dependencies:** `GtkWidget`, `GDateTime`.
- **Integration role:** App-facing contract preserving old and new date APIs.
- **Risks:** Mixed API generations can cause redundant notify/compat complexity.
- **Study notes:** Prefer `date` property + `gtk_calendar_set_date` for forward compatibility.

### `sources/desktop/gtk/gtk/gtkcenterbox.c`
- **Purpose:** `GtkCenterBox` widget: three-slot container (`start`, `center`, `end`) delegating geometry to `GtkCenterLayout`.
- **Important symbols/configuration:** Properties for slot widgets, `baseline-position`, `orientation` override, `shrink-center-last`; `GtkBuildable` child type mapping (`start/center/end` with deprecation warnings).
- **Dependencies:** `GtkCenterLayout`, `GtkOrientable`, `GtkBuildable`, widget parenting APIs.
- **Integration role:** Higher-level container API around reusable center-allocation layout logic.
- **Risks:** Child parenting constraints enforced; replacing children reorders/unparents, so external ownership assumptions can break.
- **Study notes:** Widget stores child pointers; layout manager stores measured/allocation policy; both are updated in each setter.

### `sources/desktop/gtk/gtk/gtkcenterbox.h`
- **Purpose:** Public API for `GtkCenterBox`.
- **Important symbols/configuration:** constructor; set/get for three slots; baseline API; `shrink-center-last` (`since 4.12`).
- **Dependencies:** `GtkWidget`, baseline/orientation enums via GTK headers.
- **Integration role:** App-facing convenience for common centered-header/footer patterns.
- **Risks:** Orientation/text-direction semantics affect start/end placement.
- **Study notes:** API is intentionally small; behavior nuance mostly lives in `GtkCenterLayout`.

### `sources/desktop/gtk/gtk/gtkcenterlayout.c`
- **Purpose:** Layout manager implementing 3-child centered distribution with spacing, expand, RTL, baseline, and shrink policy logic.
- **Important symbols/configuration:** Internal children tuple; `orientation`, `baseline_pos`, `shrink_center_last`; `get_spacing()` from CSS `border-spacing`; core algorithms `gtk_center_layout_distribute`, `measure_*`, `allocate`.
- **Dependencies:** `GtkLayoutManager`, widget measure/allocation APIs, CSS node/style internals.
- **Integration role:** Engine behind `GtkCenterBox` (and potentially other containers needing same geometry model).
- **Risks:** Allocation algorithm is subtle under constrained space; baseline math differs by orientation and child valign; RTL swaps start/end during allocation.
- **Study notes:** Natural width rule is `center_nat + 2*max(start_nat,end_nat)`; `shrink_center_last` flips priority when space is tight.

### `sources/desktop/gtk/gtk/gtkcenterlayout.h`
- **Purpose:** Public type/API for `GtkCenterLayout`.
- **Important symbols/configuration:** constructor; orientation/baseline setters/getters; slot widget setters/getters; shrink policy property.
- **Dependencies:** `GtkLayoutManager`, `GtkWidget`.
- **Integration role:** Low-level API for direct layout-manager usage outside `GtkCenterBox`.
- **Risks:** Caller must keep widget parenting/container logic coherent externally.
- **Study notes:** Good entry point for custom widgets that want center-box behavior without using `GtkCenterBox` directly.

### `sources/desktop/gtk/gtk/gtkcheckbutton.c`
- **Purpose:** `GtkCheckButton` implementation covering checkbox/radio behavior, grouping, label/custom-child handling, actionable integration, and accessibility state updates.
- **Important symbols/configuration:** Private state (`indicator_widget`, `active`, `inconsistent`, underline, group prev/next links, `action_helper`); properties (`active`, `group`, `label`, `inconsistent`, `use-underline`, `child`, actionable props); signals `toggled` and action `activate`.
- **Dependencies:** `GtkBuiltinIcon`, gesture click controller, `GtkActionHelper`, `GtkLabel`, accessibility APIs, CSS node/state APIs.
- **Integration role:** Base boolean-choice control; supports radio-style exclusivity via groups and action-based state orchestration.
- **Risks:** Grouping implemented as linked list with explicit warning about cycles; active/group interactions can cascade toggles; accessibility role toggles between checkbox/radio and must stay synchronized with grouping/action role.
- **Study notes:** Track `gtk_check_button_set_group`, `gtk_check_button_set_active`, and `update_button_role`; indicator css node switches `check`/`radio`.

### `sources/desktop/gtk/gtk/gtkcheckbutton.h`
- **Purpose:** Public API for check button creation and state/label/group configuration.
- **Important symbols/configuration:** constructors; active/inconsistent/label/underline APIs; grouping API; child API (`since 4.8`); class signals/vfuncs (`toggled`, `activate`).
- **Dependencies:** `GtkWidget`-based type macros.
- **Integration role:** Stable control API for checkbox/radio UX.
- **Risks:** `set_group` implies radio semantics and mutual exclusion; app logic should account for that.
- **Study notes:** `activate` is action signal; business logic typically listens to `toggled`.

### `sources/desktop/gtk/gtk/gtkcolorchooserdialog.c`
- **Purpose:** Deprecated dialog wrapper around `GtkColorChooserWidget`, implementing `GtkColorChooser` and dialog response behavior.
- **Important symbols/configuration:** Properties override `rgba`, `use-alpha`; local `show-editor`; template-bound children (`chooser`, `scroller`); response handler persists color settings.
- **Dependencies:** Deprecated `GtkDialog`/color chooser internals, UI template resource, settings-driven chooser internals.
- **Integration role:** Compatibility layer for old dialog-based color picking API.
- **Risks:** Deprecated since 4.10; unmap forcibly resets editor mode, which may surprise callers expecting persistent mode.
- **Study notes:** `save_color()` intentionally round-trips chosen color to trigger persistence in underlying chooser widget.

### `sources/desktop/gtk/gtk/gtkcolorchooserwidget.c`
- **Purpose:** Deprecated full color chooser widget implementation with palette, custom colors, editor mode, actions, and persisted state.
- **Important symbols/configuration:** State fields (`palette`, `editor`, `current`, `use_alpha`, `settings`, `max_custom`); actions `color.select` and `color.customize`; default 9x5 palette; GSettings keys for selected/custom colors; `accessible_color_name`.
- **Dependencies:** Deprecated color chooser/editor/swatch internals, `GSettings` schema `org.gtk.gtk4.Settings.ColorChooser`, GTK box/grid widgets, accessibility/property APIs.
- **Integration role:** Interactive color selection component reused by deprecated dialog and older app flows.
- **Risks:** Runtime dependence on settings schema availability; palette/custom color synchronization logic is complex; deprecated API surface may lag modern `GtkColorDialog` features.
- **Study notes:** Core state transitions are `select_swatch`, `set_rgba` (match existing swatch else add custom), and `set_show_editor`; alpha handling is centralized in `set_use_alpha`.

### `sources/desktop/gtk/gtk/gtkcolorchooserwidgetprivate.h`
- **Purpose:** Private helper declaration for accessibility color-name formatting.
- **Important symbols/configuration:** `accessible_color_name(const GdkRGBA*)`.
- **Dependencies:** GDK RGBA type.
- **Integration role:** Shared helper for generating localized readable color labels.
- **Risks:** Caller owns returned string; misuse can leak memory.
- **Study notes:** Supports accessibility text quality for palette/custom swatches.

