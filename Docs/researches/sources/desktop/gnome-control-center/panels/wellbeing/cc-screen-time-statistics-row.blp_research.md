# Research: sources/desktop/gnome-control-center/panels/wellbeing/cc-screen-time-statistics-row.blp

Source group: `group-010145-ed61817ced51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/panels/wellbeing/cc-bar-chart-bar.blp`
- **Purpose:** Minimal GTK template for `CcBarChartBar` widget shell.
- **Important config:** `focusable: true`, `overflow: hidden`.
- **Dependencies:** GTK 4 blueprint runtime/template resource loading.
- **Integration role:** Provides UI template metadata consumed by `cc-bar-chart-bar.c` class init.
- **Risks:** None obvious; behavior is almost entirely in C code.
- **Study notes:** Styling/interaction is CSS-name driven (`bar`) from C, not from this template.

## FILE: `sources/desktop/gnome-control-center/panels/wellbeing/cc-bar-chart-bar.c`
- **Purpose:** Implements a single bar widget (`CcBarChartBar`) with value storage, accessibility description, activation, and size measurement.
- **Important symbols/config:** Properties `value`, `accessible-description`; signal `activate`; min/natural widths (`10`/`40`); accessible role `LIST_ITEM`; CSS node name `bar`.
- **Dependencies:** GLib/GObject, GTK widget lifecycle, accessibility APIs, math (`isnan`).
- **Integration role:** Child element inside `CcBarChartGroup`; drives bar height via value and group scale.
- **Risks:** `value` param spec allows `0..G_MAXDOUBLE` but constructor also asserts non-NaN/non-null description; negative values explicitly rejected in setter (intentional limitation).
- **Study notes:** Selection visuals are not internal state here; selection state flags are applied by group logic.

## FILE: `sources/desktop/gnome-control-center/panels/wellbeing/cc-bar-chart-bar.h`
- **Purpose:** Public API for creating and mutating bar values/accessibility labels.
- **Important symbols/config:** `CC_TYPE_BAR_CHART_BAR`, ctor, getters/setters for value and accessible description.
- **Dependencies:** GTK widget type system.
- **Integration role:** Used by group/chart implementations to construct bar nodes.
- **Risks:** API enforces non-null accessible description via implementation assertions.
- **Study notes:** Good minimal surface; most behavior lives in group/chart.

## FILE: `sources/desktop/gnome-control-center/panels/wellbeing/cc-bar-chart-diagram.svg`
- **Purpose:** Developer-facing layout diagram documenting bar-chart geometry variables.
- **Important symbols/config:** Annotates `discrete_axis_labels`, `continuous_axis_labels`, `groups`, `continuous_axis_area_width`, `discrete_axis_area_height`, `pixels_per_data`, `minimum_group_width`, `continuous_axis_label_collision_modulus`.
- **Dependencies:** None at runtime.
- **Integration role:** Explains cache/layout fields in `CcBarChart` struct and allocation math.
- **Risks:** Diagram can drift from implementation if not maintained.
- **Study notes:** Useful map when reading `size_allocate()` and collision-modulus logic.

## FILE: `sources/desktop/gnome-control-center/panels/wellbeing/cc-bar-chart-group.blp`
- **Purpose:** Minimal GTK template for `CcBarChartGroup`.
- **Important config:** `focusable: true`, `overflow: hidden`.
- **Dependencies:** GTK 4 blueprint/template system.
- **Integration role:** Template backing the group widget class.
- **Risks:** None obvious.
- **Study notes:** Structural behavior is fully in C.

## FILE: `sources/desktop/gnome-control-center/panels/wellbeing/cc-bar-chart-group.c`
- **Purpose:** Implements a selectable/focusable container for one-or-more bars, plus bar layout by scale.
- **Important symbols/config:** Properties `selectable`, `is-selected`, `selected-index`, `selected-index-set`, `scale`; internal selection states (`NONE/GROUP/BAR`); click gesture handling.
- **Dependencies:** `CcBarChartBar`, GTK focus/gesture APIs, accessibility state APIs.
- **Integration role:** Intermediate node between chart and bars; owns bar array; applies selection state flags and accessible selected state.
- **Risks:** `scale` property spec accepts negative values, but setter requires `scale > 0.0` (spec/validation mismatch); current code assumes valid selected index whenever state is BAR.
- **Study notes:** Focus navigation is RTL-aware and mirrors left/right/tab directions.

