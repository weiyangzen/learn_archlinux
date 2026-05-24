# Research: sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_graphicsview_qgraphicslinearlayout.cpp

Source group: `group-014780-8119ee9cfec7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/CMakeLists.txt`
- **Purpose/role:** Builds `widgets_snippets_code` as an `OBJECT` target containing widget documentation snippets.
- **Key symbols/config:** Feature-gated `target_sources(...)` blocks (`QT_FEATURE_itemmodel`, `toolbar`, `graphicsview`, etc.); conditional link to `Qt::PrintSupport`; forces `-w`, disables `UNITY_BUILD`, optionally sets `CXX_STANDARD 23`.
- **Dependencies:** `Qt::Core`, `Qt::Gui`, `Qt::Widgets` (+ `Qt::PrintSupport` when enabled).
- **Risks/study notes:** Warnings suppressed globally for this target can hide snippet breakages; feature matrix determines snippet coverage in docs CI.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/doc_src_layout.cpp`
- **Purpose/role:** Demonstrates a custom `QLayout` (`CardLayout`) stacking items with offsets.
- **Key symbols/config:** Overrides `addItem`, `count`, `itemAt`, `takeAt`, `setGeometry`, `sizeHint`, `minimumSize`; stores `QList<QLayoutItem*> m_items`.
- **Dependencies:** `QtWidgets`, `QLayout` APIs.
- **Risks/study notes:** Manual ownership in destructor (`takeAt` loop) is critical; geometry math shrinks width/height by `(count-1)*spacing`.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/doc_src_model-view-programming.cpp`
- **Purpose/role:** Basic `QModelIndex` and `QAbstractItemModel` usage examples.
- **Key symbols/config:** `model->index(...)`, parent/child indexing, `model->data(index, role)`.
- **Dependencies:** `QAbstractItemModel`, `QModelIndex`, `QVariant`, `Qt::DisplayRole`.
- **Risks/study notes:** Placeholder vars (`row`, `column`, `parent`) mean snippet is conceptual, not standalone.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/doc_src_qt4-mainwindow.cpp`
- **Purpose/role:** Shows `QMainWindow` setup patterns (toolbar areas, dock corners, central widget).
- **Key symbols/config:** `setAllowedAreas`, `addToolBar`, `setCorner`, `setCentralWidget`.
- **Dependencies:** `QtWidgets`, `mainwindow.h`.
- **Risks/study notes:** `fileToolbar` is uninitialized in snippet context; documentation fragment only.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/doc_src_qt4-styles.cpp`
- **Purpose/role:** Demonstrates style option casting and focus-rect painting.
- **Key symbols/config:** `qstyleoption_cast`, `QStyleOptionFocusRect`, `style()->drawPrimitive(PE_FrameFocusRect, ...)`.
- **Dependencies:** `QPainter`, `QStyle`, `QWidget`.
- **Risks/study notes:** Good reference for style-safe RTTI-like casts in paint code.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/doc_src_styles.cpp`
- **Purpose/role:** Advanced style engine usage for checkbox/state rendering and `QCommonStyle` reimplementation patterns.
- **Key symbols/config:** `QStyleOptionButton` state flags, `subElementRect`, `drawPrimitive`, `drawControl`, `visualAlignment`, icon/text composition.
- **Dependencies:** `QStyle`, `QStylePainter`, `QCommonStyle`, `QPainter`.
- **Risks/study notes:** Some identifiers are pseudo (`State_HasFocus` bool); treat as explanatory, not drop-in code.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/doc_src_stylesheet.cpp`
- **Purpose/role:** Runtime stylesheet API examples across app/widget scopes and custom classes.
- **Key symbols/config:** `qApp->setStyleSheet(...)`, object-name selectors (`#nameEdit`), class selectors (`MyPushButton`, namespaced `ns--MyPushButton`), dynamic properties (`mandatoryField`), `AA_UseStyleSheetPropagationInWidgetStyles`.
- **Dependencies:** `QtWidgets`, `QCoreApplication`, painting with `QStyle::PE_Widget`.
- **Risks/study notes:** Custom widget stylesheet painting requires explicit `drawPrimitive` in `paintEvent`.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/doc_src_stylesheet.qdoc`
- **Purpose/role:** Canonical stylesheet syntax/examples for Qt docs.
- **Key symbols/config:** Selector specificity, pseudo-states, subcontrols, gradients, palette refs, dynamic-property selectors, many widget-specific properties.
- **Dependencies:** Qt stylesheet parser and widget style system.
- **Risks/study notes:** Includes syntax demonstrations and assets paths; many snippets assume resources/icons exist.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_dialogs_qfiledialog.cpp`
- **Purpose/role:** `QFileDialog` API cookbook for open/save/directory/mime/content workflows.
- **Key symbols/config:** Static helpers (`getOpenFileName[s]`, `getSaveFileName`, `getExistingDirectory`), instance config (`setNameFilter[s]`, `setFileMode`, `setViewMode`, `selectedFiles`), async content helpers (`getOpenFileContent`, `saveFileContent`).
- **Dependencies:** `QFileDialog`, `QWidget`.
- **Risks/study notes:** Hardcoded paths are illustrative; filter string format (`;;`) is important.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_dialogs_qfontdialog.cpp`
- **Purpose/role:** `QFontDialog::getFont` usage with/without initial font.
- **Key symbols/config:** `bool ok` acceptance check, applying chosen font to widget.
- **Dependencies:** `QFont`, `QFontDialog`, `QWidget`.
- **Risks/study notes:** Emphasizes that cancel returns initial/default font.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_dialogs_qmessagebox.cpp`
- **Purpose/role:** Static and instance-based `QMessageBox` patterns.
- **Key symbols/config:** `warning(...)`, standard buttons/default button, custom action buttons with roles, `clickedButton()`, result switch on `exec()`.
- **Dependencies:** `QApplication`, `QMessageBox`, `QPushButton`, `QAbstractButton`.
- **Risks/study notes:** `QT_REQUIRE_VERSION` reflects legacy compatibility snippet context.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_dialogs_qwizard.cpp`
- **Purpose/role:** Wizard page flow control and button-layout customization.
- **Key symbols/config:** Override `nextId()`, decision logic via `field(...)`, `setButtonLayout(...)`.
- **Dependencies:** `QWizard`.
- **Risks/study notes:** Demonstrates data-driven branching by registered fields.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_effects_qgraphicseffect.cpp`
- **Purpose/role:** Custom `QGraphicsEffect` drawing and opacity-mask usage.
- **Key symbols/config:** `drawSource`, `sourceIsPixmap`, `sourcePixmap(LogicalCoordinates/DeviceCoordinates)`, `setWorldTransform`, `QGraphicsOpacityEffect::setOpacityMask`.
- **Dependencies:** `QGraphicsEffect`, `QPainter`, `QLinearGradient`.
- **Risks/study notes:** Coordinate-space choice impacts scaling/perf.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_graphicsview_qgraphicsgridlayout.cpp`
- **Purpose/role:** Embeds widgets into scene and arranges with `QGraphicsGridLayout`.
- **Key symbols/config:** `scene.addWidget`, container `QGraphicsWidget`, `addItem(row,col)`.
- **Dependencies:** `QtWidgets`, Graphics View framework.
- **Risks/study notes:** Shows proxying QWidget into graphics scene composition.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_graphicsview_qgraphicsitem.cpp`
- **Purpose/role:** Broad `QGraphicsItem` patterns: painting, shape, type IDs, transforms, events, grouping, item data.
- **Key symbols/config:** `boundingRect`, `paint`, custom `Type = UserType+1`, `sceneTransform`, `deviceTransform`, `contextMenuEvent`, drag/drop acceptance, `itemChange(ItemPositionChange)`, `prepareGeometryChange`, `createItemGroup`.
- **Dependencies:** `QtWidgets`, scene/view classes.
- **Risks/study notes:** Geometry-change notification and bounded movement logic are key correctness points.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_graphicsview_qgraphicslinearlayout.cpp`
- **Purpose/role:** `QGraphicsLinearLayout` equivalent of simple form layout in scene.
- **Key symbols/config:** `layout->addItem(...)` for embedded `QGraphicsWidget`s.
- **Dependencies:** Graphics View + QtWidgets.
- **Risks/study notes:** Minimal example for linear arrangement only.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_graphicsview_qgraphicsproxywidget.cpp`
- **Purpose/role:** Demonstrates `QGraphicsProxyWidget` embedding and visibility synchronization.
- **Key symbols/config:** `scene.addWidget(widget)`, `isVisible()` mirroring between proxy and source widget.
- **Dependencies:** `QtWidgets`.
- **Risks/study notes:** Useful for hybrid widget/scene UIs; ownership/lifetime follows scene/widget relationships.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_graphicsview_qgraphicsscene.cpp`
- **Purpose/role:** `QGraphicsScene` basics plus printing, brushes, and tile-based custom background rendering.
- **Key symbols/config:** `scene.render(&painter)`, `setBackgroundBrush`, `setForegroundBrush`, `TileScene::invalidate(rect, BackgroundLayer)`, `drawBackground`.
- **Dependencies:** `QtWidgets`, `QPrinter`.
- **Risks/study notes:** Tiled invalidation pattern is important for large-scene repaint efficiency.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_graphicsview_qgraphicssceneevent.cpp`
- **Purpose/role:** Drag/drop acceptance via proposed action.
- **Key symbols/config:** `setDropAction(proposedAction())`.
- **Dependencies:** `QGraphicsSceneDragDropEvent`.
- **Risks/study notes:** Tiny snippet; assumes subsequent `accept()` handling elsewhere.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_graphicsview_qgraphicsview.cpp`
- **Purpose/role:** `QGraphicsView` usage for rendering hints, cached backgrounds, printing, transforms, hit testing.
- **Key symbols/config:** `setRenderHints`, `setCacheMode(CacheBackground)`, `render(...)` with target/source rects, `rotate(90)`, `items(pos)`, `itemAt(pos)`, `mapToScene`.
- **Dependencies:** `QtWidgets`, `QPrinter`.
- **Risks/study notes:** Snippet references `someItem` placeholder; print mapping math is key integration detail.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_graphicsview_qgraphicswidget.cpp`
- **Purpose/role:** `QGraphicsWidget` style-option initialization and tab-order chaining.
- **Key symbols/config:** `initStyleOption`, `qstyleoption_cast<QStyleOptionGroupBox*>`, `setTabOrder`.
- **Dependencies:** `QGraphicsWidget`, `QStyleOptionGroupBox`.
- **Risks/study notes:** Shows correct and incorrect tab-order sequencing behavior.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_image_qpixmapfilter.cpp`
- **Purpose/role:** Demonstrates pixmap filter classes (colorize, convolution, drop-shadow).
- **Key symbols/config:** `setColor`, convolution kernel, `draw(painter, QPoint, pixmap)`.
- **Dependencies:** Qt pixmap filter APIs.
- **Risks/study notes:** Contains apparent type mismatch (`QPixmapColorizeFilter` vs `QPixmapColorFilter`) and non-standalone variables.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_itemviews_qabstractitemview.cpp`
- **Purpose/role:** Item view patterns for scrollbar range, index widgets, and model/selection replacement.
- **Key symbols/config:** `horizontalScrollBar()->setRange`, `setIndexWidget`, `selectionModel` lifecycle.
- **Dependencies:** `QAbstractItemView` ecosystem.
- **Risks/study notes:** Deleting old `QItemSelectionModel` after `setModel` is highlighted ownership hygiene.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_itemviews_qdatawidgetmapper.cpp`
- **Purpose/role:** Binds model columns to editor widgets; syncs to table selection.
- **Key symbols/config:** `addMapping(widget, column)`, `toFirst`, connect `currentRowChanged` -> `setCurrentModelIndex`.
- **Dependencies:** `QDataWidgetMapper`, `QItemSelectionModel`.
- **Risks/study notes:** Mapping order/column correctness drives UI-data consistency.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_itemviews_qitemeditorfactory.cpp`
- **Purpose/role:** Custom editor factory registration for delegate editing.
- **Key symbols/config:** `Q_PROPERTY(... USER true)`, `QItemEditorCreator`, `QStandardItemEditorCreator`, `registerEditor`, `setDefaultFactory`.
- **Dependencies:** Item editor factory/delegate subsystem, `QMetaType`.
- **Risks/study notes:** USER property naming/type must match editor contract.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_itemviews_qtablewidget.cpp`
- **Purpose/role:** Shows replacing `QTableWidget` cell widgets.
- **Key symbols/config:** `setCellWidget(row, column, ...)`.
- **Dependencies:** `QTableWidget`.
- **Risks/study notes:** Replacing widgets repeatedly can impact ownership/perf in large tables.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_itemviews_qtreewidget.cpp`
- **Purpose/role:** Bulk insertion of top-level `QTreeWidgetItem`s.
- **Key symbols/config:** `setColumnCount`, build `QList<QTreeWidgetItem*>`, `insertTopLevelItems`.
- **Dependencies:** `QTreeWidget`, `QTreeWidgetItem`.
- **Risks/study notes:** Uses explicit `nullptr` parent constructor overload for item creation.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_kernel_qapplication.cpp`
- **Purpose/role:** App bootstrap patterns for GUI/non-GUI mode and global `QApplication` utilities.
- **Key symbols/config:** runtime choice between `QCoreApplication`/`QApplication`, `setStyle(Fusion)`, `topLevelWidgets`, `allWidgets`, `startDragDistance`.
- **Dependencies:** `QCoreApplication`, `QApplication`, style factory, widget list APIs.
- **Risks/study notes:** Mixed-mode launcher useful for CLI+GUI binaries.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_kernel_qformlayout.cpp`
- **Purpose/role:** `QFormLayout` construction, policy tuning, row removal/take semantics.
- **Key symbols/config:** `addRow`, `setRowWrapPolicy`, `setFieldGrowthPolicy`, `insertRow/removeRow/takeRow`, `QFormLayout::TakeRowResult`, `QPointer` nulling after ownership transfer/deletion.
- **Dependencies:** `QFormLayout`, `QGridLayout`, `QPointer`.
- **Risks/study notes:** Some placeholders (`...`, `layout/widget` vars) are illustrative; lifecycle semantics are the key takeaway.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_kernel_qlayout.cpp`
- **Purpose/role:** Recursive layout geometry visualization and safe layout clearing.
- **Key symbols/config:** recursive `paintLayout`, `layout->takeAt(0)` deletion pattern.
- **Dependencies:** `QLayout`, `QLayoutItem`, `QPainter`.
- **Risks/study notes:** Must delete both child widget and layout item when manually clearing.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_kernel_qlayoutitem.cpp`
- **Purpose/role:** Caching pattern for `heightForWidth`.
- **Key symbols/config:** cache dirty check, `const_cast` to update mutable cache fields.
- **Dependencies:** `QLayoutItem` subclass contract.
- **Risks/study notes:** Cache invalidation discipline is critical; snippet omits `cached_width` update detail.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_kernel_qwidget.cpp`
- **Purpose/role:** Misc `QWidget` APIs: window states, sizing math, titles, cursor, rendering, tab order, geometry persistence, update batching.
- **Key symbols/config:** bitwise `setWindowState`, `render(...)`, `saveGeometry/restoreGeometry`, `setUpdatesEnabled`.
- **Dependencies:** `QWidget`, `QSettings`, `QPainter`.
- **Risks/study notes:** Includes both legacy and newer tab-order list API examples.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_painting_qdrawutil.cpp`
- **Purpose/role:** Frame style combinations for `QFrame`.
- **Key symbols/config:** `setFrameStyle(shape | shadow)` variants (`HLine`, `Box`, `Panel`, `WinPanel`, `Plain/Raised/Sunken`).
- **Dependencies:** `QFrame`.
- **Risks/study notes:** Snippet uses `QFrame frame:` syntax (doc fragment, not compilable as-is).

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_qproxystyle.cpp`
- **Purpose/role:** Global and per-widget `QProxyStyle` customization.
- **Key symbols/config:** override `styleHint` (`SH_UnderlineShortcut`), `a.setStyle(new MyProxyStyle)`, per-widget proxy with parent ownership.
- **Dependencies:** `QApplication`, `QProxyStyle`.
- **Risks/study notes:** Ownership note (`setParent(widget)`) explicitly avoids leaks.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_styles_qstyle.cpp`
- **Purpose/role:** CLI style selection examples.
- **Key symbols/config:** `-style windows`, `-style custom`.
- **Dependencies:** QApplication command-line style handling.
- **Risks/study notes:** Pure invocation snippets, no code context.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_styles_qstyleoption.cpp`
- **Purpose/role:** Handling style hints with typed `QStyleHintReturn` data.
- **Key symbols/config:** `styleHint(...)`, `SH_RubberBand_Mask`, `qstyleoption_cast<QStyleHintReturnMask*>`.
- **Dependencies:** `QStyle`, `QStyleOption`, `QStyleHintReturn`.
- **Risks/study notes:** Snippet has naming inconsistency (`opt`/`hint`) indicating documentation pseudo-code.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_util_qcompleter.cpp`
- **Purpose/role:** `QCompleter` setup with string list or filesystem model; iterating completions.
- **Key symbols/config:** `setCaseSensitivity`, `setModel(new QFileSystemModel)`, `setCurrentRow` loop with `currentCompletion`.
- **Dependencies:** `QCompleter`, `QLineEdit`, `QFileSystemModel`.
- **Risks/study notes:** Iteration approach useful for diagnostics/testing completion set.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qabstractbutton.cpp`
- **Purpose/role:** Button text mnemonics, icon+shortcut, toggle handler.
- **Key symbols/config:** `"Ro&ck && Roll"`, `setIcon`, `setShortcut`, `reactToToggle(bool)`.
- **Dependencies:** `QPushButton`/`QAbstractButton`.
- **Risks/study notes:** Ampersand escaping and mnemonic behavior are the main doc point.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qabstractspinbox.cpp`
- **Purpose/role:** Wrapping behavior at bounds.
- **Key symbols/config:** `setRange`, `setWrapping(true)`, `stepBy(1)` from max wraps to min.
- **Dependencies:** `QSpinBox`.
- **Risks/study notes:** Clear behavioral edge-case demonstration.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qcalendarwidget.cpp`
- **Purpose/role:** Calendar grid visibility and date bounds APIs.
- **Key symbols/config:** `setGridVisible`, `setMinimumDate`, `setMaximumDate`, `setDateRange`.
- **Dependencies:** `QCalendarWidget`, `QDate`.
- **Risks/study notes:** Repeated minimal snippets, focused on range-setting variants.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qcheckbox.cpp`
- **Purpose/role:** Checkbox label mnemonic example.
- **Key symbols/config:** `"C&ase sensitive"`.
- **Dependencies:** `QCheckBox`.
- **Risks/study notes:** Pure UI text/mnemonic snippet.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qdatetimeedit.cpp`
- **Purpose/role:** Date/time range and formatting APIs.
- **Key symbols/config:** `setMinimum/MaximumDate[Time]`, `setDateTimeRange`, `setDateRange`, `setTimeRange`, `setDisplayFormat`.
- **Dependencies:** `QDateTimeEdit`, `QDate`.
- **Risks/study notes:** Demonstrates equivalent convenience vs explicit min/max calls.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qdockwidget.cpp`
- **Purpose/role:** Detects dock title-bar orientation feature.
- **Key symbols/config:** `features() & DockWidgetVerticalTitleBar`.
- **Dependencies:** `QDockWidget`.
- **Risks/study notes:** Uses `qobject_cast` from parent widget; assumes parent is dock widget.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qframe.cpp`
- **Purpose/role:** Basic frame style application and reset.
- **Key symbols/config:** `setFrameStyle(...)`, `setLineWidth`.
- **Dependencies:** `QLabel`, `QProgressBar`, `QFrame`.
- **Risks/study notes:** Demonstrates removing frame via `NoFrame`.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qgroupbox.cpp`
- **Purpose/role:** Group box title mnemonic and contained radio-button layout.
- **Key symbols/config:** `setTitle("&User information")`, `QVBoxLayout` with radio buttons.
- **Dependencies:** `QGroupBox`, `QRadioButton`, layouts.
- **Risks/study notes:** Standard grouping pattern for mutually exclusive options.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qlabel.cpp`
- **Purpose/role:** Label framing/alignment and buddy relationships.
- **Key symbols/config:** `setFrameStyle`, multi-line text, `setAlignment`, `setBuddy`.
- **Dependencies:** `QLabel`, `QLineEdit`, `QFrame`.
- **Risks/study notes:** Buddy wiring is accessibility/keyboard-navigation relevant.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qlineedit.cpp`
- **Purpose/role:** Extending line-edit context menu.
- **Key symbols/config:** `createStandardContextMenu`, append action, `exec(globalPos)`.
- **Dependencies:** `QLineEdit`, `QMenu`, context menu events.
- **Risks/study notes:** Manual `delete menu` indicates heap allocation ownership.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qmainwindow.cpp`
- **Purpose/role:** Persist/restore main-window geometry and dock/tool state.
- **Key symbols/config:** `saveGeometry/saveState`, `restoreGeometry/restoreState`, `QSettings`.
- **Dependencies:** `QMainWindow`, `QSettings`.
- **Risks/study notes:** Keys differ (`geometry` vs `myWidget/geometry`) in snippets; real code should keep keys consistent.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qmenu.cpp`
- **Purpose/role:** Menu popup execution positions and default action overload.
- **Key symbols/config:** `exec(QCursor::pos())`, `mapToGlobal`, Qt6 `globalPosition().toPoint()`, `menu.exec(pos, at)`.
- **Dependencies:** `QMenu`, `QAction`, pointer event APIs.
- **Risks/study notes:** Repeated snippets document API evolution across event types.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qmenubar.cpp`
- **Purpose/role:** Menu bar setup examples.
- **Key symbols/config:** `addMenu(fileMenu)`, detached `QMenuBar(nullptr)`.
- **Dependencies:** `QMenuBar`, `QMenu`.
- **Risks/study notes:** `nullptr` parent variant relevant for macOS/global menu patterns.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qplaintextedit.cpp`
- **Purpose/role:** Context menu extension and cursor text insertion.
- **Key symbols/config:** `createStandardContextMenu`, `textCursor().insertText`.
- **Dependencies:** `QPlainTextEdit`, `QMenu`.
- **Risks/study notes:** Mirrors `QTextEdit` patterns for plain text only.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qpushbutton.cpp`
- **Purpose/role:** Push button mnemonic and signal-slot connection example.
- **Key symbols/config:** `"&Download"`, `connect(..., &QPushButton::clicked, ...)`.
- **Dependencies:** `QPushButton`, QObject connection system.
- **Risks/study notes:** Minimal but canonical modern signal syntax.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qradiobutton.cpp`
- **Purpose/role:** Radio-button mnemonic text.
- **Key symbols/config:** `"Search from the &cursor"`.
- **Dependencies:** `QRadioButton`.
- **Risks/study notes:** Single-purpose snippet.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qrubberband.cpp`
- **Purpose/role:** Mouse-driven rectangle selection with `QRubberBand`.
- **Key symbols/config:** create-on-press, `setGeometry(QRect(origin, event->pos()).normalized())`, hide on release.
- **Dependencies:** `QRubberBand`, mouse events.
- **Risks/study notes:** Selection logic intentionally omitted; caller must process final rect.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qscrollarea.cpp`
- **Purpose/role:** Displaying an image in `QScrollArea`.
- **Key symbols/config:** `setWidget(imageLabel)`, `setBackgroundRole(QPalette::Dark)`.
- **Dependencies:** `QLabel`, `QImage`, `QPixmap`, `QScrollArea`.
- **Risks/study notes:** Baseline pattern for large-image viewporting.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qspinbox.cpp`
- **Purpose/role:** Prefix/suffix/range APIs and custom text-value conversion.
- **Key symbols/config:** `setPrefix`, `setSuffix`, `setRange` vs `setMinimum/Maximum`, `valueFromText` with `QRegularExpression`, `textFromValue`.
- **Dependencies:** `QSpinBox`, regex APIs, translation `tr(...)`.
- **Risks/study notes:** Parser accepts optional `NxN` format but extracts first numeric token only.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qsplashscreen.cpp`
- **Purpose/role:** Startup splash usage with progress messages.
- **Key symbols/config:** `QSplashScreen::show`, `showMessage`, `QCoreApplication::processEvents`.
- **Dependencies:** `QSplashScreen`, `QPixmap`, core event loop.
- **Risks/study notes:** `processEvents` during startup can re-enter code; use carefully.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qsplitter.cpp`
- **Purpose/role:** Adjust splitter child stretch via child `QSizePolicy`.
- **Key symbols/config:** `splitter->widget(index)`, `setHorizontalStretch/setVerticalStretch`.
- **Dependencies:** `QSplitter`, `QSizePolicy`.
- **Risks/study notes:** Stretch factors interact with initial sizes and minimum sizes.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qstatusbar.cpp`
- **Purpose/role:** Permanent widget and transient status messages.
- **Key symbols/config:** `addWidget`, `showMessage(text[, timeout])`.
- **Dependencies:** `QStatusBar`.
- **Risks/study notes:** Timeout variant useful for non-blocking user feedback.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qtextbrowser.cpp`
- **Purpose/role:** Uses history titles for back/forward action tooltips.
- **Key symbols/config:** `historyTitle(-1/+1)`.
- **Dependencies:** `QTextBrowser`, `QAction`.
- **Risks/study notes:** Good pattern for contextual navigation UI text.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_gui_widgets_qtextedit.cpp`
- **Purpose/role:** `QTextEdit` context menu extension and text/HTML insertion.
- **Key symbols/config:** `createStandardContextMenu`, `insertText`, `insertHtml`.
- **Dependencies:** `QTextEdit`, `QMenu`, text cursor APIs.
- **Risks/study notes:** HTML insertion path changes rich-text document structure.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_widgets_util_qscroller.cpp`
- **Purpose/role:** Enables kinetic scrolling gesture and programmatic scroll.
- **Key symbols/config:** `QScroller::grabGesture(...LeftMouseButtonGesture)`, `QScroller::scroller(w)->scrollTo(...)`.
- **Dependencies:** `QScroller`, `QWidget`.
- **Risks/study notes:** Gesture mode selection affects mouse interaction semantics.

### `sources/desktop/qtbase/src/widgets/doc/snippets/code/src_widgets_widgets_qmainwindow.cpp`
- **Purpose/role:** Main-window menu/toolbar creation and dock resizing snippet.
- **Key symbols/config:** `menuBar()->addMenu`, `addToolBar`, `resizeDocks({..},{..}, Qt::Horizontal)`.
- **Dependencies:** `QMainWindow`, actions, dock widgets.
- **Risks/study notes:** `resizeDocks` proportions depend on current layout constraints.

