# Research: sources/desktop/qtbase/src/widgets/widgets/qplaintextedit_p.h

Source group: `group-014864-ce24fe726084`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/widgets/qplaintextedit.cpp`
- **Purpose:** Full implementation of `QPlainTextEdit` and `QPlainTextDocumentLayout`: plain-text-focused editing/rendering, block-based layout, scrolling, input handling, selection, clipboard, IME, drag/drop, and painting.
- **Important symbols/config:** `QPlainTextDocumentLayout::documentChanged/layoutBlock/blockBoundingRect`, `QPlainTextEditPrivate::setTopBlock/ensureVisible/adjustScrollbars/pageUpDown`, `QPlainTextEdit::paintEvent/event/inputMethodQuery`, `QT_CONFIG(...)` feature gates (menu, draganddrop, wheelevent, regexp, scrollbar, accessibility).
- **Dependencies:** `QWidgetTextControl`, `QTextDocument/QTextLayout/QTextBlock`, `QAbstractScrollArea` + `QScrollBar`, style/painter APIs, accessibility events, input method APIs, clipboard/mime APIs.
- **Integration role:** Core behavior layer for text-editor-like widgets in Qt Widgets; supplies signals (`updateRequest`, `blockCountChanged`, etc.) used by subclasses (e.g., line-number gutters).
- **Risks:** Complex viewport math (`topBlock`, `topLine`, fractional offsets) is regression-prone; relayout/update paths are performance-sensitive on large docs; edge cases around hidden blocks, max block count trimming, and IME cursor geometry.
- **Study notes:** Trace lifecycle `init() -> setDocument() -> relayoutDocument()/adjustScrollbars() -> paintEvent()`; then follow navigation (`setTopBlock`, `pageUpDown`) and mutation (`documentChanged`, `append`).

### `sources/desktop/qtbase/src/widgets/widgets/qplaintextedit.h`
- **Purpose:** Public API for plain text editor widget and its specialized document layout.
- **Important symbols/config:** Rich `Q_PROPERTY` surface (`plainText`, `readOnly`, `lineWrapMode`, `centerOnScroll`, etc.), event overrides, context-menu APIs, MIME hooks, `QPlainTextDocumentLayout` class declaration.
- **Dependencies:** `QAbstractScrollArea`, `QTextDocument` stack, `QAbstractTextDocumentLayout`.
- **Integration role:** Stable widget contract for app code and subclasses; exposes extension points (`loadResource`, MIME insertion, `doSetTextCursor`, `paintEvent` override support).
- **Risks:** API implies interaction contracts (cursor geometry, block geometry, IME query) that must stay behaviorally compatible across styles/platforms.
- **Study notes:** Map each property to its setter implementation in `.cpp` to understand side effects (relayout, scrollbar update, repaint).

### `sources/desktop/qtbase/src/widgets/widgets/qplaintextedit_p.h`
- **Purpose:** Private internals for `QPlainTextEdit` (`QPlainTextEditControl`, `QPlainTextEditPrivate`) and non-API state/methods.
- **Important symbols/config:** Scroll-state fields (`topLine`, `topLineFracture`, `control->topBlock`), placeholder flags, `sendControlEvent`, `append`, `ensureVisible`, `relayoutDocument`.
- **Dependencies:** `QAbstractScrollAreaPrivate`, `QWidgetTextControl`, optional `QScrollBar/QMenu`.
- **Integration role:** Bridges generic text control logic with scroll-area viewport mechanics.
- **Risks:** Bitfield flags and geometry caches are easy to desynchronize under event-heavy flows.
- **Study notes:** Treat this file as the “state model” for `.cpp`; many rendering/navigation bugs originate from these fields.

---

### `sources/desktop/qtbase/src/widgets/widgets/qprogressbar.cpp`
- **Purpose:** Implementation of `QProgressBar` value/range management, text formatting, painting, geometry hints, and style/locale reactions.
- **Important symbols/config:** `QProgressBarPrivate::repaintRequired` optimization heuristic, `%p/%v/%m` formatting logic, `initStyleOption`, `setRange/setValue/reset`.
- **Dependencies:** Style system (`QStyleOptionProgressBar`, `drawControl`), locale formatting, accessibility value-change events.
- **Integration role:** Lightweight progress indicator widget with determinate and busy (`0,0` range) modes.
- **Risks:** Repaint heuristic can under/over repaint if style groove metrics are unusual; text visibility/style variance across platforms.
- **Study notes:** Verify state transitions around reset and range changes (`value == minimum-1` sentinel behavior).

### `sources/desktop/qtbase/src/widgets/widgets/qprogressbar.h`
- **Purpose:** Public API for progress bar widget.
- **Important symbols/config:** Properties for range/value/text/orientation/inversion/format; `valueChanged` signal; `initStyleOption` extension point.
- **Dependencies:** `QWidget`, style option forward decl.
- **Integration role:** Declarative widget interface used broadly in dialogs/status UIs.
- **Risks:** Caller expectations around text rendering can break because style may ignore `textVisible`.
- **Study notes:** Pair property docs with `.cpp` to see when updates are `repaint()` vs `update()`.

---

### `sources/desktop/qtbase/src/widgets/widgets/qpushbutton.cpp`
- **Purpose:** `QPushButton` behavior: default/auto-default semantics, menu-button behavior, style option init, keyboard/focus/mouse handling, size hints.
- **Important symbols/config:** `QPushButtonPrivate::dialogParent/styleButtonState/popupPressed`, `setDefault/setAutoDefault`, `setMenu/showMenu`, `hitButton`.
- **Dependencies:** `QAbstractButton`, optional `QDialog`, `QMenu`, `QDialogButtonBox`, style/layout metrics.
- **Integration role:** Canonical command button with dialog-specific default-button logic.
- **Risks:** Dialog default-button coordination is subtle; menu-button pressed state can flicker without correct `aboutToHide` handling.
- **Study notes:** Follow event chain for focus in/out + default state; compare normal button vs menu-backed button paths.

### `sources/desktop/qtbase/src/widgets/widgets/qpushbutton.h`
- **Purpose:** Public API for push button.
- **Important symbols/config:** `autoDefault/default/flat` properties, optional menu APIs, style option hook, hit-testing override.
- **Dependencies:** `QAbstractButton`.
- **Integration role:** Stable command-button interface used by dialogs/forms/toolbars.
- **Risks:** Behavior varies by style and dialog context; API users may misread `autoDefault` vs `default`.
- **Study notes:** Review alongside `QAbstractButton` for inherited signal/checked/autoRepeat semantics.

### `sources/desktop/qtbase/src/widgets/widgets/qpushbutton_p.h`
- **Purpose:** Private storage/logic for push button.
- **Important symbols/config:** `AutoDefaultValue` tri-state, `menuOpen/hovering`, `dialogParent`, `adjustedMenuPosition`.
- **Dependencies:** `QAbstractButtonPrivate`, optional `QDialog`.
- **Integration role:** Encapsulates style-state synthesis and popup menu placement.
- **Risks:** Bitfield state coherence affects painting and interaction feedback.
- **Study notes:** Good entry point for debugging platform/style discrepancies in button visuals.

---

### `sources/desktop/qtbase/src/widgets/widgets/qradiobutton.cpp`
- **Purpose:** `QRadioButton` implementation: exclusive checkable setup, style-state mapping, sizing, painting, hit-testing.
- **Important symbols/config:** `QRadioButtonPrivate::init/styleButtonState`, `setAutoExclusive(true)`, `initStyleOption`, `hitButton`.
- **Dependencies:** `QAbstractButton`, style/painter APIs, optional `QButtonGroup` usage pattern.
- **Integration role:** “One-of-many” selector widget; default parent-scoped exclusivity.
- **Risks:** Exclusivity assumptions can be wrong when parent/grouping changes dynamically.
- **Study notes:** Understand distinction between parent-based auto-exclusive and explicit `QButtonGroup`.

### `sources/desktop/qtbase/src/widgets/widgets/qradiobutton.h`
- **Purpose:** Public API for radio button widget.
- **Important symbols/config:** Minimal surface (construction, sizing, style hook, event/hit/paint overrides).
- **Dependencies:** `QAbstractButton`.
- **Integration role:** Small, style-driven selection control.
- **Risks:** Mostly style- and accessibility-consistency concerns.
- **Study notes:** Most behavior inherited; inspect `QAbstractButton` for signal/state machinery.

---

### `sources/desktop/qtbase/src/widgets/widgets/qrubberband.cpp`
- **Purpose:** Implementation of rubber-band overlay widget (`Line`/`Rectangle`) with style-driven mask/painting and top-level behavior.
- **Important symbols/config:** `RUBBERBAND_WINDOW_TYPE` (`Qt::ToolTip`), `QRubberBandPrivate::updateMask`, `changeEvent` toggling window flags on parent change.
- **Dependencies:** `QWidget`, style hints (`SH_RubberBand_Mask`), painter control draw.
- **Integration role:** Used by selection/drag-resize affordances (splitters, docking, custom selection tools).
- **Risks:** Window-flag changes and masking behavior are platform/style-dependent.
- **Study notes:** Compare parented vs top-level mode and when `raise()` is forced.

### `sources/desktop/qtbase/src/widgets/widgets/qrubberband.h`
- **Purpose:** Public API for rubber-band widget.
- **Important symbols/config:** `Shape` enum, geometry/move/resize helpers, style-option hook.
- **Dependencies:** `QWidget`.
- **Integration role:** Lightweight visual helper class for transient selection boundaries.
- **Risks:** Caller must manage visibility/lifetime explicitly.
- **Study notes:** API is intentionally small; behavior mostly in style and event handling.

---

### `sources/desktop/qtbase/src/widgets/widgets/qscrollarea.cpp`
- **Purpose:** Scroll-area implementation for hosting a single child widget with optional auto-resize and alignment.
- **Important symbols/config:** `QScrollAreaPrivate::updateScrollBars/updateWidgetPosition`, `setWidget/takeWidget`, `ensureVisible/ensureWidgetVisible`, `widgetResizable`.
- **Dependencies:** `QAbstractScrollArea`, `QScrollBar`, layout helpers (`qSmartMinSize/qSmartMaxSize`), `QStyle` visual rect alignment.
- **Integration role:** Standard container for scrolling arbitrary widgets/images/forms.
- **Risks:** Height-for-width handling is nontrivial and can oscillate scrollbars if wrong; ownership transfer in `setWidget`/`takeWidget` needs care.
- **Study notes:** Trace resize/style/layout events to see when scrollbar ranges recompute.

### `sources/desktop/qtbase/src/widgets/widgets/qscrollarea.h`
- **Purpose:** Public API for `QScrollArea`.
- **Important symbols/config:** `widgetResizable` and `alignment` properties; widget ownership methods; visibility helpers.
- **Dependencies:** `QAbstractScrollArea`.
- **Integration role:** High-level wrapper over viewport + scrollbars for single-child content.
- **Risks:** Misuse of child layout timing (noted in docs) can hide content unexpectedly.
- **Study notes:** Pair `sizeHint/viewportSizeHint` behavior with child `sizeHint`/`sizePolicy`.

### `sources/desktop/qtbase/src/widgets/widgets/qscrollarea_p.h`
- **Purpose:** Private state for scroll area.
- **Important symbols/config:** `widget` pointer, cached `widgetSize`, `resizable`, `alignment`, update helpers.
- **Dependencies:** `QAbstractScrollAreaPrivate`, `QScrollBar`.
- **Integration role:** Internal geometry/scroll-range engine.
- **Risks:** Cache invalidation (`widgetSize`) errors affect hints and bar ranges.
- **Study notes:** Useful for understanding why alignment and scrollbar values interact as they do.

---

### `sources/desktop/qtbase/src/widgets/widgets/qscrollbar.cpp`
- **Purpose:** `QScrollBar` implementation: style-option synthesis, interaction handling (mouse, wheel, hover), context menu, transient/flash behavior.
- **Important symbols/config:** `QScrollBarPrivate::activateControl/pixelPosToRangeValue/updateHoverControl/setTransient/flash`, `createStandardContextMenu`, `mousePress/Move/Release` control logic.
- **Dependencies:** `QAbstractSlider`, complex-control style APIs, timers, optional menu and accessibility support.
- **Integration role:** Fundamental scrollbar control reused by scroll areas/views and standalone UIs.
- **Risks:** Many style hints branch behavior (absolute/page click, roll between buttons, transient bars); pointer-outside logic can regress repeat actions.
- **Study notes:** Read with style sub-controls in mind (`SC_ScrollBar*`); interaction semantics are style-driven, not hardcoded visuals.

### `sources/desktop/qtbase/src/widgets/widgets/qscrollbar.h`
- **Purpose:** Public API for scroll bar widget.
- **Important symbols/config:** constructors by orientation, `sizeHint`, optional standard context menu API, protected event/input overrides.
- **Dependencies:** `QAbstractSlider`.
- **Integration role:** Exposes customizable scrollbar control while inheriting slider range/value API.
- **Risks:** Subclassers must preserve expected slider semantics and accessibility signals.
- **Study notes:** Most state machinery comes from `QAbstractSlider`; this class adds scrollbar-specific interaction.

### `sources/desktop/qtbase/src/widgets/widgets/qscrollbar_p.h`
- **Purpose:** Private internals for scrollbar.
- **Important symbols/config:** pressed/hover control tracking, click offset/snapback, transient-flash timers.
- **Dependencies:** `QAbstractSliderPrivate`, style sub-controls.
- **Integration role:** Encapsulates fine-grained pointer interaction and transient UI behavior.
- **Risks:** Timer and sub-control state races under rapid input.
- **Study notes:** Inspect when debugging hover/pressed paint artifacts.

---

### `sources/desktop/qtbase/src/widgets/widgets/qsizegrip.cpp`
- **Purpose:** Resize-handle widget implementation for top-level/subwindow resizing.
- **Important symbols/config:** corner detection (`corner()`), manual geometry resize path vs platform path (`startSystemResize`), event filtering on top-level window state.
- **Dependencies:** `QWidgetPrivate`, platform window/theme APIs (`QPlatformWindow`, `QPlatformTheme`), optional `QAbstractScrollArea` policy checks.
- **Integration role:** Low-level resize affordance used directly or via status bars/dialog helpers.
- **Risks:** Platform-specific branches (xcb/windows/translucent) and window-decoration math are brittle across window managers.
- **Study notes:** Distinguish “platform resize in progress” (`m_platformSizeGrip`) from fallback manual geometry resizing.

### `sources/desktop/qtbase/src/widgets/widgets/qsizegrip.h`
- **Purpose:** Public API for size-grip widget.
- **Important symbols/config:** overrides for painting and mouse-driven resize behavior; visibility override; private slot hook for layout-driven show.
- **Dependencies:** `QWidget`.
- **Integration role:** Minimal public surface over complex platform-dependent implementation.
- **Risks:** Caller placement matters; behavior differs when parent is not top-level.
- **Study notes:** Semantics are mostly implicit via events, not extra public methods.

---

### `sources/desktop/qtbase/src/widgets/widgets/qslider.cpp`
- **Purpose:** `QSlider` implementation: style-driven rendering, handle/groove interaction, tickmark support, hover feedback.
- **Important symbols/config:** `QSliderPrivate::pixelPosToRangeValue/pick/updateHoverControl`, `setTickPosition/setTickInterval`, `mousePress/Move/Release` with style hints for absolute/page set.
- **Dependencies:** `QAbstractSlider`, style complex control (`CC_Slider`), optional accessibility include.
- **Integration role:** Primary bounded-value UI control with direct manipulation.
- **Risks:** Style-hint-based click behavior can surprise users across platforms; large integer ranges reduce precision/usability.
- **Study notes:** Follow `initStyleOption` carefully (`upsideDown`, forced `LeftToRight`) to understand RTL/inversion behavior.

### `sources/desktop/qtbase/src/widgets/widgets/qslider.h`
- **Purpose:** Public API for slider widget.
- **Important symbols/config:** `TickPosition` enum/properties, orientation constructors, event and paint hooks.
- **Dependencies:** `QAbstractSlider`.
- **Integration role:** App-facing interface for horizontal/vertical slider controls.
- **Risks:** Tick settings affect layout hints and style metrics; subclass overrides must keep control contracts.
- **Study notes:** Pair with `QAbstractSlider` docs for full behavior (tracking, actions, signals).