## FILE: `sources/desktop/gnome-control-center/panels/wellbeing/cc-bar-chart-group.h`
- **Purpose:** Public API for bar group composition and selection/scale control.
- **Important symbols/config:** Insert/remove bar APIs, selection APIs, scale APIs.
- **Dependencies:** `cc-bar-chart-bar.h`, GTK type macros.
- **Integration role:** Consumed by chart widget to build each x-axis slot.
- **Risks:** Caller must respect index invariants (`set_selected_index`).
- **Study notes:** API already allows multiple bars per group, though chart currently uses one.

## FILE: `sources/desktop/gnome-control-center/panels/wellbeing/cc-bar-chart.blp`
- **Purpose:** GTK template for `CcBarChart` including action signal hookups.
- **Important config:** `focusable`, `overflow`, template callbacks `activate-cursor-bar`, `move-cursor`.
- **Dependencies:** GTK template signal binding.
- **Integration role:** Connects key/action infrastructure declared in C.
- **Risks:** None obvious.
- **Study notes:** Keyboard behavior is primarily defined in C key bindings.

## FILE: `sources/desktop/gnome-control-center/panels/wellbeing/cc-bar-chart.c`
- **Purpose:** Full custom bar-chart widget: data model, child caches, layout, grid rendering, overlay line, selection/focus navigation, accessibility relations.
- **Important symbols/config:** Properties `selected-index`, `selected-index-set`, `overlay-line-value`, `discrete-axis-labels`; signals `data-changed`, `bar-activated`, `activate-cursor-bar`, `move-cursor`; rendering constants (grid/overlay colors, widths, chart heights); cache fields for labels/groups/grid lines and geometry.
- **Dependencies:** GTK/GSK snapshot pipeline, Adwaita style manager, `CcBarChartGroup`/`CcBarChartBar`, GLib containers (`GPtrArray`, `GArray`).
- **Integration role:** Core chart primitive used by `CcScreenTimeStatisticsRow`; expects client callbacks for continuous-axis labels/grid lines.
- **Risks:** `bar_activate_cb()` emits `bar-activated` with `bar` pointer while signal expects `G_TYPE_UINT idx` (type mismatch bug); `cc_bar_chart_set_data()` calls `format_continuous_axis_label()` unconditionally for bar accessibility labels, so missing label callback can assert/crash; lots of cache invalidation paths increase regression risk.
- **Study notes:** Read flow in order: `set_data()` → cache rebuild → `measure()` sets geometry caches → `size_allocate()` positions children/scale/collision modulus → `snapshot()` draws lines + children.

## FILE: `sources/desktop/gnome-control-center/panels/wellbeing/cc-bar-chart.h`
- **Purpose:** Public API for chart configuration and callbacks.
- **Important symbols/config:** callback typedefs `CcBarChartLabelCallback`, `CcBarChartGridLineCallback`; data/label/overlay/selection APIs.
- **Dependencies:** GTK/GObject type system.
- **Integration role:** Consumed by higher-level row/panel UI.
- **Risks:** API contract implies callbacks are optional, but implementation currently depends on label callback during `set_data()` path.
- **Study notes:** Callback docs clearly describe monotonic grid requirement and unit formatting responsibility.

## FILE: `sources/desktop/gnome-control-center/panels/wellbeing/cc-break-schedule-row.blp`
- **Purpose:** Blueprint template for specialized combo row to display duration/interval pairs with custom factories.
- **Important config:** `factory` and `header-factory` callbacks; style class `break-schedule-row`; two horizontal `SizeGroup`s.
- **Dependencies:** GTK list item factory APIs, Adwaita `ComboRow`.
- **Integration role:** UI glue for selecting movement break schedule.
- **Risks:** Factory wiring correctness depends on callback implementations.
- **Study notes:** Size groups are key for column alignment across popover rows and header.

## FILE: `sources/desktop/gnome-control-center/panels/wellbeing/cc-break-schedule-row.c`
- **Purpose:** Implements `CcBreakSchedule` model object and `CcBreakScheduleRow` view row with custom list-item rendering.
- **Important symbols/config:** `CcBreakSchedule` fields (`duration_secs`, `interval_secs`), compare function for sorting; factory setup/bind/unbind and header setup; uses `cc_util_time_to_string_text()`.
- **Dependencies:** Adwaita combo row/list factory behavior, GTK widget tree traversal, i18n strings.
- **Integration role:** Used by wellbeing panel to represent coupled movement-break duration/interval settings.
- **Risks:** Row rendering relies on child-order assumptions (`first/next/last child`); UI refactors can break logic silently.
- **Study notes:** Clever root-change handling toggles between compact selected display and column-aligned popover display.

## FILE: `sources/desktop/gnome-control-center/panels/wellbeing/cc-break-schedule-row.h`
- **Purpose:** Exposes both schedule model type and schedule row widget type APIs.
- **Important symbols/config:** constructors/getters/compare for `CcBreakSchedule`; `CcBreakScheduleRow` ctor.
- **Dependencies:** Adwaita/GTK.
- **Integration role:** Shared interface for panel setup and settings synchronization.
- **Risks:** None obvious.
- **Study notes:** Keeping model type public simplifies list-store operations and equality/search.

