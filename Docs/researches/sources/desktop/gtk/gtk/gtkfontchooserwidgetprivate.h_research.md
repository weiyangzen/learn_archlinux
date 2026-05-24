# Research: sources/desktop/gtk/gtk/gtkfontchooserwidgetprivate.h

Source group: `group-010529-d9d346ac4083`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/gtk/gtkfontchooserwidget.c`
- **Purpose**: Implements `GtkFontChooserWidget` (deprecated since 4.10) as the core in-widget font picker used by chooser dialogs: font family/face, size, OpenType features, variation axes, language filtering, and preview rendering.
- **Important symbols/config**:
  - Main type: `GtkFontChooserWidget` implementing `GtkFontChooser`.
  - Key properties: standard font chooser props plus internal `tweak-action` (`PROP_TWEAK_ACTION`).
  - Level gates via `GtkFontChooserLevel` (`FAMILY/STYLE/SIZE/VARIATIONS/FEATURES`) to show/hide UI and behavior.
  - Uses template resource: `/org/gtk/libgtk/ui/gtkfontchooserwidget.ui`.
- **Dependencies**:
  - GTK list/filter stack: `GtkFilterListModel`, `GtkMultiFilter`, `GtkCustomFilter`, `GtkSingleSelection`, `GtkListView`, `GtkSliceListModel`, `GtkStack`.
  - Text stack: Pango (`PangoFontMap`, `PangoFontDescription`, `PangoLanguage`).
  - OpenType inspection: HarfBuzz (`hb_ot_*`, variation/feature metadata).
  - Internal language metadata from `language-names.h` and feature names from `open-type-layout.h`.
- **Integration role**:
  - Receives external filtering through both legacy callback (`set_filter_func`) and modern `GtkFilter` (`gtk_font_chooser_widget_set_filter`).
  - Feeds dialog result APIs via `GtkFontChooser` interface methods.
  - Maintains preview attrs (`font-desc`, features, language) and tweak page state/action.
- **Risks/quirks**:
  - Heavy runtime work in feature/language introspection and font loading; mitigated via incremental list population (`add_to_fontlist`) but still potentially expensive.
  - Several async idle/tick callbacks mutate model state; ordering-sensitive.
  - `gtk_font_chooser_widget_set_filter()` removes fixed filter index `3` from `multi_filter` (fragile to filter-order refactors).
  - Direct widget is deprecated; future migration pressure toward `GtkFontDialog`.
- **Study notes**:
  - Follow state flow: selection change -> `merge_font_desc` -> feature/variation refresh -> preview attrs notify.
  - Language normalization (`en-US` -> `en`) is deliberate to match font language lists.

---

### FILE: `sources/desktop/gtk/gtk/gtkfontchooserwidgetprivate.h`
- **Purpose**: Private bridge for internals not exposed in public deprecated header.
- **Important symbols**:
  - `gtk_font_chooser_widget_get_tweak_action()`
  - `gtk_font_chooser_widget_set_filter()`
- **Dependencies**: `deprecated/gtkfontchooserwidget.h`, `GtkFilter`.
- **Integration role**: Lets internal dialog/container code control tweak-page action and inject modern `GtkFilter`.
- **Risks**: Private ABI; callers must stay in-tree/internal.

---

### FILE: `sources/desktop/gtk/gtk/gtkfontdialog.c`
- **Purpose**: New async `GtkFontDialog` API (since 4.10), wrapping presentation/result plumbing for font family/face/font/features selection.
- **Important symbols/config**:
  - `GtkFontDialog` properties: `title`, `modal`, `language`, `font-map`, `filter`.
  - Async entry points: `choose_family/face/font/font_and_features` + matching `_finish`.
  - Internal helper `create_font_chooser()` still builds deprecated `GtkFontChooserDialog`.
- **Dependencies**:
  - GIO async infra: `GTask`, `GCancellable`.
  - Legacy chooser APIs (`GtkFontChooser`, `GtkFontChooserDialog` private helper for filter).
  - Pango font types and language.
- **Integration role**:
  - Modern front door API while reusing old chooser widget/dialog implementation.
  - Standardizes errors to `GtkDialogError` (`CANCELLED`, `DISMISSED`, `FAILED`).
- **Risks/quirks**:
  - `modal` property appears ignored in dialog construction (`gtk_window_set_modal(..., TRUE)` hardcoded).
  - `choose_font_and_features` path returns a pointer to stack `FontResult` in `response_cb`, which is lifetime-unsafe and likely a bug.
- **Study notes**:
  - Finish funcs detach window from task lifecycle (`g_task_set_task_data(..., NULL, NULL)`) before propagate.
  - Result type depends on requested level (family/face/desc/feature tuple).

---

### FILE: `sources/desktop/gtk/gtk/gtkfontdialog.h`
- **Purpose**: Public API declaration for async `GtkFontDialog`.
- **Important symbols**:
  - Final type `GtkFontDialog`.
  - Property getters/setters (`title`, `modal`, `language`, `font-map`, `filter`).
  - Async choose APIs and finish APIs.
- **Dependencies**: GDK/GTK window + filter types; Pango font types in signatures.
- **Integration role**: Official replacement path for direct deprecated chooser widget usage.
- **Risks**: Contract is async-only; caller must use `_finish` with matching source tag/type.

---

### FILE: `sources/desktop/gtk/gtk/gtkfontdialogbutton.c`
- **Purpose**: `GtkFontDialogButton` widget that shows current font summary and launches `GtkFontDialog` on activation.
- **Important symbols/config**:
  - Properties: `dialog`, `level` (`GtkFontLevel`), `font-desc`, `font-features`, `language`, `use-font`, `use-size`.
  - Signal: action signal `activate`.
  - Async callbacks: `family_chosen`, `face_chosen`, `font_chosen`, `font_and_features_chosen`.
- **Dependencies**:
  - Uses `GtkFontDialog` async APIs and `GCancellable`.
  - Pango for description/family/face matching and preview label attributes.
  - Internal CSS/accessibility setup (`fontbutton` node; popup relation).
- **Integration role**:
  - End-user control for preferences UIs; keeps local model (`font_desc/features/language`) synchronized from dialog results.
  - Applies optional “show text in chosen font/size” behavior to button label.
- **Risks/quirks**:
  - `GtkFontDialog` must be set or button is insensitive.
  - Async lifecycle depends on root/unroot; unroot cancels outstanding request.
  - Family/face lookup loops are linear over font map and faces.
- **Study notes**:
  - `level` controls which dialog API path is used and how returned description is interpreted.

---

### FILE: `sources/desktop/gtk/gtk/gtkfontdialogbutton.h`
- **Purpose**: Public header for `GtkFontDialogButton`.
- **Important symbols**:
  - Final type and constructor.
  - `GtkFontLevel` enum (`FAMILY`, `FACE`, `FONT`, `FEATURES`).
  - Full property-like getter/setter API for selected font state and display behavior.
- **Dependencies**: `GtkFontDialog`, `PangoFontDescription`, `PangoLanguage`.
- **Integration role**: Public convenience widget API over `GtkFontDialog`.
- **Risks**: Consumers must set dialog and handle nullable/partial state depending on selected level.

---

### FILE: `sources/desktop/gtk/gtk/gtkfontfilter.c`
- **Purpose**: Internal `GtkFilter` subclass (`GtkFontFilter`) to filter font list items by monospace and/or language support.
- **Important symbols/config**:
  - Properties: `pango-context`, `monospace`, `language`.
  - Match function accepts both `PangoFontFamily` and `PangoFontFace`.
  - Emits `gtk_filter_changed()` with strictness-aware change types.
- **Dependencies**: `GtkFilter`, Pango font loading (`pango_context_load_font`) and language enumeration.
- **Integration role**: Used by font chooser model pipeline as built-in filter layer before/alongside user filters.
- **Risks/quirks**:
  - Language match loads fonts per item, potentially expensive on large lists.
  - `pango_context` is assigned but not ref-count-managed here; assumes externally managed lifetime.
- **Study notes**:
  - Strictness optimization returns `MATCH_ALL` when both knobs are inactive, reducing recomputation pressure.

---

### FILE: `sources/desktop/gtk/gtk/gtkfontfilterprivate.h`
- **Purpose**: Private declarations for `GtkFontFilter`.
- **Important symbols**:
  - Type declaration `GTK_TYPE_FONT_FILTER`.
  - Internal constructors/accessors `_gtk_font_filter_*`.
- **Dependencies**: `gtkfilter.h`, Pango types.
- **Integration role**: Shared internal API between chooser widget and filter implementation.
- **Risks**: Private API stability not guaranteed outside GTK internals.

---

### FILE: `sources/desktop/gtk/gtk/gtkframe.c`
- **Purpose**: Implements `GtkFrame`, a container with optional embedded label widget and a single child.
- **Important symbols/config**:
  - Private data: `label_widget`, `child`, `label_xalign`, `has_frame`.
  - Properties: `label`, `label-xalign`, `label-widget`, `child`.
  - Buildable support maps old `<child type="label">` style with deprecation warnings.
- **Dependencies**: Core widget sizing/allocation pipeline; accessibility relation APIs; builder/buildable interfaces.
- **Integration role**:
  - Generic UI container used widely; computes child allocation with label occupying top strip.
  - Updates accessible `LABELLED_BY` relation from frame label to child.
- **Risks/quirks**:
  - `GtkFrame` sets overflow hidden; useful for rounding but clips shadows.
  - `has_frame` exists in private struct but not actively used in shown logic.
- **Study notes**:
  - Key layout hook for subclasses: `GtkFrameClass::compute_child_allocation`.

---

### FILE: `sources/desktop/gtk/gtk/gtkframe.h`
- **Purpose**: Public `GtkFrame` API and class definition.
- **Important symbols**:
  - Classic type macros and `GtkFrameClass` virtual `compute_child_allocation`.
  - Public setters/getters for label, label widget, label alignment, and child.
- **Dependencies**: `GtkWidget`.
- **Integration role**: Stable container API surface for applications and subclasses.
- **Risks**: Uses legacy macro style instead of `G_DECLARE_*`; subclassers must handle allocation contract correctly.

---

### FILE: `sources/desktop/gtk/gtk/gtkgesture.c`
- **Purpose**: Core abstract gesture recognizer engine (`GtkGesture`) on top of `GtkEventController`; tracks sequences, recognition state, grouping, and propagation cooperation.
- **Important symbols/config**:
  - Property: `n-points` (construct-only).
  - Signals: `begin`, `update`, `end`, `cancel`, `sequence-state-changed`.
  - Internal `PointData` stores last event/target/coords, touchpad delta accumulators, sequence state.
  - Sequence states: `NONE`, `CLAIMED`, `DENIED`; includes deprecated per-sequence setter and modern bulk `set_state`.
- **Dependencies**:
  - GDK events/device/sequence APIs, touchpad gesture phases.
  - GTK event-controller propagation and widget sequence-state propagation internals.
- **Integration role**:
  - Base class for concrete gestures (drag, click, zoom, rotate, etc.).
  - Central arbitration mechanism for gesture groups and cross-widget claim/deny behavior.
- **Risks/quirks**:
  - Stateful/event-order-sensitive code; subtle bugs can appear around begin/end transitions and grouping.
  - Touchpad gestures are intentionally filtered out by default unless subclasses opt in.
  - Touchpad bounding box semantics are intentionally degenerate (documented caveat).
- **Study notes**:
  - Read `_gtk_gesture_update_point()`, `_gtk_gesture_check_recognized()`, and `gtk_gesture_set_sequence_state()` together to understand lifecycle and propagation side effects.