## FILE: `sources/desktop/gnome-control-center/panels/wellbeing/cc-screen-time-statistics-row.blp`
- **Purpose:** Declarative UI for screen-time statistics card, including no-data placeholder, summary labels, bar chart, and week navigation.
- **Important config:** `Stack` with `no-data`/`main` pages; `CcBarChart` child with `notify::selected-index` callback; prev/next week buttons.
- **Dependencies:** Adwaita `PreferencesRow`, GTK grid/stack, custom `CcBarChart`.
- **Integration role:** Presentation layer for parsed session history data.
- **Risks:** Placeholder labels are hardcoded defaults until C updates state.
- **Study notes:** Accessibility `labelled-by` links are explicitly set for value labels.

## FILE: `sources/desktop/gnome-control-center/panels/wellbeing/cc-screen-time-statistics-row.c`
- **Purpose:** Loads/parses screen-time JSON history, builds day/week aggregates, drives chart + labels + accessibility text, monitors file/time updates.
- **Important symbols/config:** Properties `history-file`, `selected-date`, `daily-limit`; model (`start_date`, `n_days`, `screen_time_per_day`); hourly refresh timeout; JSON validation via `oldState/newState/wallTimeSecs`; grid callback every `2h`.
- **Dependencies:** JSON-GLib, GFile monitor, GDate/GDateTime math, `CcBarChart`, i18n, optional locale week-start APIs.
- **Integration role:** Core data/interaction controller embedded in wellbeing panel.
- **Risks:** `cc_screen_time_statistics_row_set_selected_date()` dereferences `selected_date` unconditionally even though API/docs allow `NULL`; `daily-limit` setter updates chart but does not assign `self->daily_limit_minutes` (getter/notify state inconsistency); potential mismatch if history parsing fails leaves stale model/UI.
- **Study notes:** Time allocation logic is robust about day boundaries (`allocate_duration_to_days`/`_day`), and uses `NAN` in chart slices to represent unknown days.

## FILE: `sources/desktop/gnome-control-center/panels/wellbeing/cc-screen-time-statistics-row.h`
- **Purpose:** Public API for screen-time statistics row configuration.
- **Important symbols/config:** history file, selected date, and daily-limit accessors.
- **Dependencies:** Adwaita/GTK/GIO date/file types.
- **Integration role:** Panel uses this to wire history source and daily limit overlay.
- **Risks:** Declares type as subclass of `AdwActionRow`, but implementation uses `AdwPreferencesRow` (type declaration mismatch risk).
- **Study notes:** Confirm parent-type consistency across `.h`, `.c`, and `.blp`.

## FILE: `sources/desktop/gnome-control-center/panels/wellbeing/cc-wellbeing-panel.blp`
- **Purpose:** Top-level Wellbeing panel UI (screen time, limits, break reminders).
- **Important config:** info popover for disabling history; binds `screen_time_statistics_row.daily-limit` to `daily_time_limit_row.duration`; rows for switches/schedules/sounds; disabled-state status page.
- **Dependencies:** Adwaita preferences components and custom rows (`CcScreenTimeStatisticsRow`, `CcDurationRow`, `CcBreakScheduleRow`).
- **Integration role:** Structural composition and template callback hookup for panel controller.
- **Risks:** Sensitivity/visibility behavior depends on C-side settings logic.
- **Study notes:** Useful map for locating bound widget names used in panel class.

## FILE: `sources/desktop/gnome-control-center/panels/wellbeing/cc-wellbeing-panel.c`
- **Purpose:** Binds UI to GSettings, optional parental-controls policy, movement schedule model, sound toggles, and screen-time history lifecycle.
- **Important symbols/config:** GSettings schemas (`screen-time-limits`, `break-reminders`, eyesight/movement subschemas); predefined movement schedules; delayed-apply mode for movement settings; mapping helpers for `seconds↔minutes` and `strv` membership.
- **Dependencies:** Gio/GSettings, Adwaita, optional `libmalcontent`, custom row widgets.
- **Integration role:** Main controller for wellbeing panel state, sensitivity, policy overrides, and row wiring.
- **Risks:** `update_settings_bindings()` can rebind/connect `changed::history-enabled` repeatedly without clearly unbinding prior signal in all paths; complexity of many cross-signals raises reentrancy/regression risk.
- **Study notes:** Good pattern examples: atomic multi-setting update via delayed apply; manual sync where one UI control maps to multiple settings.

